from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.training import (
    Course, CourseModule, CourseLesson, CourseEnrollment, LessonCompletion,
    Resource, ResourceFavorite, ResourceType, CourseLevel
)
from app.schemas.training import (
    CourseCreate, CourseUpdate,
    CourseModuleCreate, CourseModuleUpdate,
    CourseLessonCreate, CourseLessonUpdate,
    CourseEnrollmentCreate, CourseEnrollmentUpdate,
    ResourceCreate, ResourceUpdate
)


# Course functions
def get_course(db: Session, course_id: str) -> Optional[Course]:
    return db.query(Course).filter(Course.id == course_id).first()


def get_courses(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    level: Optional[CourseLevel] = None,
    is_featured: Optional[bool] = None,
    is_published: Optional[bool] = None,
    search: Optional[str] = None
) -> List[Course]:
    query = db.query(Course)
    
    if level:
        query = query.filter(Course.level == level)
    
    if is_featured is not None:
        query = query.filter(Course.is_featured == is_featured)
    
    if is_published is not None:
        query = query.filter(Course.is_published == is_published)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            Course.title.ilike(search_term) | 
            Course.description.ilike(search_term)
        )
    
    return query.order_by(desc(Course.created_at)).offset(skip).limit(limit).all()


def create_course(db: Session, course_in: CourseCreate, created_by_id: str) -> Course:
    db_course = Course(
        title=course_in.title,
        description=course_in.description,
        level=course_in.level,
        duration_minutes=course_in.duration_minutes,
        thumbnail_url=course_in.thumbnail_url,
        is_featured=course_in.is_featured,
        is_published=course_in.is_published,
        created_by_id=created_by_id
    )
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def update_course(db: Session, course_id: str, course_in: CourseUpdate) -> Optional[Course]:
    db_course = get_course(db, course_id=course_id)
    if not db_course:
        return None
    
    update_data = course_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_course, field, value)
    
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def delete_course(db: Session, course_id: str) -> Optional[Course]:
    db_course = get_course(db, course_id=course_id)
    if not db_course:
        return None
    
    db.delete(db_course)  # This will cascade delete modules, lessons, and enrollments
    db.commit()
    return db_course


# Course Module functions
def get_course_module(db: Session, module_id: str) -> Optional[CourseModule]:
    return db.query(CourseModule).filter(CourseModule.id == module_id).first()


def get_course_modules(db: Session, course_id: str) -> List[CourseModule]:
    return db.query(CourseModule).filter(
        CourseModule.course_id == course_id
    ).order_by(asc(CourseModule.order)).all()


def create_course_module(db: Session, module_in: CourseModuleCreate) -> CourseModule:
    db_module = CourseModule(
        course_id=module_in.course_id,
        title=module_in.title,
        description=module_in.description,
        order=module_in.order
    )
    db.add(db_module)
    db.commit()
    db.refresh(db_module)
    return db_module


def update_course_module(db: Session, module_id: str, module_in: CourseModuleUpdate) -> Optional[CourseModule]:
    db_module = get_course_module(db, module_id=module_id)
    if not db_module:
        return None
    
    update_data = module_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_module, field, value)
    
    db.add(db_module)
    db.commit()
    db.refresh(db_module)
    return db_module


def delete_course_module(db: Session, module_id: str) -> Optional[CourseModule]:
    db_module = get_course_module(db, module_id=module_id)
    if not db_module:
        return None
    
    db.delete(db_module)  # This will cascade delete lessons
    db.commit()
    return db_module


# Course Lesson functions
def get_course_lesson(db: Session, lesson_id: str) -> Optional[CourseLesson]:
    return db.query(CourseLesson).filter(CourseLesson.id == lesson_id).first()


def get_course_lessons(db: Session, module_id: str) -> List[CourseLesson]:
    return db.query(CourseLesson).filter(
        CourseLesson.module_id == module_id
    ).order_by(asc(CourseLesson.order)).all()


def create_course_lesson(db: Session, lesson_in: CourseLessonCreate) -> CourseLesson:
    db_lesson = CourseLesson(
        module_id=lesson_in.module_id,
        title=lesson_in.title,
        content=lesson_in.content,
        video_url=lesson_in.video_url,
        duration_minutes=lesson_in.duration_minutes,
        order=lesson_in.order
    )
    db.add(db_lesson)
    db.commit()
    db.refresh(db_lesson)
    return db_lesson


