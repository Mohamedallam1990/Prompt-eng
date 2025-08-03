from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Path, Body
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user, get_current_active_superuser
from app.models.user import User
from app.services import user as user_service
from app.schemas.user import (
    UserResponse, UserCreate, UserUpdate,
    TeamResponse, TeamWithMembers, TeamCreate, TeamUpdate
)

router = APIRouter()


# User endpoints
@router.get("/", response_model=List[UserResponse])
async def get_users(
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser)
):
    """Get all users (admin only)"""
    return user_service.get_users(db=db, skip=skip, limit=limit)


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(
    user_in: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser)
):
    """Create a new user (admin only)"""
    # Check if user with this email already exists
    user = user_service.get_user_by_email(db=db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="A user with this email already exists"
        )
    
    return user_service.create_user(db=db, user_in=user_in)


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get current user information"""
    return current_user


@router.put("/me", response_model=UserResponse)
async def update_current_user(
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update current user information"""
    # If email is being updated, check if it's already in use
    if user_in.email and user_in.email != current_user.email:
        user = user_service.get_user_by_email(db=db, email=user_in.email)
        if user:
            raise HTTPException(
                status_code=400,
                detail="A user with this email already exists"
            )
    
    return user_service.update_user(db=db, user_id=current_user.id, user_in=user_in)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str = Path(..., description="The ID of the user"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser)
):
    """Get a specific user (admin only)"""
    user = user_service.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str = Path(..., description="The ID of the user"),
    user_in: UserUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser)
):
    """Update a specific user (admin only)"""
    user = user_service.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # If email is being updated, check if it's already in use
    if user_in.email and user_in.email != user.email:
        existing_user = user_service.get_user_by_email(db=db, email=user_in.email)
        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="A user with this email already exists"
            )
    
    return user_service.update_user(db=db, user_id=user_id, user_in=user_in)


@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: str = Path(..., description="The ID of the user"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser)
):
    """Delete a specific user (admin only)"""
    user = user_service.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Prevent deleting the current user
    if user.id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot delete your own user account")
    
    user_service.delete_user(db=db, user_id=user_id)
    
    return None


# Team endpoints
@router.get("/me/teams", response_model=List[TeamResponse])
async def get_my_teams(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get teams for the current user"""
    return user_service.get_user_teams(db=db, user_id=current_user.id)


@router.get("/teams", response_model=List[TeamResponse])
async def get_teams(
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_superuser)
):
    """Get all teams (admin only)"""
    return user_service.get_teams(db=db, skip=skip, limit=limit)


@router.post("/teams", response_model=TeamResponse, status_code=201)
async def create_team(
    team_in: TeamCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new team"""
    # Create the team with the current user as owner
    team = user_service.create_team(
        db=db,
        team_in=team_in,
        owner_id=current_user.id
    )
    
    # Add the current user to the team
    user_service.add_user_to_team(db=db, team_id=team.id, user_id=current_user.id)
    
    return team


@router.get("/teams/{team_id}", response_model=TeamWithMembers)
async def get_team(
    team_id: str = Path(..., description="The ID of the team"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific team with its members"""
    team = user_service.get_team_with_members(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify user is a member of the team or an admin
    if not current_user.is_superuser:
        is_member = False
        for member in team.members:
            if member.id == current_user.id:
                is_member = True
                break
        
        if not is_member:
            raise HTTPException(status_code=403, detail="Not authorized to access this team")
    
    return team


@router.put("/teams/{team_id}", response_model=TeamResponse)
async def update_team(
    team_id: str = Path(..., description="The ID of the team"),
    team_in: TeamUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a specific team"""
    team = user_service.get_team(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify user is the team owner or an admin
    if not current_user.is_superuser and team.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this team")
    
    return user_service.update_team(db=db, team_id=team_id, team_in=team_in)


@router.delete("/teams/{team_id}", status_code=204)
async def delete_team(
    team_id: str = Path(..., description="The ID of the team"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a specific team"""
    team = user_service.get_team(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify user is the team owner or an admin
    if not current_user.is_superuser and team.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this team")
    
    user_service.delete_team(db=db, team_id=team_id)
    
    return None


@router.post("/teams/{team_id}/members/{user_id}", response_model=TeamWithMembers)
async def add_team_member(
    team_id: str = Path(..., description="The ID of the team"),
    user_id: str = Path(..., description="The ID of the user to add"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Add a user to a team"""
    team = user_service.get_team(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify user is the team owner or an admin
    if not current_user.is_superuser and team.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this team")
    
    # Verify user exists
    user = user_service.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Add user to team
    user_service.add_user_to_team(db=db, team_id=team_id, user_id=user_id)
    
    return user_service.get_team_with_members(db=db, team_id=team_id)


@router.delete("/teams/{team_id}/members/{user_id}", response_model=TeamWithMembers)
async def remove_team_member(
    team_id: str = Path(..., description="The ID of the team"),
    user_id: str = Path(..., description="The ID of the user to remove"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Remove a user from a team"""
    team = user_service.get_team(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify user is the team owner or an admin, or the user is removing themselves
    if not current_user.is_superuser and team.owner_id != current_user.id and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this team")
    
    # Prevent removing the team owner
    if team.owner_id == user_id:
        raise HTTPException(
            status_code=400, 
            detail="Cannot remove the team owner. Transfer ownership first or delete the team."
        )
    
    # Remove user from team
    user_service.remove_user_from_team(db=db, team_id=team_id, user_id=user_id)
    
    return user_service.get_team_with_members(db=db, team_id=team_id)


@router.put("/teams/{team_id}/owner/{user_id}", response_model=TeamResponse)
async def transfer_team_ownership(
    team_id: str = Path(..., description="The ID of the team"),
    user_id: str = Path(..., description="The ID of the new owner"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Transfer team ownership to another user"""
    team = user_service.get_team(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify user is the team owner or an admin
    if not current_user.is_superuser and team.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to transfer ownership of this team")
    
    # Verify new owner exists and is a member of the team
    user = user_service.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if user is a member of the team
    team_with_members = user_service.get_team_with_members(db=db, team_id=team_id)
    is_member = False
    for member in team_with_members.members:
        if member.id == user_id:
            is_member = True
            break
    
    if not is_member:
        raise HTTPException(
            status_code=400, 
            detail="New owner must be a member of the team. Add them to the team first."
        )
    
    # Transfer ownership
    team_update = TeamUpdate(owner_id=user_id)
    return user_service.update_team(db=db, team_id=team_id, team_in=team_update)