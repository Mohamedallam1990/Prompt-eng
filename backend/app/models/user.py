from sqlalchemy import Boolean, Column, Integer, String, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.db.session import Base

# Association table for user-team relationship
user_team = Table(
    "user_team",
    Base.metadata,
    Column("user_id", String, ForeignKey("users.id")),
    Column("team_id", String, ForeignKey("teams.id")),
)

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, index=True)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    prompts = relationship("Prompt", back_populates="owner")
    workflows = relationship("Workflow", back_populates="owner")
    teams = relationship("Team", secondary=user_team, back_populates="members")
    progress = relationship("UserProgress", back_populates="user")

class Team(Base):
    __tablename__ = "teams"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    members = relationship("User", secondary=user_team, back_populates="teams")
    prompts = relationship("Prompt", back_populates="team")
    workflows = relationship("Workflow", back_populates="team")