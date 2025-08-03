from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class PromptVariableBase(BaseModel):
    name: str
    description: Optional[str] = None
    default_value: Optional[str] = None
    is_required: bool = True
    variable_type: str = "text"  # text, number, boolean, select
    options: Optional[List[str]] = None  # For select type


class PromptVariableCreate(PromptVariableBase):
    pass


class PromptVariableUpdate(PromptVariableBase):
    name: Optional[str] = None
    is_required: Optional[bool] = None
    variable_type: Optional[str] = None


class PromptVariableInDBBase(PromptVariableBase):
    id: str
    prompt_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class PromptVariableResponse(PromptVariableInDBBase):
    pass


class PromptCategoryBase(BaseModel):
    name: str
    description: Optional[str] = None


class PromptCategoryCreate(PromptCategoryBase):
    pass


class PromptCategoryUpdate(PromptCategoryBase):
    name: Optional[str] = None


class PromptCategoryInDBBase(PromptCategoryBase):
    id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class PromptCategoryResponse(PromptCategoryInDBBase):
    pass


class PromptVersionBase(BaseModel):
    content: str
    version_number: int
    model_settings: Dict[str, Any] = Field(default_factory=dict)
    notes: Optional[str] = None


class PromptVersionCreate(PromptVersionBase):
    pass


class PromptVersionUpdate(PromptVersionBase):
    content: Optional[str] = None
    version_number: Optional[int] = None
    model_settings: Optional[Dict[str, Any]] = None


class PromptVersionInDBBase(PromptVersionBase):
    id: str
    prompt_id: str
    created_at: datetime
    created_by_id: str

    class Config:
        orm_mode = True


class PromptVersionResponse(PromptVersionInDBBase):
    pass


class PromptBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    is_public: bool = False
    is_favorite: bool = False
    tags: List[str] = Field(default_factory=list)


class PromptCreate(PromptBase):
    content: str
    model_settings: Dict[str, Any] = Field(default_factory=dict)
    variables: List[PromptVariableCreate] = Field(default_factory=list)


class PromptUpdate(PromptBase):
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    is_public: Optional[bool] = None
    is_favorite: Optional[bool] = None
    tags: Optional[List[str]] = None
    content: Optional[str] = None
    model_settings: Optional[Dict[str, Any]] = None


class PromptInDBBase(PromptBase):
    id: str
    owner_id: str
    team_id: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class PromptResponse(PromptInDBBase):
    current_version: Optional[PromptVersionResponse] = None
    variables: List[PromptVariableResponse] = Field(default_factory=list)


class PromptDetailResponse(PromptResponse):
    versions: List[PromptVersionResponse] = Field(default_factory=list)


class PromptExecuteRequest(BaseModel):
    prompt_id: str
    variables: Dict[str, Any] = Field(default_factory=dict)
    model_override: Optional[Dict[str, Any]] = None


class PromptExecuteResponse(BaseModel):
    prompt_id: str
    result: str
    execution_time: float
    token_usage: Dict[str, int] = Field(default_factory=dict)
    model_used: str