"""Transcript and certificate request models."""

from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, Numeric, ForeignKey, Enum as SQLEnum
from enum import Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy import Integer

from src.db.base import BaseModel


class DestinationType(str, Enum):
    """Transcript destination type enum."""

    SCHOOL = "school"
    EMPLOYER = "employer"
    PERSONAL = "personal"


class RequestStatus(str, Enum):
    """Transcript request status enum."""

    SUBMITTED = "submitted"
    IN_REVIEW = "in_review"
    APPROVED = "approved"
    ISSUED = "issued"
    DISPATCHED = "dispatched"


class TranscriptRequest(BaseModel):
    """Transcript request model."""

    __tablename__ = "transcript_requests"

    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id"), nullable=False, index=True)
    
    destination_type = Column(SQLEnum(DestinationType), nullable=False)
    destination_address = Column(Text, nullable=False)
    
    status = Column(SQLEnum(RequestStatus), default=RequestStatus.SUBMITTED, nullable=False, index=True)
    
    fee_amount = Column(Numeric(10, 2), nullable=False, default=0)
    paid_at = Column(DateTime(timezone=True), nullable=True)
    
    issued_at = Column(DateTime(timezone=True), nullable=True)
    tracking_no = Column(String(100), unique=True, nullable=True, index=True)
    
    file_url = Column(String(500), nullable=True)
    qr_code_url = Column(String(500), nullable=True)

    # Relationships
    student = relationship("Student", back_populates="transcript_requests", foreign_keys=[student_id])

    def __repr__(self) -> str:
        return f"<TranscriptRequest {self.tracking_no if self.tracking_no else 'pending'}>"


class Certificate(BaseModel):
    """Certificate model."""

    __tablename__ = "certificates"

    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id"), nullable=False, index=True)
    certificate_type = Column(String(100), nullable=False)  # e.g., "Degree", "Diploma"
    
    issued_at = Column(DateTime(timezone=True), nullable=False)
    file_url = Column(String(500), nullable=True)
    qr_code_url = Column(String(500), nullable=True)

    # Relationships
    student = relationship("Student", back_populates="certificates", foreign_keys=[student_id])

    def __repr__(self) -> str:
        return f"<Certificate student_id={self.student_id} type={self.certificate_type}>"

