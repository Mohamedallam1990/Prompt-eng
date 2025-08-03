from sqlalchemy import Boolean, Column, Integer, String, DateTime, ForeignKey, Table, Float, JSON, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.db.session import Base

class PromptCategory(Base):
    __tablename__ = "prompt_categories"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    color = Column(String, default="#3B82F6")  # Default blue color
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    prompts = relationship("Prompt", back_populates="category")

class PromptVariable(Base):
    __tablename__ = "prompt_variables"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    prompt_id = Column(String, ForeignKey("prompts.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    default_value = Column(String)
    is_required = Column(Boolean, default=True)
    variable_type = Column(String, default="string")  # string, number, boolean, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    prompt = relationship("Prompt", back_populates="variables")

class ModelType(enum.Enum):
    GPT_3_5 = "gpt-3.5-turbo"
    GPT_4 = "gpt-4"
    CLAUDE = "claude-2"
    LLAMA_3 = "llama-3"
    CUSTOM = "custom"

class Prompt(Base):
    __tablename__ = "prompts"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    category_id = Column(String, ForeignKey("prompt_categories.id"))
    owner_id = Column(String, ForeignKey("users.id"))
    team_id = Column(String, ForeignKey("teams.id"), nullable=True)
    is_public = Column(Boolean, default=False)
    is_favorite = Column(Boolean, default=False)
    model_type = Column(Enum(ModelType), default=ModelType.GPT_3_5)
    model_parameters = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    owner = relationship("User", back_populates="prompts")
    team = relationship("Team", back_populates="prompts")
    category = relationship("PromptCategory", back_populates="prompts")
    versions = relationship("PromptVersion", back_populates="prompt", order_by="PromptVersion.version_number.desc()")
    variables = relationship("PromptVariable", back_populates="prompt", cascade="all, delete-orphan")
    analytics = relationship("PromptAnalytics", back_populates="prompt", uselist=False)
    
    # Workflow relationships
    workflow_nodes = relationship("WorkflowNode", back_populates="prompt")

class PromptVersion(Base):
    __tablename__ = "prompt_versions"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    prompt_id = Column(String, ForeignKey("prompts.id"), nullable=False)
    version_number = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    notes = Column(String)
    is_active = Column(Boolean, default=True)
    performance_score = Column(Float, default=0.0)  # Score based on analytics
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by_id = Column(String, ForeignKey("users.id"))
    
    # Relationships
    prompt = relationship("Prompt", back_populates="versions")
    created_by = relationship("User")