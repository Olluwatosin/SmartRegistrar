"""Audit log and notification models."""

from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from enum import Enum

from src.db.base import BaseModel


class AuditLog(BaseModel):
    """Audit log model for tracking all system actions."""

    __tablename__ = "audit_logs"

    actor_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True, index=True)
    action = Column(String(100), nullable=False, index=True)  # e.g., "created_document", "approved_transcript"
    entity = Column(String(100), nullable=False, index=True)  # e.g., "Document", "Student"
    entity_id = Column(UUID(as_uuid=True), nullable=True, index=True)
    
    meta_json = Column(JSON, nullable=True)  # Additional context
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(500), nullable=True)

    # Relationships
    actor = relationship("User", foreign_keys=[actor_id], backref="actions")

    def __repr__(self) -> str:
        return f"<AuditLog actor={self.actor_id} action={self.action}>"


class NotificationStatus(str, Enum):
    """Notification status enum."""

    NEW = "new"
    READ = "read"


class Notification(BaseModel):
    """Notification model."""

    __tablename__ = "notifications"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    
    type = Column(String(50), nullable=False, index=True)  # e.g., "approval_request", "meeting_reminder"
    title = Column(String(200), nullable=False)
    body = Column(Text, nullable=False)
    
    status = Column(String(20), default=NotificationStatus.NEW, nullable=False, index=True)
    
    related_entity = Column(String(100), nullable=True)
    related_id = Column(UUID(as_uuid=True), nullable=True)

    # Relationships
    user = relationship("User", back_populates="notifications", foreign_keys=[user_id])

    def __repr__(self) -> str:
        return f"<Notification user={self.user_id} type={self.type}>"

