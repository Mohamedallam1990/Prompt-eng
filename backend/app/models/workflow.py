from sqlalchemy import Boolean, Column, Integer, String, DateTime, ForeignKey, Table, Float, JSON, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.db.session import Base

class NodeType(enum.Enum):
    TRIGGER = "trigger"
    PROMPT = "prompt"
    CONDITION = "condition"
    ACTION = "action"
    OUTPUT = "output"

class ExecutionStatus(enum.Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    category = Column(String, index=True)
    owner_id = Column(String, ForeignKey("users.id"))
    team_id = Column(String, ForeignKey("teams.id"), nullable=True)
    is_active = Column(Boolean, default=True)
    is_public = Column(Boolean, default=False)
    is_favorite = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    owner = relationship("User", back_populates="workflows")
    team = relationship("Team", back_populates="workflows")
    nodes = relationship("WorkflowNode", back_populates="workflow", cascade="all, delete-orphan")
    edges = relationship("WorkflowEdge", back_populates="workflow", cascade="all, delete-orphan")
    executions = relationship("WorkflowExecution", back_populates="workflow")
    analytics = relationship("WorkflowAnalytics", back_populates="workflow", uselist=False)

class WorkflowNode(Base):
    __tablename__ = "workflow_nodes"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    workflow_id = Column(String, ForeignKey("workflows.id"), nullable=False)
    node_id = Column(String, nullable=False)  # ID used in the frontend
    node_type = Column(Enum(NodeType), nullable=False)
    label = Column(String, nullable=False)
    description = Column(String)
    position_x = Column(Float, nullable=False)
    position_y = Column(Float, nullable=False)
    config = Column(JSON, default={})  # Node-specific configuration
    prompt_id = Column(String, ForeignKey("prompts.id"), nullable=True)  # Only for prompt nodes
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    workflow = relationship("Workflow", back_populates="nodes")
    prompt = relationship("Prompt", back_populates="workflow_nodes")
    source_edges = relationship("WorkflowEdge", foreign_keys="WorkflowEdge.source_id", back_populates="source")
    target_edges = relationship("WorkflowEdge", foreign_keys="WorkflowEdge.target_id", back_populates="target")

class WorkflowEdge(Base):
    __tablename__ = "workflow_edges"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    workflow_id = Column(String, ForeignKey("workflows.id"), nullable=False)
    edge_id = Column(String, nullable=False)  # ID used in the frontend
    source_id = Column(String, ForeignKey("workflow_nodes.id"), nullable=False)
    target_id = Column(String, ForeignKey("workflow_nodes.id"), nullable=False)
    label = Column(String)
    condition = Column(String)  # Condition expression for conditional edges
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    workflow = relationship("Workflow", back_populates="edges")
    source = relationship("WorkflowNode", foreign_keys=[source_id], back_populates="source_edges")
    target = relationship("WorkflowNode", foreign_keys=[target_id], back_populates="target_edges")

class WorkflowExecution(Base):
    __tablename__ = "workflow_executions"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    workflow_id = Column(String, ForeignKey("workflows.id"), nullable=False)
    status = Column(Enum(ExecutionStatus), default=ExecutionStatus.PENDING)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    duration_seconds = Column(Float, nullable=True)
    input_data = Column(JSON, default={})
    output_data = Column(JSON, default={})
    error_message = Column(String, nullable=True)
    triggered_by_id = Column(String, ForeignKey("users.id"), nullable=True)
    
    # Relationships
    workflow = relationship("Workflow", back_populates="executions")
    triggered_by = relationship("User")
    node_executions = relationship("NodeExecution", back_populates="workflow_execution", cascade="all, delete-orphan")

class NodeExecution(Base):
    __tablename__ = "node_executions"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    workflow_execution_id = Column(String, ForeignKey("workflow_executions.id"), nullable=False)
    node_id = Column(String, ForeignKey("workflow_nodes.id"), nullable=False)
    status = Column(Enum(ExecutionStatus), default=ExecutionStatus.PENDING)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    duration_seconds = Column(Float, nullable=True)
    input_data = Column(JSON, default={})
    output_data = Column(JSON, default={})
    error_message = Column(String, nullable=True)
    
    # Relationships
    workflow_execution = relationship("WorkflowExecution", back_populates="node_executions")
    node = relationship("WorkflowNode")