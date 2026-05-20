"""Users router."""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr

from src.db import get_db
from src.core.security import get_current_user_id, hash_password
from src.models import User, UserRole, Role

router = APIRouter()


class UserResponse(BaseModel):
    """User response model."""
    id: str
    name: str
    email: str
    is_active: bool
    roles: list[str]
    
    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    """User creation model."""
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None
    role_codes: list[str]


@router.get("/", response_model=list[UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
):
    """List users."""
    users = db.query(User).filter(User.is_deleted == False).offset(skip).limit(limit).all()
    
    result = []
    for user in users:
        user_roles = db.query(Role.code).join(UserRole).filter(UserRole.user_id == user.id).all()
        role_codes = [role[0] for role in user_roles]
        result.append({
            "id": str(user.id),
            "name": user.name,
            "email": user.email,
            "is_active": user.is_active,
            "roles": role_codes,
        })
    
    return result


@router.post("/", response_model=UserResponse)
async def create_user(
    data: UserCreate,
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
):
    """Create a new user."""
    # TODO: Check if current user has permission (ICT admin)
    
    # Check if email exists
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    # Create user
    user = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password),
        phone=data.phone,
        is_active=True,
    )
    
    db.add(user)
    db.flush()
    
    # Assign roles
    for role_code in data.role_codes:
        role = db.query(Role).filter(Role.code == role_code).first()
        if role:
            user_role = UserRole(user_id=user.id, role_id=role.id)
            db.add(user_role)
    
    db.commit()
    db.refresh(user)
    
    # Get roles for response
    user_roles = db.query(Role.code).join(UserRole).filter(UserRole.user_id == user.id).all()
    role_codes = [role[0] for role in user_roles]
    
    return {
        "id": str(user.id),
        "name": user.name,
        "email": user.email,
        "is_active": user.is_active,
        "roles": role_codes,
    }


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str,
    db: Session = Depends(get_db),
):
    """Get a specific user."""
    user = db.query(User).filter(
        User.id == user_id,
        User.is_deleted == False
    ).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user_roles = db.query(Role.code).join(UserRole).filter(UserRole.user_id == user.id).all()
    role_codes = [role[0] for role in user_roles]
    
    return {
        "id": str(user.id),
        "name": user.name,
        "email": user.email,
        "is_active": user.is_active,
        "roles": role_codes,
    }

