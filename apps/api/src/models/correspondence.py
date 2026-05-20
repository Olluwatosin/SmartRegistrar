"""Correspondence tracking model."""

from datetime import date
from sqlalchemy import Column, String, Text, Date, Enum as SQLEnum
from enum import Enum

from src.db.base import BaseModel


class CorrespondenceChannel(str, Enum):
    """Correspondence channel enum."""

    EMAIL = "email"
    LETTER = "letter"
    INTERNAL = "internal"


class CorrespondenceStatus(str, Enum):
    """Correspondence status enum."""

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Correspondence(BaseModel):
    """Correspondence model for tracking inward/outward mails."""

    __tablename__ = "correspondences"

    ref_no = Column(String(100), unique=True, nullable=False, index=True)
    
    sender = Column(String(200), nullable=False)
    recipient = Column(String(200), nullable=False)
    
    subject = Column(String(500), nullable=False, index=True)
    body = Column(Text, nullable=False)
    
    channel = Column(SQLEnum(CorrespondenceChannel), default=CorrespondenceChannel.INTERNAL, nullable=False)
    status = Column(SQLEnum(CorrespondenceStatus), default=CorrespondenceStatus.PENDING, nullable=False, index=True)
    
    due_date = Column(Date, nullable=True)
    file_url = Column(String(500), nullable=True)

    def __repr__(self) -> str:
        return f"<Correspondence {self.ref_no} - {self.subject}>"

