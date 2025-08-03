from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import desc, func

from app.models.analytics import PromptAnalytics, WorkflowAnalytics, UserAnalytics
from app.models.prompt import Prompt
from app.models.workflow import Workflow
from app.models.user import User
from app.schemas.analytics import (
    PromptAnalyticsUpdate, WorkflowAnalyticsUpdate, UserAnalyticsUpdate,
    AnalyticsDashboardResponse
)


# Prompt Analytics functions
def get_prompt_analytics(db: Session, prompt_id: str) -> Optional[PromptAnalytics]:
    return db.query(PromptAnalytics).filter(PromptAnalytics.prompt_id == prompt_id).first()


def update_prompt_analytics(db: Session, prompt_id: str, analytics_in: PromptAnalyticsUpdate) -> Optional[PromptAnalytics]:
    db_analytics = get_prompt_analytics(db, prompt_id=prompt_id)
    if not db_analytics:
        return None
    
    update_data = analytics_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_analytics, field, value)
    
    db.add(db_analytics)
    db.commit()
    db.refresh(db_analytics)
    return db_analytics


def update_prompt_analytics_after_execution(
    db: Session, 
    prompt_id: str, 
    success: bool, 
    response_time: float, 
    token_usage: int,
    rating: Optional[int] = None
) -> Optional[PromptAnalytics]:
    """Update prompt analytics after a prompt execution"""
    db_analytics = get_prompt_analytics(db, prompt_id=prompt_id)
    if not db_analytics:
        return None
    
    # Update execution counts
    db_analytics.total_executions += 1
    if success:
        db_analytics.successful_executions += 1
    else:
        db_analytics.failed_executions += 1
    
    # Update last execution time
    db_analytics.last_execution_at = datetime.utcnow()
    
    # Update average response time
    if db_analytics.avg_response_time == 0:
        db_analytics.avg_response_time = response_time
    else:
        db_analytics.avg_response_time = (
            (db_analytics.avg_response_time * (db_analytics.total_executions - 1) + response_time) / 
            db_analytics.total_executions
        )
    
    # Update average token usage
    if db_analytics.avg_token_usage == 0:
        db_analytics.avg_token_usage = token_usage
    else:
        db_analytics.avg_token_usage = (
            (db_analytics.avg_token_usage * (db_analytics.total_executions - 1) + token_usage) / 
            db_analytics.total_executions
        )
    
    # Update daily usage
    today = datetime.utcnow().date().isoformat()
    daily_usage = db_analytics.daily_usage or []
    
    # Find today's entry or create a new one
    today_entry = None
    for entry in daily_usage:
        if entry.get("date") == today:
            today_entry = entry
            break
    
    if today_entry:
        today_entry["count"] += 1
        if success:
            today_entry["success_count"] = today_entry.get("success_count", 0) + 1
        else:
            today_entry["failure_count"] = today_entry.get("failure_count", 0) + 1
    else:
        today_entry = {
            "date": today,
            "count": 1,
            "success_count": 1 if success else 0,
            "failure_count": 1 if not success else 0
        }
        daily_usage.append(today_entry)
    
    # Keep only the last 30 days
    if len(daily_usage) > 30:
        daily_usage = sorted(daily_usage, key=lambda x: x["date"], reverse=True)[:30]
    
    db_analytics.daily_usage = daily_usage
    
    # Update user ratings if provided
    if rating is not None:
        user_ratings = db_analytics.user_ratings or []
        user_ratings.append({
            "rating": rating,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        # Keep only the last 100 ratings
        if len(user_ratings) > 100:
            user_ratings = user_ratings[-100:]
        
        db_analytics.user_ratings = user_ratings
        
        # Update average rating
        total_ratings = sum(r["rating"] for r in user_ratings)
        db_analytics.avg_rating = total_ratings / len(user_ratings) if user_ratings else 0
    
    # Calculate optimization score based on success rate, response time, and token usage
    success_rate = db_analytics.successful_executions / db_analytics.total_executions if db_analytics.total_executions > 0 else 0
    
    # Simple scoring formula (can be refined)
    response_time_score = max(0, 1 - (db_analytics.avg_response_time / 10))  # Assuming 10s is a high response time
    token_efficiency_score = max(0, 1 - (db_analytics.avg_token_usage / 1000))  # Assuming 1000 tokens is high
    
    db_analytics.optimization_score = (
        (success_rate * 0.6) + (response_time_score * 0.2) + (token_efficiency_score * 0.2)
    ) * 100  # Scale to 0-100
    
    # Generate optimization suggestions
    suggestions = []
    
    if success_rate < 0.9 and db_analytics.total_executions > 5:
        suggestions.append("Consider improving prompt clarity to increase success rate.")
    
    if db_analytics.avg_response_time > 5 and db_analytics.total_executions > 5:
        suggestions.append("Response time is high. Consider simplifying the prompt or optimizing model parameters.")
    
    if db_analytics.avg_token_usage > 500 and db_analytics.total_executions > 5:
        suggestions.append("Token usage is high. Consider making the prompt more concise.")
    
    if db_analytics.avg_rating < 3.5 and len(db_analytics.user_ratings or []) > 5:
        suggestions.append("User ratings are below average. Review user feedback to improve prompt quality.")
    
    # Limit to 5 suggestions
    db_analytics.optimization_suggestions = suggestions[:5]
    
    db.add(db_analytics)
    db.commit()
    db.refresh(db_analytics)
    return db_analytics


# Workflow Analytics functions
def get_workflow_analytics(db: Session, workflow_id: str) -> Optional[WorkflowAnalytics]:
    return db.query(WorkflowAnalytics).filter(WorkflowAnalytics.workflow_id == workflow_id).first()


def update_workflow_analytics(db: Session, workflow_id: str, analytics_in: WorkflowAnalyticsUpdate) -> Optional[WorkflowAnalytics]:
    db_analytics = get_workflow_analytics(db, workflow_id=workflow_id)
    if not db_analytics:
        return None
    
    update_data = analytics_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_analytics, field, value)
    
    db.add(db_analytics)
    db.commit()
    db.refresh(db_analytics)
    return db_analytics


# User Analytics functions
def get_user_analytics(db: Session, user_id: str) -> Optional[UserAnalytics]:
    return db.query(UserAnalytics).filter(UserAnalytics.user_id == user_id).first()


def update_user_analytics(db: Session, user_id: str, analytics_in: UserAnalyticsUpdate) -> Optional[UserAnalytics]:
    db_analytics = get_user_analytics(db, user_id=user_id)
    if not db_analytics:
        return None
    
    update_data = analytics_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_analytics, field, value)
    
    db.add(db_analytics)
    db.commit()
    db.refresh(db_analytics)
    return db_analytics