def update_course_lesson(db: Session, lesson_id: str, lesson_in: CourseLessonUpdate) -> Optional[CourseLesson]:
    db_lesson = get_course_lesson(db, lesson_id=lesson_id)
    if not db_lesson:
        return None
    
    update_data = lesson_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_lesson, field, value)
    
    db.add(db_lesson)
    db.commit()
    db.refresh(db_lesson)
    return db_lesson


def delete_course_lesson(db: Session, lesson_id: str) -> Optional[CourseLesson]:
    db_lesson = get_course_lesson(db, lesson_id=lesson_id)
    if not db_lesson:
        return None
    
    db.delete(db_lesson)  # This will cascade delete completions
    db.commit()
    return db_lesson


# Course Enrollment functions
def get_course_enrollment(db: Session, enrollment_id: str) -> Optional[CourseEnrollment]:
    return db.query(CourseEnrollment).filter(CourseEnrollment.id == enrollment_id).first()


def get_user_enrollments(db: Session, user_id: str, skip: int = 0, limit: int = 100) -> List[CourseEnrollment]:
    return db.query(CourseEnrollment).filter(
        CourseEnrollment.user_id == user_id
    ).order_by(desc(CourseEnrollment.enrolled_at)).offset(skip).limit(limit).all()


def get_course_enrollments(db: Session, course_id: str, skip: int = 0, limit: int = 100) -> List[CourseEnrollment]:
    return db.query(CourseEnrollment).filter(
        CourseEnrollment.course_id == course_id
    ).order_by(desc(CourseEnrollment.enrolled_at)).offset(skip).limit(limit).all()


def get_user_course_enrollment(db: Session, user_id: str, course_id: str) -> Optional[CourseEnrollment]:
    return db.query(CourseEnrollment).filter(
        CourseEnrollment.user_id == user_id,
        CourseEnrollment.course_id == course_id
    ).first()


def create_course_enrollment(db: Session, enrollment_in: CourseEnrollmentCreate, user_id: str) -> CourseEnrollment:
    db_enrollment = CourseEnrollment(
        user_id=user_id,
        course_id=enrollment_in.course_id,
        progress_percentage=enrollment_in.progress_percentage
    )
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


def update_course_enrollment(db: Session, enrollment_id: str, enrollment_in: CourseEnrollmentUpdate) -> Optional[CourseEnrollment]:
    db_enrollment = get_course_enrollment(db, enrollment_id=enrollment_id)
    if not db_enrollment:
        return None
    
    update_data = enrollment_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_enrollment, field, value)
    
    # Update last_accessed_at
    db_enrollment.last_accessed_at = datetime.utcnow()
    
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


def delete_course_enrollment(db: Session, enrollment_id: str) -> Optional[CourseEnrollment]:
    db_enrollment = get_course_enrollment(db, enrollment_id=enrollment_id)
    if not db_enrollment:
        return None
    
    db.delete(db_enrollment)  # This will cascade delete lesson completions
    db.commit()
    return db_enrollment


# Lesson Completion functions
def get_lesson_completion(db: Session, enrollment_id: str, lesson_id: str) -> Optional[LessonCompletion]:
    return db.query(LessonCompletion).filter(
        LessonCompletion.enrollment_id == enrollment_id,
        LessonCompletion.lesson_id == lesson_id
    ).first()


def get_enrollment_completions(db: Session, enrollment_id: str) -> List[LessonCompletion]:
    return db.query(LessonCompletion).filter(
        LessonCompletion.enrollment_id == enrollment_id
    ).all()


