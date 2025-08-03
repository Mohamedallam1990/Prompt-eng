from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.user import User, Team
from app.schemas.user import UserCreate, UserUpdate, TeamCreate, TeamUpdate
from app.core.security import get_password_hash, verify_password


def get_user(db: Session, user_id: str) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, user_in: UserCreate) -> User:
    hashed_password = get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        hashed_password=hashed_password,
        full_name=user_in.full_name,
        is_active=True,
        role=user_in.role,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: str, user_in: UserUpdate) -> Optional[User]:
    db_user = get_user(db, user_id=user_id)
    if not db_user:
        return None
    
    update_data = user_in.dict(exclude_unset=True)
    if "password" in update_data and update_data["password"]:
        update_data["hashed_password"] = get_password_hash(update_data["password"])
        del update_data["password"]
    
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: str) -> Optional[User]:
    db_user = get_user(db, user_id=user_id)
    if not db_user:
        return None
    db.delete(db_user)
    db.commit()
    return db_user


def get_team(db: Session, team_id: str) -> Optional[Team]:
    return db.query(Team).filter(Team.id == team_id).first()


def get_teams(db: Session, skip: int = 0, limit: int = 100) -> List[Team]:
    return db.query(Team).offset(skip).limit(limit).all()


def get_user_teams(db: Session, user_id: str) -> List[Team]:
    user = get_user(db, user_id=user_id)
    if not user:
        return []
    return user.teams


def create_team(db: Session, team_in: TeamCreate, owner_id: str) -> Team:
    db_team = Team(
        name=team_in.name,
        description=team_in.description,
        owner_id=owner_id,
    )
    db.add(db_team)
    db.commit()
    db.refresh(db_team)
    
    # Add owner as a member
    owner = get_user(db, user_id=owner_id)
    if owner:
        db_team.members.append(owner)
        db.commit()
        db.refresh(db_team)
    
    return db_team


def update_team(db: Session, team_id: str, team_in: TeamUpdate) -> Optional[Team]:
    db_team = get_team(db, team_id=team_id)
    if not db_team:
        return None
    
    update_data = team_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_team, field, value)
    
    db.add(db_team)
    db.commit()
    db.refresh(db_team)
    return db_team


def delete_team(db: Session, team_id: str) -> Optional[Team]:
    db_team = get_team(db, team_id=team_id)
    if not db_team:
        return None
    db.delete(db_team)
    db.commit()
    return db_team


def add_user_to_team(db: Session, team_id: str, user_id: str) -> Optional[Team]:
    db_team = get_team(db, team_id=team_id)
    db_user = get_user(db, user_id=user_id)
    
    if not db_team or not db_user:
        return None
    
    db_team.members.append(db_user)
    db.commit()
    db.refresh(db_team)
    return db_team


def remove_user_from_team(db: Session, team_id: str, user_id: str) -> Optional[Team]:
    db_team = get_team(db, team_id=team_id)
    db_user = get_user(db, user_id=user_id)
    
    if not db_team or not db_user:
        return None
    
    db_team.members.remove(db_user)
    db.commit()
    db.refresh(db_team)
    return db_team