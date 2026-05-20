"""Meeting and minutes models."""

from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from enum import Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.db.base import BaseModel


class MeetingStatus(str, Enum):
    """Meeting status enum."""

    SCHEDULED = "scheduled"
    ONGOING = "ongoing"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class AttendanceStatus(str, Enum):
    """Meeting attendance status enum."""

    PENDING = "pending"
    PRESENT = "present"
    ABSENT = "absent"
    EXCUSED = "excused"


class Meeting(BaseModel):
    """Meeting model."""

    __tablename__ = "meetings"

    title = Column(String(500), nullable=False, index=True)
    date_time = Column(DateTime(timezone=True), nullable=False, index=True)
    venue = Column(String(200), nullable=True)
    
    convener_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    status = Column(String(20), default=MeetingStatus.SCHEDULED, nullable=False, index=True)
    
    agenda_html = Column(Text, nullable=True)

    # Relationships
    convener = relationship("User", foreign_keys=[convener_id], backref="convened_meetings")
    attendees = relationship("MeetingAttendee", back_populates="meeting", cascade="all, delete-orphan")
    minutes = relationship("MeetingMinutes", back_populates="meeting", cascade="all, delete-orphan", uselist=False)

    def __repr__(self) -> str:
        return f"<Meeting {self.title}>"


class MeetingAttendee(BaseModel):
    """Meeting attendee model."""

    __tablename__ = "meeting_attendees"

    meeting_id = Column(UUID(as_uuid=True), ForeignKey("meetings.id"), nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    role = Column(String(50), nullable=True)  # e.g., "Chairman", "Member", "Invitee"
    attendance_status = Column(String(20), default=AttendanceStatus.PENDING, nullable=False)

    # Relationships
    meeting = relationship("Meeting", back_populates="attendees", foreign_keys=[meeting_id])
    user = relationship("User", foreign_keys=[user_id])

    def __repr__(self) -> str:
        return f"<MeetingAttendee meeting_id={self.meeting_id} user_id={self.user_id}>"


class MeetingMinutes(BaseModel):
    """Meeting minutes model."""

    __tablename__ = "meeting_minutes"

    meeting_id = Column(UUID(as_uuid=True), ForeignKey("meetings.id"), nullable=False, unique=True)
    recorder_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    minutes_html = Column(Text, nullable=False)
    
    approved_by_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    approved_at = Column(DateTime(timezone=True), nullable=True)
    
    file_url = Column(String(500), nullable=True)
    qr_code_url = Column(String(500), nullable=True)

    # Relationships
    meeting = relationship("Meeting", back_populates="minutes", foreign_keys=[meeting_id])
    recorder = relationship("User", foreign_keys=[recorder_id], backref="recorded_minutes")
    approver = relationship("User", foreign_keys=[approved_by_id])

    def __repr__(self) -> str:
        return f"<MeetingMinutes meeting_id={self.meeting_id}>"

