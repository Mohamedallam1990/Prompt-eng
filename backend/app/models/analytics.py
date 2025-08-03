from sqlalchemy import Boolean, Column, Integer, String, DateTime, ForeignKey, Table, Float, JSON, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.db.session import Base

class PromptAnalytics(Base):
    __tablename__ = "prompt_analytics"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    prompt_id = Column(String, ForeignKey("prompts.id"), unique=True, nullable=False)
    total_executions = Column(Integer, default=0)
    successful_executions = Column(Integer, default=0)
    failed_executions = Column(Integer, default=0)
    avg_response_time = Column(Float, default=0.0)  # in seconds
    avg_token_usage = Column(Integer, default=0)
    last_execution_at = Column(DateTime(timezone=True), nullable=True)
    daily_usage = Column(JSON, default=[])  # Array of daily usage counts
    user_ratings = Column(JSON, default=[])  # Array of user ratings
    avg_rating = Column(Float, default=0.0)  # Average user rating
    optimization_score = Column(Float, default=0.0)  # AI-calculated optimization score
    optimization_suggestions = Column(JSON, default=[])  # Array of suggestions
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    prompt = relationship("Prompt", back_populates="analytics")

class WorkflowAnalytics(Base):
    __tablename__ = "workflow_analytics"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    workflow_id = Column(String, ForeignKey("workflows.id"), unique=True, nullable=False)
    total_executions = Column(Integer, default=0)
    successful_executions = Column(Integer, default=0)
    failed_executions = Column(Integer, default=0)
    avg_execution_time = Column(Float, default=0.0)  # in seconds
    last_execution_at = Column(DateTime(timezone=True), nullable=True)
    daily_runs = Column(JSON, default=[])  # Array of daily run counts
    node_performance = Column(JSON, default={})  # Performance metrics by node
    error_counts_by_node = Column(JSON, default={})  # Error counts by node
    optimization_score = Column(Float, default=0.0)  # AI-calculated optimization score
    optimization_suggestions = Column(JSON, default=[])  # Array of suggestions
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    workflow = relationship("Workflow", back_populates="analytics")

class UserAnalytics(Base):
    __tablename__ = "user_analytics"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), unique=True, nullable=False)
    prompt_count = Column(Integer, default=0)
    workflow_count = Column(Integer, default=0)
    prompt_executions = Column(Integer, default=0)
    workflow_executions = Column(Integer, default=0)
    last_active_at = Column(DateTime(timezone=True), nullable=True)
    activity_by_day = Column(JSON, default=[])  # Array of daily activity
    favorite_categories = Column(JSON, default=[])  # Most used categories
    skill_scores = Column(JSON, default={})  # Scores in different skill areas
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User")