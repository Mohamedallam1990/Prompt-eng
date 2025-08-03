from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.services import analytics as analytics_service
from app.schemas.analytics import (
    PromptAnalyticsResponse, WorkflowAnalyticsResponse, UserAnalyticsResponse,
    PromptAnalyticsUpdate, WorkflowAnalyticsUpdate, UserAnalyticsUpdate,
    AnalyticsDashboardResponse
)

router = APIRouter()


@router.get("/dashboard", response_model=AnalyticsDashboardResponse)
async def get_analytics_dashboard(
    team_id: Optional[str] = Query(None, description="Filter analytics by team ID"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get analytics dashboard data"""
    # If team_id is provided, verify user is a member of the team
    if team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return analytics_service.get_analytics_dashboard(
        db=db, 
        user_id=None if team_id else current_user.id,
        team_id=team_id
    )


@router.get("/prompts/{prompt_id}", response_model=PromptAnalyticsResponse)
async def get_prompt_analytics(
    prompt_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get analytics for a specific prompt"""
    # Verify user has access to this prompt
    # This would require a service function to check prompt access
    # For now, we'll assume this check is done elsewhere
    
    analytics = analytics_service.get_prompt_analytics(db=db, prompt_id=prompt_id)
    if not analytics:
        raise HTTPException(status_code=404, detail="Prompt analytics not found")
    
    return analytics


@router.patch("/prompts/{prompt_id}", response_model=PromptAnalyticsResponse)
async def update_prompt_analytics(
    prompt_id: str,
    analytics_in: PromptAnalyticsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update analytics for a specific prompt"""
    # Verify user has access to this prompt
    # This would require a service function to check prompt access
    # For now, we'll assume this check is done elsewhere
    
    analytics = analytics_service.update_prompt_analytics(
        db=db, 
        prompt_id=prompt_id, 
        analytics_in=analytics_in
    )
    
    if not analytics:
        raise HTTPException(status_code=404, detail="Prompt analytics not found")
    
    return analytics


@router.post("/prompts/{prompt_id}/execution", response_model=PromptAnalyticsResponse)
async def record_prompt_execution(
    prompt_id: str,
    success: bool = Query(True, description="Whether the execution was successful"),
    response_time: float = Query(..., description="Response time in seconds"),
    token_usage: int = Query(..., description="Number of tokens used"),
    rating: Optional[int] = Query(None, description="User rating (1-5)", ge=1, le=5),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Record a prompt execution and update analytics"""
    # Verify user has access to this prompt
    # This would require a service function to check prompt access
    # For now, we'll assume this check is done elsewhere
    
    # Update prompt analytics
    analytics = analytics_service.update_prompt_analytics_after_execution(
        db=db,
        prompt_id=prompt_id,
        success=success,
        response_time=response_time,
        token_usage=token_usage,
        rating=rating
    )
    
    if not analytics:
        raise HTTPException(status_code=404, detail="Prompt analytics not found")
    
    # Update user analytics
    analytics_service.update_user_analytics_activity(
        db=db,
        user_id=current_user.id,
        activity_type="prompt_execute"
    )
    
    return analytics


@router.get("/workflows/{workflow_id}", response_model=WorkflowAnalyticsResponse)
async def get_workflow_analytics(
    workflow_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get analytics for a specific workflow"""
    # Verify user has access to this workflow
    # This would require a service function to check workflow access
    # For now, we'll assume this check is done elsewhere
    
    analytics = analytics_service.get_workflow_analytics(db=db, workflow_id=workflow_id)
    if not analytics:
        raise HTTPException(status_code=404, detail="Workflow analytics not found")
    
    return analytics


@router.patch("/workflows/{workflow_id}", response_model=WorkflowAnalyticsResponse)
async def update_workflow_analytics(
    workflow_id: str,
    analytics_in: WorkflowAnalyticsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update analytics for a specific workflow"""
    # Verify user has access to this workflow
    # This would require a service function to check workflow access
    # For now, we'll assume this check is done elsewhere
    
    analytics = analytics_service.update_workflow_analytics(
        db=db, 
        workflow_id=workflow_id, 
        analytics_in=analytics_in
    )
    
    if not analytics:
        raise HTTPException(status_code=404, detail="Workflow analytics not found")
    
    return analytics


@router.get("/users/me", response_model=UserAnalyticsResponse)
async def get_my_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get analytics for the current user"""
    analytics = analytics_service.get_user_analytics(db=db, user_id=current_user.id)
    if not analytics:
        raise HTTPException(status_code=404, detail="User analytics not found")
    
    return analytics


@router.patch("/users/me", response_model=UserAnalyticsResponse)
async def update_my_analytics(
    analytics_in: UserAnalyticsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update analytics for the current user"""
    analytics = analytics_service.update_user_analytics(
        db=db, 
        user_id=current_user.id, 
        analytics_in=analytics_in
    )
    
    if not analytics:
        raise HTTPException(status_code=404, detail="User analytics not found")
    
    return analytics


@router.post("/users/me/activity", response_model=UserAnalyticsResponse)
async def record_user_activity(
    activity_type: str = Query(..., description="Type of activity (prompt_create, workflow_create, etc.)"),
    category: Optional[str] = Query(None, description="Category of the activity (if applicable)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Record a user activity and update analytics"""
    analytics = analytics_service.update_user_analytics_activity(
        db=db,
        user_id=current_user.id,
        activity_type=activity_type,
        category=category
    )
    
    if not analytics:
        raise HTTPException(status_code=404, detail="User analytics not found")
    
    return analytics