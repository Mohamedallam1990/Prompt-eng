from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.services import training as training_service
from app.schemas.training import (
    CourseResponse, CourseDetailResponse, ResourceResponse,
    CourseEnrollmentResponse, LessonCompletionCreate, ResourceFavoriteResponse,
    TrainingCenterResponse, ResourceType, CourseLevel
)

router = APIRouter()


@router.get("/", response_model=TrainingCenterResponse)
async def get_training_center(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get training center data including courses and resources"""
    # Get courses with user enrollment status
    courses = training_service.get_courses_with_enrollment_status(
        db=db, 
        user_id=current_user.id
    )
    
    # Get resources with user favorite status
    resources = training_service.get_resources_with_favorite_status(
        db=db, 
        user_id=current_user.id
    )
    
    return TrainingCenterResponse(
        courses=courses,
        resources=resources
    )


# Courses endpoints
@router.get("/courses", response_model=List[CourseResponse])
async def get_courses(
    level: Optional[CourseLevel] = Query(None, description="Filter by course level"),
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all courses with optional filtering"""
    return training_service.get_courses_with_enrollment_status(
        db=db, 
        user_id=current_user.id,
        level=level,
        skip=skip,
        limit=limit
    )


@router.get("/courses/{course_id}", response_model=CourseDetailResponse)
async def get_course(
    course_id: str = Path(..., description="The ID of the course"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get detailed information about a specific course"""
    course = training_service.get_course_detail(
        db=db, 
        course_id=course_id, 
        user_id=current_user.id
    )
    
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    return course


@router.post("/courses/{course_id}/enroll", response_model=CourseEnrollmentResponse)
async def enroll_in_course(
    course_id: str = Path(..., description="The ID of the course"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Enroll the current user in a course"""
    # Check if course exists
    course = training_service.get_course(db=db, course_id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    # Check if user is already enrolled
    existing_enrollment = training_service.get_course_enrollment(
        db=db, 
        course_id=course_id, 
        user_id=current_user.id
    )
    
    if existing_enrollment:
        return existing_enrollment
    
    # Create new enrollment
    enrollment = training_service.create_course_enrollment(
        db=db, 
        course_id=course_id, 
        user_id=current_user.id
    )
    
    return enrollment


@router.post("/courses/{course_id}/modules/{module_id}/lessons/{lesson_id}/complete", response_model=CourseEnrollmentResponse)
async def complete_lesson(
    course_id: str = Path(..., description="The ID of the course"),
    module_id: str = Path(..., description="The ID of the module"),
    lesson_id: str = Path(..., description="The ID of the lesson"),
    completion_data: LessonCompletionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Mark a lesson as completed"""
    # Check if user is enrolled in the course
    enrollment = training_service.get_course_enrollment(
        db=db, 
        course_id=course_id, 
        user_id=current_user.id
    )
    
    if not enrollment:
        raise HTTPException(status_code=404, detail="Course enrollment not found")
    
    # Check if lesson exists and belongs to the specified module and course
    lesson = training_service.get_lesson(db=db, lesson_id=lesson_id)
    if not lesson or lesson.module_id != module_id:
        raise HTTPException(status_code=404, detail="Lesson not found in the specified module")
    
    module = training_service.get_module(db=db, module_id=module_id)
    if not module or module.course_id != course_id:
        raise HTTPException(status_code=404, detail="Module not found in the specified course")
    
    # Create or update lesson completion
    completion = training_service.create_or_update_lesson_completion(
        db=db,
        lesson_id=lesson_id,
        user_id=current_user.id,
        completion_data=completion_data
    )
    
    # Update enrollment progress
    updated_enrollment = training_service.update_enrollment_progress(
        db=db,
        course_id=course_id,
        user_id=current_user.id
    )
    
    return updated_enrollment


# Resources endpoints
@router.get("/resources", response_model=List[ResourceResponse])
async def get_resources(
    resource_type: Optional[ResourceType] = Query(None, description="Filter by resource type"),
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all resources with optional filtering"""
    return training_service.get_resources_with_favorite_status(
        db=db, 
        user_id=current_user.id,
        resource_type=resource_type,
        skip=skip,
        limit=limit
    )


@router.get("/resources/{resource_id}", response_model=ResourceResponse)
async def get_resource(
    resource_id: str = Path(..., description="The ID of the resource"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get detailed information about a specific resource"""
    resource = training_service.get_resource_with_favorite_status(
        db=db, 
        resource_id=resource_id, 
        user_id=current_user.id
    )
    
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    
    return resource


@router.post("/resources/{resource_id}/favorite", response_model=ResourceFavoriteResponse)
async def toggle_resource_favorite(
    resource_id: str = Path(..., description="The ID of the resource"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Toggle favorite status for a resource"""
    # Check if resource exists
    resource = training_service.get_resource(db=db, resource_id=resource_id)
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    
    # Check if user has already favorited this resource
    existing_favorite = training_service.get_resource_favorite(
        db=db, 
        resource_id=resource_id, 
        user_id=current_user.id
    )
    
    if existing_favorite:
        # Remove favorite
        training_service.delete_resource_favorite(
            db=db, 
            resource_id=resource_id, 
            user_id=current_user.id
        )
        return ResourceFavoriteResponse(resource_id=resource_id, is_favorite=False)
    else:
        # Add favorite
        favorite = training_service.create_resource_favorite(
            db=db, 
            resource_id=resource_id, 
            user_id=current_user.id
        )
        return ResourceFavoriteResponse(resource_id=resource_id, is_favorite=True)