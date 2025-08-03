from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.prompt import Prompt, PromptVersion, PromptVariable, PromptCategory
from app.models.analytics import PromptAnalytics
from app.schemas.prompt import (
    PromptCreate, PromptUpdate, 
    PromptVariableCreate, PromptVariableUpdate,
    PromptVersionCreate, PromptVersionUpdate,
    PromptCategoryCreate, PromptCategoryUpdate
)


def get_prompt(db: Session, prompt_id: str) -> Optional[Prompt]:
    return db.query(Prompt).filter(Prompt.id == prompt_id).first()


def get_prompts(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    owner_id: Optional[str] = None,
    team_id: Optional[str] = None,
    category: Optional[str] = None,
    is_public: Optional[bool] = None,
    is_favorite: Optional[bool] = None,
    search: Optional[str] = None
) -> List[Prompt]:
    query = db.query(Prompt)
    
    if owner_id:
        query = query.filter(Prompt.owner_id == owner_id)
    
    if team_id:
        query = query.filter(Prompt.team_id == team_id)
    
    if category:
        query = query.filter(Prompt.category == category)
    
    if is_public is not None:
        query = query.filter(Prompt.is_public == is_public)
    
    if is_favorite is not None:
        query = query.filter(Prompt.is_favorite == is_favorite)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            Prompt.name.ilike(search_term) | 
            Prompt.description.ilike(search_term)
        )
    
    return query.order_by(desc(Prompt.updated_at)).offset(skip).limit(limit).all()


def create_prompt(db: Session, prompt_in: PromptCreate, owner_id: str, team_id: Optional[str] = None) -> Prompt:
    # Create the prompt
    db_prompt = Prompt(
        name=prompt_in.name,
        description=prompt_in.description,
        category=prompt_in.category,
        is_public=prompt_in.is_public,
        is_favorite=prompt_in.is_favorite,
        tags=prompt_in.tags,
        owner_id=owner_id,
        team_id=team_id
    )
    db.add(db_prompt)
    db.flush()  # Flush to get the prompt ID
    
    # Create the initial version
    db_version = PromptVersion(
        prompt_id=db_prompt.id,
        content=prompt_in.content,
        version_number=1,
        model_settings=prompt_in.model_settings,
        notes="Initial version",
        created_by_id=owner_id
    )
    db.add(db_version)
    
    # Create variables
    for var in prompt_in.variables:
        db_var = PromptVariable(
            prompt_id=db_prompt.id,
            name=var.name,
            description=var.description,
            default_value=var.default_value,
            is_required=var.is_required,
            variable_type=var.variable_type,
            options=var.options
        )
        db.add(db_var)
    
    # Create analytics record
    db_analytics = PromptAnalytics(prompt_id=db_prompt.id)
    db.add(db_analytics)
    
    db.commit()
    db.refresh(db_prompt)
    return db_prompt


def update_prompt(db: Session, prompt_id: str, prompt_in: PromptUpdate) -> Optional[Prompt]:
    db_prompt = get_prompt(db, prompt_id=prompt_id)
    if not db_prompt:
        return None
    
    update_data = prompt_in.dict(exclude_unset=True)
    
    # Handle content and model_settings separately as they go into a new version
    content = update_data.pop("content", None)
    model_settings = update_data.pop("model_settings", None)
    
    # Update the prompt fields
    for field, value in update_data.items():
        setattr(db_prompt, field, value)
    
    # If content or model_settings changed, create a new version
    if content is not None or model_settings is not None:
        # Get the latest version number
        latest_version = db.query(PromptVersion).filter(
            PromptVersion.prompt_id == prompt_id
        ).order_by(desc(PromptVersion.version_number)).first()
        
        new_version_number = 1
        if latest_version:
            new_version_number = latest_version.version_number + 1
        
        # Use existing values if not provided
        if content is None and latest_version:
            content = latest_version.content
        
        if model_settings is None and latest_version:
            model_settings = latest_version.model_settings
        
        # Create new version
        db_version = PromptVersion(
            prompt_id=prompt_id,
            content=content,
            version_number=new_version_number,
            model_settings=model_settings,
            notes=f"Update to version {new_version_number}",
            created_by_id=db_prompt.owner_id
        )
        db.add(db_version)
    
    db.add(db_prompt)
    db.commit()
    db.refresh(db_prompt)
    return db_prompt