def create_lesson_completion(db: Session, enrollment_id: str, lesson_id: str) -> LessonCompletion:
    # Check if already completed
    existing = get_lesson_completion(db, enrollment_id, lesson_id)
    if existing:
        return existing
    
    db_completion = LessonCompletion(
        enrollment_id=enrollment_id,
        lesson_id=lesson_id
    )
    db.add(db_completion)
    
    # Update enrollment progress
    enrollment = get_course_enrollment(db, enrollment_id)
    if enrollment:
        # Get course structure
        course = get_course(db, enrollment.course_id)
        if course:
            total_lessons = 0
            completed_lessons = 0
            
            # Count total lessons in the course
            modules = get_course_modules(db, course.id)
            for module in modules:
                lessons = get_course_lessons(db, module.id)
                total_lessons += len(lessons)
            
            # Count completed lessons
            completions = get_enrollment_completions(db, enrollment_id)
            completed_lessons = len(completions) + 1  # +1 for the current completion
            
            # Update progress percentage
            if total_lessons > 0:
                enrollment.progress_percentage = (completed_lessons / total_lessons) * 100
                
                # If all lessons completed, mark the course as completed
                if completed_lessons >= total_lessons:
                    enrollment.completed_at = datetime.utcnow()
                
                db.add(enrollment)
    
    db.commit()
    db.refresh(db_completion)
    return db_completion


# Resource functions
def get_resource(db: Session, resource_id: str) -> Optional[Resource]:
    return db.query(Resource).filter(Resource.id == resource_id).first()


def get_resources(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    resource_type: Optional[ResourceType] = None,
    is_featured: Optional[bool] = None,
    is_published: Optional[bool] = None,
    search: Optional[str] = None
) -> List[Resource]:
    query = db.query(Resource)
    
    if resource_type:
        query = query.filter(Resource.resource_type == resource_type)
    
    if is_featured is not None:
        query = query.filter(Resource.is_featured == is_featured)
    
    if is_published is not None:
        query = query.filter(Resource.is_published == is_published)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            Resource.title.ilike(search_term) | 
            Resource.description.ilike(search_term)
        )
    
    return query.order_by(desc(Resource.created_at)).offset(skip).limit(limit).all()


def create_resource(db: Session, resource_in: ResourceCreate, created_by_id: str) -> Resource:
    db_resource = Resource(
        title=resource_in.title,
        description=resource_in.description,
        resource_type=resource_in.resource_type,
        content=resource_in.content,
        url=resource_in.url,
        thumbnail_url=resource_in.thumbnail_url,
        is_featured=resource_in.is_featured,
        is_published=resource_in.is_published,
        created_by_id=created_by_id
    )
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource


def update_resource(db: Session, resource_id: str, resource_in: ResourceUpdate) -> Optional[Resource]:
    db_resource = get_resource(db, resource_id=resource_id)
    if not db_resource:
        return None
    
    update_data = resource_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_resource, field, value)
    
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource


def delete_resource(db: Session, resource_id: str) -> Optional[Resource]:
    db_resource = get_resource(db, resource_id=resource_id)
    if not db_resource:
        return None
    
    db.delete(db_resource)  # This will cascade delete favorites
    db.commit()
    return db_resource


# Resource Favorite functions
def get_resource_favorite(db: Session, user_id: str, resource_id: str) -> Optional[ResourceFavorite]:
    return db.query(ResourceFavorite).filter(
        ResourceFavorite.user_id == user_id,
        ResourceFavorite.resource_id == resource_id
    ).first()


def get_user_resource_favorites(db: Session, user_id: str, skip: int = 0, limit: int = 100) -> List[ResourceFavorite]:
    return db.query(ResourceFavorite).filter(
        ResourceFavorite.user_id == user_id
    ).order_by(desc(ResourceFavorite.created_at)).offset(skip).limit(limit).all()


def create_resource_favorite(db: Session, user_id: str, resource_id: str) -> ResourceFavorite:
    # Check if already favorited
    existing = get_resource_favorite(db, user_id, resource_id)
    if existing:
        return existing
    
    db_favorite = ResourceFavorite(
        user_id=user_id,
        resource_id=resource_id
    )
    db.add(db_favorite)
    db.commit()
    db.refresh(db_favorite)
    return db_favorite


def delete_resource_favorite(db: Session, user_id: str, resource_id: str) -> Optional[ResourceFavorite]:
    db_favorite = get_resource_favorite(db, user_id, resource_id)
    if not db_favorite:
        return None
    
    db.delete(db_favorite)
    db.commit()
    return db_favorite