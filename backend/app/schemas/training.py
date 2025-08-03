from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
from enum import Enum


class ResourceType(str, Enum):
    ARTICLE = "article"
    VIDEO = "video"
    TEMPLATE = "template"
    CASE_STUDY = "case_study"


class CourseLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None
    level: CourseLevel = CourseLevel.BEGINNER
    duration_minutes: int = 0
    thumbnail_url: Optional[str] = None
    is_featured: bool = False
    is_published: bool = False


class CourseCreate(CourseBase):
    pass


class CourseUpdate(CourseBase):
    title: Optional[str] = None
    level: Optional[CourseLevel] = None
    duration_minutes: Optional[int] = None
    thumbnail_url: Optional[str] = None
    is_featured: Optional[bool] = None
    is_published: Optional[bool] = None


class CourseInDBBase(CourseBase):
    id: str
    created_by_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class CourseResponse(CourseInDBBase):
    pass


class CourseModuleBase(BaseModel):
    title: str
    description: Optional[str] = None
    order: int = 0


class CourseModuleCreate(CourseModuleBase):
    course_id: str


class CourseModuleUpdate(CourseModuleBase):
    title: Optional[str] = None
    order: Optional[int] = None


class CourseModuleInDBBase(CourseModuleBase):
    id: str
    course_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class CourseModuleResponse(CourseModuleInDBBase):
    pass


class CourseLessonBase(BaseModel):
    title: str
    content: Optional[str] = None
    video_url: Optional[str] = None
    duration_minutes: int = 0
    order: int = 0


class CourseLessonCreate(CourseLessonBase):
    module_id: str


class CourseLessonUpdate(CourseLessonBase):
    title: Optional[str] = None
    content: Optional[str] = None
    video_url: Optional[str] = None
    duration_minutes: Optional[int] = None
    order: Optional[int] = None


class CourseLessonInDBBase(CourseLessonBase):
    id: str
    module_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class CourseLessonResponse(CourseLessonInDBBase):
    pass


class CourseModuleWithLessons(CourseModuleResponse):
    lessons: List[CourseLessonResponse] = Field(default_factory=list)


class CourseDetailResponse(CourseResponse):
    modules: List[CourseModuleWithLessons] = Field(default_factory=list)


class CourseEnrollmentBase(BaseModel):
    progress_percentage: float = 0.0


class CourseEnrollmentCreate(CourseEnrollmentBase):
    course_id: str


class CourseEnrollmentUpdate(CourseEnrollmentBase):
    progress_percentage: Optional[float] = None
    completed_at: Optional[datetime] = None


class CourseEnrollmentInDBBase(CourseEnrollmentBase):
    id: str
    user_id: str
    course_id: str
    enrolled_at: datetime
    completed_at: Optional[datetime] = None
    last_accessed_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class CourseEnrollmentResponse(CourseEnrollmentInDBBase):
    course: CourseResponse


class LessonCompletionBase(BaseModel):
    pass


class LessonCompletionCreate(LessonCompletionBase):
    enrollment_id: str
    lesson_id: str


class LessonCompletionInDBBase(LessonCompletionBase):
    id: str
    enrollment_id: str
    lesson_id: str
    completed_at: datetime

    class Config:
        orm_mode = True


class LessonCompletionResponse(LessonCompletionInDBBase):
    pass


class ResourceBase(BaseModel):
    title: str
    description: Optional[str] = None
    resource_type: ResourceType
    content: Optional[str] = None  # For articles and case studies
    url: Optional[str] = None  # For videos and external resources
    thumbnail_url: Optional[str] = None
    is_featured: bool = False
    is_published: bool = False


class ResourceCreate(ResourceBase):
    pass


class ResourceUpdate(ResourceBase):
    title: Optional[str] = None
    description: Optional[str] = None
    resource_type: Optional[ResourceType] = None
    content: Optional[str] = None
    url: Optional[str] = None
    thumbnail_url: Optional[str] = None
    is_featured: Optional[bool] = None
    is_published: Optional[bool] = None


class ResourceInDBBase(ResourceBase):
    id: str
    created_by_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class ResourceResponse(ResourceInDBBase):
    is_favorited: bool = False


class ResourceFavoriteBase(BaseModel):
    pass


class ResourceFavoriteCreate(ResourceFavoriteBase):
    resource_id: str


class ResourceFavoriteInDBBase(ResourceFavoriteBase):
    id: str
    user_id: str
    resource_id: str
    created_at: datetime

    class Config:
        orm_mode = True


class ResourceFavoriteResponse(ResourceFavoriteInDBBase):
    resource: ResourceResponse


class TrainingCenterResponse(BaseModel):
    courses: List[CourseResponse] = Field(default_factory=list)
    resources: List[ResourceResponse] = Field(default_factory=list)
    user_enrollments: List[CourseEnrollmentResponse] = Field(default_factory=list)
    user_favorites: List[ResourceFavoriteResponse] = Field(default_factory=list)