def delete_prompt(db: Session, prompt_id: str) -> Optional[Prompt]:
    db_prompt = get_prompt(db, prompt_id=prompt_id)
    if not db_prompt:
        return None
    
    db.delete(db_prompt)  # This will cascade delete versions, variables, and analytics
    db.commit()
    return db_prompt


def get_prompt_version(db: Session, version_id: str) -> Optional[PromptVersion]:
    return db.query(PromptVersion).filter(PromptVersion.id == version_id).first()


def get_prompt_versions(db: Session, prompt_id: str) -> List[PromptVersion]:
    return db.query(PromptVersion).filter(
        PromptVersion.prompt_id == prompt_id
    ).order_by(desc(PromptVersion.version_number)).all()


def create_prompt_version(db: Session, version_in: PromptVersionCreate, prompt_id: str, created_by_id: str) -> PromptVersion:
    # Get the latest version number
    latest_version = db.query(PromptVersion).filter(
        PromptVersion.prompt_id == prompt_id
    ).order_by(desc(PromptVersion.version_number)).first()
    
    new_version_number = 1
    if latest_version:
        new_version_number = latest_version.version_number + 1
    
    db_version = PromptVersion(
        prompt_id=prompt_id,
        content=version_in.content,
        version_number=new_version_number if version_in.version_number is None else version_in.version_number,
        model_settings=version_in.model_settings,
        notes=version_in.notes,
        created_by_id=created_by_id
    )
    db.add(db_version)
    db.commit()
    db.refresh(db_version)
    return db_version


def get_prompt_variable(db: Session, variable_id: str) -> Optional[PromptVariable]:
    return db.query(PromptVariable).filter(PromptVariable.id == variable_id).first()


def get_prompt_variables(db: Session, prompt_id: str) -> List[PromptVariable]:
    return db.query(PromptVariable).filter(PromptVariable.prompt_id == prompt_id).all()


def create_prompt_variable(db: Session, variable_in: PromptVariableCreate, prompt_id: str) -> PromptVariable:
    db_variable = PromptVariable(
        prompt_id=prompt_id,
        name=variable_in.name,
        description=variable_in.description,
        default_value=variable_in.default_value,
        is_required=variable_in.is_required,
        variable_type=variable_in.variable_type,
        options=variable_in.options
    )
    db.add(db_variable)
    db.commit()
    db.refresh(db_variable)
    return db_variable


def update_prompt_variable(db: Session, variable_id: str, variable_in: PromptVariableUpdate) -> Optional[PromptVariable]:
    db_variable = get_prompt_variable(db, variable_id=variable_id)
    if not db_variable:
        return None
    
    update_data = variable_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_variable, field, value)
    
    db.add(db_variable)
    db.commit()
    db.refresh(db_variable)
    return db_variable


def delete_prompt_variable(db: Session, variable_id: str) -> Optional[PromptVariable]:
    db_variable = get_prompt_variable(db, variable_id=variable_id)
    if not db_variable:
        return None
    
    db.delete(db_variable)
    db.commit()
    return db_variable


def get_prompt_category(db: Session, category_id: str) -> Optional[PromptCategory]:
    return db.query(PromptCategory).filter(PromptCategory.id == category_id).first()


def get_prompt_categories(db: Session, skip: int = 0, limit: int = 100) -> List[PromptCategory]:
    return db.query(PromptCategory).offset(skip).limit(limit).all()


def create_prompt_category(db: Session, category_in: PromptCategoryCreate) -> PromptCategory:
    db_category = PromptCategory(
        name=category_in.name,
        description=category_in.description
    )
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def update_prompt_category(db: Session, category_id: str, category_in: PromptCategoryUpdate) -> Optional[PromptCategory]:
    db_category = get_prompt_category(db, category_id=category_id)
    if not db_category:
        return None
    
    update_data = category_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_category, field, value)
    
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def delete_prompt_category(db: Session, category_id: str) -> Optional[PromptCategory]:
    db_category = get_prompt_category(db, category_id=category_id)
    if not db_category:
        return None
    
    db.delete(db_category)
    db.commit()
    return db_category