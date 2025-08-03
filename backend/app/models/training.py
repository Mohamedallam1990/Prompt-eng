from sqlalchemy import Boolean, Column, Integer, String, DateTime, ForeignKey, Table, Float, JSON, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.db.session import Base

class ResourceType(enum.Enum):
    ARTICLE = "article"
    VIDEO = "video"
    TEMPLATE = "template"
    CASE_STUDY = "case_study"

class CourseLevel(enum.Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

class Course(Base):
    __tablename__ = "courses"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    description = Column(Text)
    level = Column(Enum(CourseLevel), default=CourseLevel.BEGINNER)
    duration_minutes = Column(Integer, default=0)
    thumbnail_url = Column(String)
    is_featured = Column(Boolean, default=False)
    is_published = Column(Boolean, default=False)
    created_by_id = Column(String, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    created_by = relationship("User")
    modules = relationship("CourseModule", back_populates="course", cascade="all, delete-orphan")
    enrollments = relationship("CourseEnrollment", back_populates="course")

class CourseModule(Base):
    __tablename__ = "course_modules"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    course_id = Column(String, ForeignKey("courses.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    course = relationship("Course", back_populates="modules")
    lessons = relationship("CourseLesson", back_populates="module", cascade="all, delete-orphan")

class CourseLesson(Base):
    __tablename__ = "course_lessons"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    module_id = Column(String, ForeignKey("course_modules.id"), nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text)
    video_url = Column(String)
    duration_minutes = Column(Integer, default=0)
    order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    module = relationship("CourseModule", back_populates="lessons")
    completions = relationship("LessonCompletion", back_populates="lesson")

class CourseEnrollment(Base):
    __tablename__ = "course_enrollments"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    course_id = Column(String, ForeignKey("courses.id"), nullable=False)
    enrolled_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    progress_percentage = Column(Float, default=0.0)
    last_accessed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User")
    course = relationship("Course", back_populates="enrollments")
    lesson_completions = relationship("LessonCompletion", back_populates="enrollment")

class LessonCompletion(Base):
    __tablename__ = "lesson_completions"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    enrollment_id = Column(String, ForeignKey("course_enrollments.id"), nullable=False)
    lesson_id = Column(String, ForeignKey("course_lessons.id"), nullable=False)
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    enrollment = relationship("CourseEnrollment", back_populates="lesson_completions")
    lesson = relationship("CourseLesson", back_populates="completions")

class Resource(Base):
    __tablename__ = "resources"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    description = Column(Text)
    resource_type = Column(Enum(ResourceType), nullable=False)
    content = Column(Text, nullable=True)  # For articles and case studies
    url = Column(String, nullable=True)  # For videos and external resources
    thumbnail_url = Column(String)
    is_featured = Column(Boolean, default=False)
    is_published = Column(Boolean, default=False)
    created_by_id = Column(String, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    created_by = relationship("User")
    favorites = relationship("ResourceFavorite", back_populates="resource")

class ResourceFavorite(Base):
    __tablename__ = "resource_favorites"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    resource_id = Column(String, ForeignKey("resources.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User")
    resource = relationship("Resource", back_populates="favorites")