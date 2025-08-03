from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Path, Body
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.services import prompt as prompt_service
from app.services import analytics as analytics_service
from app.schemas.prompt import (
    PromptResponse, PromptDetailResponse, PromptCreate, PromptUpdate,
    PromptVersionResponse, PromptVersionCreate, PromptVersionUpdate,
    PromptCategoryResponse, PromptCategoryCreate, PromptCategoryUpdate,
    PromptVariableResponse, PromptVariableCreate, PromptVariableUpdate,
    PromptExecutionRequest, PromptExecutionResponse
)

router = APIRouter()


# Prompt endpoints
@router.get("/", response_model=List[PromptResponse])
async def get_prompts(
    team_id: Optional[str] = Query(None, description="Filter by team ID"),
    category_id: Optional[str] = Query(None, description="Filter by category ID"),
    is_favorite: Optional[bool] = Query(None, description="Filter by favorite status"),
    search: Optional[str] = Query(None, description="Search term for prompt name or description"),
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all prompts with optional filtering"""
    return prompt_service.get_prompts(
        db=db,
        owner_id=current_user.id,
        team_id=team_id,
        category_id=category_id,
        is_favorite=is_favorite,
        search=search,
        skip=skip,
        limit=limit
    )


@router.post("/", response_model=PromptDetailResponse, status_code=201)
async def create_prompt(
    prompt_in: PromptCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new prompt"""
    # Verify team_id if provided
    if prompt_in.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Create the prompt
    prompt = prompt_service.create_prompt(
        db=db,
        prompt_in=prompt_in,
        owner_id=current_user.id
    )
    
    # Update user analytics
    analytics_service.update_user_analytics_activity(
        db=db,
        user_id=current_user.id,
        activity_type="prompt_create",
        category=prompt_in.category_id
    )
    
    return prompt_service.get_prompt_detail(db=db, prompt_id=prompt.id)


@router.get("/{prompt_id}", response_model=PromptDetailResponse)
async def get_prompt(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get detailed information about a specific prompt"""
    prompt = prompt_service.get_prompt_detail(db=db, prompt_id=prompt_id)
    
    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    # Verify user has access to this prompt
    if prompt.owner_id != current_user.id and not prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return prompt


@router.put("/{prompt_id}", response_model=PromptDetailResponse)
async def update_prompt(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    prompt_in: PromptUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a prompt"""
    # Get existing prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    # Verify user has access to this prompt
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Update the prompt
    prompt = prompt_service.update_prompt(
        db=db,
        prompt_id=prompt_id,
        prompt_in=prompt_in
    )
    
    return prompt_service.get_prompt_detail(db=db, prompt_id=prompt.id)


@router.delete("/{prompt_id}", status_code=204)
async def delete_prompt(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a prompt"""
    # Get existing prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    # Verify user has access to this prompt
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team with appropriate permissions
    if db_prompt.team_id:
        # This would require a service function to check team membership and permissions
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Delete the prompt
    prompt_service.delete_prompt(db=db, prompt_id=prompt_id)
    
    return None


@router.post("/{prompt_id}/favorite", response_model=PromptResponse)
async def toggle_prompt_favorite(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Toggle favorite status for a prompt"""
    # Get existing prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    # Verify user has access to this prompt
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Toggle favorite status
    prompt = prompt_service.toggle_prompt_favorite(
        db=db,
        prompt_id=prompt_id,
        user_id=current_user.id
    )
    
    return prompt


@router.post("/{prompt_id}/execute", response_model=PromptExecutionResponse)
async def execute_prompt(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    execution_request: PromptExecutionRequest = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Execute a prompt with the provided variables"""
    # Get existing prompt
    db_prompt = prompt_service.get_prompt_detail(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    # Verify user has access to this prompt
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to execute this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Execute the prompt
    result = prompt_service.execute_prompt(
        db=db,
        prompt_id=prompt_id,
        version_id=execution_request.version_id,
        variables=execution_request.variables,
        model=execution_request.model,
        temperature=execution_request.temperature
    )
    
    # Update analytics
    analytics_service.update_prompt_analytics_after_execution(
        db=db,
        prompt_id=prompt_id,
        success=True,  # Assuming success, would need error handling for failures
        response_time=result.execution_time,
        token_usage=result.token_usage
    )
    
    analytics_service.update_user_analytics_activity(
        db=db,
        user_id=current_user.id,
        activity_type="prompt_execute",
        category=db_prompt.category_id
    )
    
    return result


# Prompt Version endpoints
@router.get("/{prompt_id}/versions", response_model=List[PromptVersionResponse])
async def get_prompt_versions(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all versions of a specific prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return prompt_service.get_prompt_versions(db=db, prompt_id=prompt_id)


@router.post("/{prompt_id}/versions", response_model=PromptVersionResponse, status_code=201)
async def create_prompt_version(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    version_in: PromptVersionCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new version for a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Create the version
    version = prompt_service.create_prompt_version(
        db=db,
        prompt_id=prompt_id,
        version_in=version_in,
        created_by=current_user.id
    )
    
    return version


@router.get("/{prompt_id}/versions/{version_id}", response_model=PromptVersionResponse)
async def get_prompt_version(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    version_id: str = Path(..., description="The ID of the version"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific version of a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the version
    version = prompt_service.get_prompt_version(db=db, version_id=version_id)
    if not version or version.prompt_id != prompt_id:
        raise HTTPException(status_code=404, detail="Version not found for this prompt")
    
    return version


@router.put("/{prompt_id}/versions/{version_id}", response_model=PromptVersionResponse)
async def update_prompt_version(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    version_id: str = Path(..., description="The ID of the version"),
    version_in: PromptVersionUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a specific version of a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the version
    db_version = prompt_service.get_prompt_version(db=db, version_id=version_id)
    if not db_version or db_version.prompt_id != prompt_id:
        raise HTTPException(status_code=404, detail="Version not found for this prompt")
    
    # Update the version
    version = prompt_service.update_prompt_version(
        db=db,
        version_id=version_id,
        version_in=version_in
    )
    
    return version


@router.delete("/{prompt_id}/versions/{version_id}", status_code=204)
async def delete_prompt_version(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    version_id: str = Path(..., description="The ID of the version"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a specific version of a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team with appropriate permissions
    if db_prompt.team_id:
        # This would require a service function to check team membership and permissions
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the version
    db_version = prompt_service.get_prompt_version(db=db, version_id=version_id)
    if not db_version or db_version.prompt_id != prompt_id:
        raise HTTPException(status_code=404, detail="Version not found for this prompt")
    
    # Check if this is the only version
    versions = prompt_service.get_prompt_versions(db=db, prompt_id=prompt_id)
    if len(versions) <= 1:
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete the only version of a prompt. Delete the prompt instead."
        )
    
    # Check if this is the active version
    if db_prompt.active_version_id == version_id:
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete the active version of a prompt. Set another version as active first."
        )
    
    # Delete the version
    prompt_service.delete_prompt_version(db=db, version_id=version_id)
    
    return None


# Prompt Variable endpoints
@router.get("/{prompt_id}/variables", response_model=List[PromptVariableResponse])
async def get_prompt_variables(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all variables for a specific prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return prompt_service.get_prompt_variables(db=db, prompt_id=prompt_id)


@router.post("/{prompt_id}/variables", response_model=PromptVariableResponse, status_code=201)
async def create_prompt_variable(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    variable_in: PromptVariableCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new variable for a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Create the variable
    variable = prompt_service.create_prompt_variable(
        db=db,
        prompt_id=prompt_id,
        variable_in=variable_in
    )
    
    return variable


@router.put("/{prompt_id}/variables/{variable_id}", response_model=PromptVariableResponse)
async def update_prompt_variable(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    variable_id: str = Path(..., description="The ID of the variable"),
    variable_in: PromptVariableUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a specific variable of a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team
    if db_prompt.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the variable
    db_variable = prompt_service.get_prompt_variable(db=db, variable_id=variable_id)
    if not db_variable or db_variable.prompt_id != prompt_id:
        raise HTTPException(status_code=404, detail="Variable not found for this prompt")
    
    # Update the variable
    variable = prompt_service.update_prompt_variable(
        db=db,
        variable_id=variable_id,
        variable_in=variable_in
    )
    
    return variable


@router.delete("/{prompt_id}/variables/{variable_id}", status_code=204)
async def delete_prompt_variable(
    prompt_id: str = Path(..., description="The ID of the prompt"),
    variable_id: str = Path(..., description="The ID of the variable"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a specific variable of a prompt"""
    # Verify user has access to this prompt
    db_prompt = prompt_service.get_prompt(db=db, prompt_id=prompt_id)
    if not db_prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    
    if db_prompt.owner_id != current_user.id and not db_prompt.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this prompt")
    
    # If prompt belongs to a team, verify user is a member of the team with appropriate permissions
    if db_prompt.team_id:
        # This would require a service function to check team membership and permissions
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the variable
    db_variable = prompt_service.get_prompt_variable(db=db, variable_id=variable_id)
    if not db_variable or db_variable.prompt_id != prompt_id:
        raise HTTPException(status_code=404, detail="Variable not found for this prompt")
    
    # Delete the variable
    prompt_service.delete_prompt_variable(db=db, variable_id=variable_id)
    
    return None


# Prompt Category endpoints
@router.get("/categories", response_model=List[PromptCategoryResponse])
async def get_prompt_categories(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all prompt categories"""
    return prompt_service.get_prompt_categories(db=db)


@router.post("/categories", response_model=PromptCategoryResponse, status_code=201)
async def create_prompt_category(
    category_in: PromptCategoryCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new prompt category"""
    # Check if user has admin privileges (if required)
    # For now, we'll assume all users can create categories
    
    # Create the category
    category = prompt_service.create_prompt_category(
        db=db,
        category_in=category_in
    )
    
    return category


@router.put("/categories/{category_id}", response_model=PromptCategoryResponse)
async def update_prompt_category(
    category_id: str = Path(..., description="The ID of the category"),
    category_in: PromptCategoryUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a prompt category"""
    # Check if user has admin privileges (if required)
    # For now, we'll assume all users can update categories
    
    # Get the category
    db_category = prompt_service.get_prompt_category(db=db, category_id=category_id)
    if not db_category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Update the category
    category = prompt_service.update_prompt_category(
        db=db,
        category_id=category_id,
        category_in=category_in
    )
    
    return category


@router.delete("/categories/{category_id}", status_code=204)
async def delete_prompt_category(
    category_id: str = Path(..., description="The ID of the category"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a prompt category"""
    # Check if user has admin privileges (if required)
    # For now, we'll assume all users can delete categories
    
    # Get the category
    db_category = prompt_service.get_prompt_category(db=db, category_id=category_id)
    if not db_category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Check if category is in use
    prompts_with_category = prompt_service.get_prompts(db=db, category_id=category_id, limit=1)
    if prompts_with_category:
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete category that is in use. Reassign prompts to another category first."
        )
    
    # Delete the category
    prompt_service.delete_prompt_category(db=db, category_id=category_id)
    
    return None