"""Role models for RBAC."""

from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.db.base import BaseModel


class Role(BaseModel):
    """Role model for RBAC."""

    __tablename__ = "roles"

    code = Column(String(50), unique=True, nullable=False, index=True)  # REG, DREG, SEC, etc.
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)

    # Relationships
    user_roles = relationship("UserRole", back_populates="role", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Role {self.code}>"


class UserRole(BaseModel):
    """Junction table for user-role many-to-many relationship."""

    __tablename__ = "user_roles"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    role_id = Column(UUID(as_uuid=True), ForeignKey("roles.id"), nullable=False)

    # Relationships
    user = relationship("User", back_populates="user_roles", foreign_keys=[user_id])
    role = relationship("Role", back_populates="user_roles", foreign_keys=[role_id])

    def __repr__(self) -> str:
        return f"<UserRole user_id={self.user_id} role_id={self.role_id}>"

