"""Staff model."""

from datetime import date
from sqlalchemy import Column, String, Date, Integer, Text
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from src.db.base import BaseModel


class Staff(BaseModel):
    """Staff record model."""

    __tablename__ = "staff"

    staff_no = Column(String(50), unique=True, nullable=False, index=True)
    
    surname = Column(String(100), nullable=False)
    firstname = Column(String(100), nullable=False)
    othernames = Column(String(200), nullable=True)
    
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    role_title = Column(String(200), nullable=False)  # e.g., "Professor", "Librarian"
    department = Column(String(200), nullable=False)
    
    appointment_date = Column(Date, nullable=True)
    leave_balance = Column(Integer, default=0, nullable=False)
    disciplinary_notes = Column(Text, nullable=True)
    
    # Status can be: active, retired, suspended
    status = Column(String(50), default="active", nullable=False, index=True)

    # Relationships
    # TODO: Add proper foreign key relationships if staff table needs them
    # documents = relationship("Document", back_populates="owner", foreign_keys="Document.owner_id")
    # meetings_convener = relationship("Meeting", back_populates="convener", foreign_keys="Meeting.convener_id")
    # meeting_minutes_recorder = relationship("MeetingMinutes", back_populates="recorder", foreign_keys="MeetingMinutes.recorder_id")
    # meeting_minutes_approver = relationship("MeetingMinutes", back_populates="approver", foreign_keys="MeetingMinutes.approved_by_id")

    def __repr__(self) -> str:
        return f"<Staff {self.staff_no} - {self.surname}>"

    @property
    def full_name(self) -> str:
        """Get staff's full name."""
        parts = [self.surname, self.firstname, self.othernames] if self.othernames else [self.surname, self.firstname]
        return " ".join(filter(None, parts))