def update_user_analytics_activity(db: Session, user_id: str, activity_type: str, category: Optional[str] = None) -> Optional[UserAnalytics]:
    """Update user analytics after an activity (prompt creation, workflow execution, etc.)"""
    db_analytics = get_user_analytics(db, user_id=user_id)
    if not db_analytics:
        # Create user analytics if it doesn't exist
        db_analytics = UserAnalytics(user_id=user_id)
        db.add(db_analytics)
        db.flush()
    
    # Update counts based on activity type
    if activity_type == "prompt_create":
        db_analytics.prompt_count += 1
    elif activity_type == "workflow_create":
        db_analytics.workflow_count += 1
    elif activity_type == "prompt_execute":
        db_analytics.prompt_executions += 1
    elif activity_type == "workflow_execute":
        db_analytics.workflow_executions += 1
    
    # Update last active time
    db_analytics.last_active_at = datetime.utcnow()
    
    # Update daily activity
    today = datetime.utcnow().date().isoformat()
    activity_by_day = db_analytics.activity_by_day or []
    
    # Find today's entry or create a new one
    today_entry = None
    for entry in activity_by_day:
        if entry.get("date") == today:
            today_entry = entry
            break
    
    if today_entry:
        today_entry["count"] = today_entry.get("count", 0) + 1
        activities = today_entry.get("activities", {})
        activities[activity_type] = activities.get(activity_type, 0) + 1
        today_entry["activities"] = activities
    else:
        today_entry = {
            "date": today,
            "count": 1,
            "activities": {activity_type: 1}
        }
        activity_by_day.append(today_entry)
    
    # Keep only the last 30 days
    if len(activity_by_day) > 30:
        activity_by_day = sorted(activity_by_day, key=lambda x: x["date"], reverse=True)[:30]
    
    db_analytics.activity_by_day = activity_by_day
    
    # Update favorite categories if category is provided
    if category:
        favorite_categories = db_analytics.favorite_categories or []
        
        # Find category entry or create a new one
        category_entry = None
        for entry in favorite_categories:
            if entry.get("category") == category:
                category_entry = entry
                break
        
        if category_entry:
            category_entry["count"] = category_entry.get("count", 0) + 1
        else:
            category_entry = {
                "category": category,
                "count": 1
            }
            favorite_categories.append(category_entry)
        
        # Sort by count and keep top 10
        favorite_categories = sorted(favorite_categories, key=lambda x: x["count"], reverse=True)[:10]
        db_analytics.favorite_categories = favorite_categories
    
    # Update skill scores based on activity
    skill_scores = db_analytics.skill_scores or {}
    
    if activity_type == "prompt_create" or activity_type == "prompt_execute":
        skill_scores["prompt_engineering"] = min(100, (skill_scores.get("prompt_engineering", 0) + 1))
    
    if activity_type == "workflow_create" or activity_type == "workflow_execute":
        skill_scores["workflow_design"] = min(100, (skill_scores.get("workflow_design", 0) + 1))
    
    # Decay other skills slightly to encourage continued usage
    for skill in skill_scores:
        if skill != "prompt_engineering" and skill != "workflow_design":
            skill_scores[skill] = max(0, skill_scores[skill] - 0.1)
    
    db_analytics.skill_scores = skill_scores
    
    db.add(db_analytics)
    db.commit()
    db.refresh(db_analytics)
    return db_analytics


