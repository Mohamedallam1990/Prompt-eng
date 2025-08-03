from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class PromptAnalyticsBase(BaseModel):
    total_executions: int = 0
    successful_executions: int = 0
    failed_executions: int = 0
    avg_response_time: float = 0.0  # in seconds
    avg_token_usage: int = 0
    last_execution_at: Optional[datetime] = None
    daily_usage: List[Dict[str, Any]] = Field(default_factory=list)  # Array of daily usage counts
    user_ratings: List[Dict[str, Any]] = Field(default_factory=list)  # Array of user ratings
    avg_rating: float = 0.0  # Average user rating
    optimization_score: float = 0.0  # AI-calculated optimization score
    optimization_suggestions: List[str] = Field(default_factory=list)  # Array of suggestions


class PromptAnalyticsCreate(PromptAnalyticsBase):
    prompt_id: str


class PromptAnalyticsUpdate(PromptAnalyticsBase):
    total_executions: Optional[int] = None
    successful_executions: Optional[int] = None
    failed_executions: Optional[int] = None
    avg_response_time: Optional[float] = None
    avg_token_usage: Optional[int] = None
    last_execution_at: Optional[datetime] = None
    daily_usage: Optional[List[Dict[str, Any]]] = None
    user_ratings: Optional[List[Dict[str, Any]]] = None
    avg_rating: Optional[float] = None
    optimization_score: Optional[float] = None
    optimization_suggestions: Optional[List[str]] = None


class PromptAnalyticsInDBBase(PromptAnalyticsBase):
    id: str
    prompt_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class PromptAnalyticsResponse(PromptAnalyticsInDBBase):
    pass


class WorkflowAnalyticsBase(BaseModel):
    total_executions: int = 0
    successful_executions: int = 0
    failed_executions: int = 0
    avg_execution_time: float = 0.0  # in seconds
    last_execution_at: Optional[datetime] = None
    daily_runs: List[Dict[str, Any]] = Field(default_factory=list)  # Array of daily run counts
    node_performance: Dict[str, Any] = Field(default_factory=dict)  # Performance metrics by node
    error_counts_by_node: Dict[str, int] = Field(default_factory=dict)  # Error counts by node
    optimization_score: float = 0.0  # AI-calculated optimization score
    optimization_suggestions: List[str] = Field(default_factory=list)  # Array of suggestions


class WorkflowAnalyticsCreate(WorkflowAnalyticsBase):
    workflow_id: str


class WorkflowAnalyticsUpdate(WorkflowAnalyticsBase):
    total_executions: Optional[int] = None
    successful_executions: Optional[int] = None
    failed_executions: Optional[int] = None
    avg_execution_time: Optional[float] = None
    last_execution_at: Optional[datetime] = None
    daily_runs: Optional[List[Dict[str, Any]]] = None
    node_performance: Optional[Dict[str, Any]] = None
    error_counts_by_node: Optional[Dict[str, int]] = None
    optimization_score: Optional[float] = None
    optimization_suggestions: Optional[List[str]] = None


class WorkflowAnalyticsInDBBase(WorkflowAnalyticsBase):
    id: str
    workflow_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class WorkflowAnalyticsResponse(WorkflowAnalyticsInDBBase):
    pass


class UserAnalyticsBase(BaseModel):
    prompt_count: int = 0
    workflow_count: int = 0
    prompt_executions: int = 0
    workflow_executions: int = 0
    last_active_at: Optional[datetime] = None
    activity_by_day: List[Dict[str, Any]] = Field(default_factory=list)  # Array of daily activity
    favorite_categories: List[Dict[str, Any]] = Field(default_factory=list)  # Most used categories
    skill_scores: Dict[str, float] = Field(default_factory=dict)  # Scores in different skill areas


class UserAnalyticsCreate(UserAnalyticsBase):
    user_id: str


class UserAnalyticsUpdate(UserAnalyticsBase):
    prompt_count: Optional[int] = None
    workflow_count: Optional[int] = None
    prompt_executions: Optional[int] = None
    workflow_executions: Optional[int] = None
    last_active_at: Optional[datetime] = None
    activity_by_day: Optional[List[Dict[str, Any]]] = None
    favorite_categories: Optional[List[Dict[str, Any]]] = None
    skill_scores: Optional[Dict[str, float]] = None


class UserAnalyticsInDBBase(UserAnalyticsBase):
    id: str
    user_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class UserAnalyticsResponse(UserAnalyticsInDBBase):
    pass


class AnalyticsDashboardResponse(BaseModel):
    prompt_usage_over_time: List[Dict[str, Any]] = Field(default_factory=list)
    workflow_runs_over_time: List[Dict[str, Any]] = Field(default_factory=list)
    top_prompts: List[Dict[str, Any]] = Field(default_factory=list)
    top_workflows: List[Dict[str, Any]] = Field(default_factory=list)
    optimization_suggestions: List[Dict[str, Any]] = Field(default_factory=list)
    user_activity: Optional[Dict[str, Any]] = None