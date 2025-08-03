from typing import List, Optional, Dict, Any, Union
from datetime import datetime
from pydantic import BaseModel, Field
import uuid
from enum import Enum


class NodeType(str, Enum):
    TRIGGER = "trigger"
    PROMPT = "prompt"
    CONDITION = "condition"
    ACTION = "action"
    OUTPUT = "output"


class ExecutionStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class WorkflowNodeBase(BaseModel):
    node_id: str  # ID used in the frontend
    node_type: NodeType
    label: str
    description: Optional[str] = None
    position_x: float
    position_y: float
    config: Dict[str, Any] = Field(default_factory=dict)  # Node-specific configuration
    prompt_id: Optional[str] = None  # Only for prompt nodes


class WorkflowNodeCreate(WorkflowNodeBase):
    pass


class WorkflowNodeUpdate(WorkflowNodeBase):
    node_id: Optional[str] = None
    node_type: Optional[NodeType] = None
    label: Optional[str] = None
    position_x: Optional[float] = None
    position_y: Optional[float] = None
    config: Optional[Dict[str, Any]] = None
    prompt_id: Optional[str] = None


class WorkflowNodeInDBBase(WorkflowNodeBase):
    id: str
    workflow_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class WorkflowNodeResponse(WorkflowNodeInDBBase):
    pass


class WorkflowEdgeBase(BaseModel):
    edge_id: str  # ID used in the frontend
    source_id: str
    target_id: str
    label: Optional[str] = None
    condition: Optional[str] = None  # Condition expression for conditional edges


class WorkflowEdgeCreate(WorkflowEdgeBase):
    pass


class WorkflowEdgeUpdate(WorkflowEdgeBase):
    edge_id: Optional[str] = None
    source_id: Optional[str] = None
    target_id: Optional[str] = None
    label: Optional[str] = None
    condition: Optional[str] = None


class WorkflowEdgeInDBBase(WorkflowEdgeBase):
    id: str
    workflow_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class WorkflowEdgeResponse(WorkflowEdgeInDBBase):
    pass


class WorkflowBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    is_active: bool = True
    is_public: bool = False
    is_favorite: bool = False


class WorkflowCreate(WorkflowBase):
    nodes: List[WorkflowNodeCreate] = Field(default_factory=list)
    edges: List[WorkflowEdgeCreate] = Field(default_factory=list)


class WorkflowUpdate(WorkflowBase):
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    is_active: Optional[bool] = None
    is_public: Optional[bool] = None
    is_favorite: Optional[bool] = None
    nodes: Optional[List[WorkflowNodeCreate]] = None
    edges: Optional[List[WorkflowEdgeCreate]] = None


class WorkflowInDBBase(WorkflowBase):
    id: str
    owner_id: str
    team_id: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class WorkflowResponse(WorkflowInDBBase):
    pass


class WorkflowDetailResponse(WorkflowResponse):
    nodes: List[WorkflowNodeResponse] = Field(default_factory=list)
    edges: List[WorkflowEdgeResponse] = Field(default_factory=list)


class NodeExecutionBase(BaseModel):
    status: ExecutionStatus = ExecutionStatus.PENDING
    input_data: Dict[str, Any] = Field(default_factory=dict)
    output_data: Dict[str, Any] = Field(default_factory=dict)
    error_message: Optional[str] = None


class NodeExecutionCreate(NodeExecutionBase):
    node_id: str


class NodeExecutionUpdate(NodeExecutionBase):
    status: Optional[ExecutionStatus] = None
    input_data: Optional[Dict[str, Any]] = None
    output_data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None


class NodeExecutionInDBBase(NodeExecutionBase):
    id: str
    workflow_execution_id: str
    node_id: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    duration_seconds: Optional[float] = None

    class Config:
        orm_mode = True


class NodeExecutionResponse(NodeExecutionInDBBase):
    pass


class WorkflowExecutionBase(BaseModel):
    status: ExecutionStatus = ExecutionStatus.PENDING
    input_data: Dict[str, Any] = Field(default_factory=dict)
    output_data: Dict[str, Any] = Field(default_factory=dict)
    error_message: Optional[str] = None


class WorkflowExecutionCreate(WorkflowExecutionBase):
    workflow_id: str


class WorkflowExecutionUpdate(WorkflowExecutionBase):
    status: Optional[ExecutionStatus] = None
    input_data: Optional[Dict[str, Any]] = None
    output_data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None


class WorkflowExecutionInDBBase(WorkflowExecutionBase):
    id: str
    workflow_id: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    duration_seconds: Optional[float] = None
    triggered_by_id: Optional[str] = None

    class Config:
        orm_mode = True


class WorkflowExecutionResponse(WorkflowExecutionInDBBase):
    pass


class WorkflowExecutionDetailResponse(WorkflowExecutionResponse):
    node_executions: List[NodeExecutionResponse] = Field(default_factory=list)