# Dashboard functions
def get_analytics_dashboard(db: Session, user_id: Optional[str] = None, team_id: Optional[str] = None) -> AnalyticsDashboardResponse:
    """Get analytics dashboard data"""
    # Initialize response
    response = AnalyticsDashboardResponse()
    
    # Time range for data (last 30 days)
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=30)
    
    # Get prompt usage over time
    prompt_query = db.query(
        func.date(PromptAnalytics.last_execution_at).label("date"),
        func.sum(PromptAnalytics.total_executions).label("count")
    )
    
    if user_id:
        prompt_query = prompt_query.join(Prompt).filter(Prompt.owner_id == user_id)
    elif team_id:
        prompt_query = prompt_query.join(Prompt).filter(Prompt.team_id == team_id)
    
    prompt_usage = prompt_query.filter(
        PromptAnalytics.last_execution_at >= start_date
    ).group_by(
        func.date(PromptAnalytics.last_execution_at)
    ).all()
    
    response.prompt_usage_over_time = [
        {"date": str(row.date), "count": row.count}
        for row in prompt_usage
    ]
    
    # Get workflow runs over time
    workflow_query = db.query(
        func.date(WorkflowAnalytics.last_execution_at).label("date"),
        func.sum(WorkflowAnalytics.total_executions).label("count")
    )
    
    if user_id:
        workflow_query = workflow_query.join(Workflow).filter(Workflow.owner_id == user_id)
    elif team_id:
        workflow_query = workflow_query.join(Workflow).filter(Workflow.team_id == team_id)
    
    workflow_runs = workflow_query.filter(
        WorkflowAnalytics.last_execution_at >= start_date
    ).group_by(
        func.date(WorkflowAnalytics.last_execution_at)
    ).all()
    
    response.workflow_runs_over_time = [
        {"date": str(row.date), "count": row.count}
        for row in workflow_runs
    ]
    
    # Get top prompts
    top_prompts_query = db.query(
        Prompt.id,
        Prompt.name,
        PromptAnalytics.total_executions,
        PromptAnalytics.successful_executions,
        PromptAnalytics.avg_response_time,
        PromptAnalytics.optimization_score
    ).join(PromptAnalytics)
    
    if user_id:
        top_prompts_query = top_prompts_query.filter(Prompt.owner_id == user_id)
    elif team_id:
        top_prompts_query = top_prompts_query.filter(Prompt.team_id == team_id)
    
    top_prompts = top_prompts_query.order_by(
        desc(PromptAnalytics.total_executions)
    ).limit(5).all()
    
    response.top_prompts = [
        {
            "id": row.id,
            "name": row.name,
            "total_executions": row.total_executions,
            "success_rate": (row.successful_executions / row.total_executions * 100) if row.total_executions > 0 else 0,
            "avg_response_time": row.avg_response_time,
            "optimization_score": row.optimization_score
        }
        for row in top_prompts
    ]
    
    # Get top workflows
    top_workflows_query = db.query(
        Workflow.id,
        Workflow.name,
        WorkflowAnalytics.total_executions,
        WorkflowAnalytics.successful_executions,
        WorkflowAnalytics.avg_execution_time,
        WorkflowAnalytics.optimization_score
    ).join(WorkflowAnalytics)
    
    if user_id:
        top_workflows_query = top_workflows_query.filter(Workflow.owner_id == user_id)
    elif team_id:
        top_workflows_query = top_workflows_query.filter(Workflow.team_id == team_id)
    
    top_workflows = top_workflows_query.order_by(
        desc(WorkflowAnalytics.total_executions)
    ).limit(5).all()
    
    response.top_workflows = [
        {
            "id": row.id,
            "name": row.name,
            "total_executions": row.total_executions,
            "success_rate": (row.successful_executions / row.total_executions * 100) if row.total_executions > 0 else 0,
            "avg_execution_time": row.avg_execution_time,
            "optimization_score": row.optimization_score
        }
        for row in top_workflows
    ]
    
    # Get optimization suggestions
    suggestions = []
    
    # Add prompt optimization suggestions
    prompt_suggestions_query = db.query(
        Prompt.id,
        Prompt.name,
        PromptAnalytics.optimization_suggestions
    ).join(PromptAnalytics)
    
    if user_id:
        prompt_suggestions_query = prompt_suggestions_query.filter(Prompt.owner_id == user_id)
    elif team_id:
        prompt_suggestions_query = prompt_suggestions_query.filter(Prompt.team_id == team_id)
    
    prompt_suggestions = prompt_suggestions_query.filter(
        PromptAnalytics.optimization_score < 70,  # Only include prompts that need optimization
        PromptAnalytics.total_executions > 5  # Only include prompts with enough data
    ).order_by(
        PromptAnalytics.optimization_score
    ).limit(3).all()
    
    for row in prompt_suggestions:
        if row.optimization_suggestions:
            for suggestion in row.optimization_suggestions[:2]:  # Limit to 2 suggestions per prompt
                suggestions.append({
                    "type": "prompt",
                    "id": row.id,
                    "name": row.name,
                    "suggestion": suggestion
                })
    
    # Add workflow optimization suggestions
    workflow_suggestions_query = db.query(
        Workflow.id,
        Workflow.name,
        WorkflowAnalytics.optimization_suggestions
    ).join(WorkflowAnalytics)
    
    if user_id:
        workflow_suggestions_query = workflow_suggestions_query.filter(Workflow.owner_id == user_id)
    elif team_id:
        workflow_suggestions_query = workflow_suggestions_query.filter(Workflow.team_id == team_id)
    
    workflow_suggestions = workflow_suggestions_query.filter(
        WorkflowAnalytics.optimization_score < 70,  # Only include workflows that need optimization
        WorkflowAnalytics.total_executions > 5  # Only include workflows with enough data
    ).order_by(
        WorkflowAnalytics.optimization_score
    ).limit(3).all()
    
    for row in workflow_suggestions:
        if row.optimization_suggestions:
            for suggestion in row.optimization_suggestions[:2]:  # Limit to 2 suggestions per workflow
                suggestions.append({
                    "type": "workflow",
                    "id": row.id,
                    "name": row.name,
                    "suggestion": suggestion
                })
    
    # Add general suggestions if needed
    if len(suggestions) < 5:
        general_suggestions = [
            "Consider using more specific instructions in your prompts for better results.",
            "Try breaking complex workflows into smaller, more manageable steps.",
            "Experiment with different temperature settings to find the optimal balance between creativity and precision.",
            "Use variables in your prompts to make them more reusable and flexible.",
            "Regularly review and update your most-used prompts to incorporate learnings and improvements."
        ]
        
        for suggestion in general_suggestions:
            if len(suggestions) < 5:
                suggestions.append({
                    "type": "general",
                    "suggestion": suggestion
                })
    
    response.optimization_suggestions = suggestions
    
    # Get user activity if user_id is provided
    if user_id:
        user_analytics = get_user_analytics(db, user_id)
        if user_analytics:
            response.user_activity = {
                "prompt_count": user_analytics.prompt_count,
                "workflow_count": user_analytics.workflow_count,
                "prompt_executions": user_analytics.prompt_executions,
                "workflow_executions": user_analytics.workflow_executions,
                "last_active_at": user_analytics.last_active_at,
                "activity_by_day": user_analytics.activity_by_day,
                "favorite_categories": user_analytics.favorite_categories,
                "skill_scores": user_analytics.skill_scores
            }
    
    return response