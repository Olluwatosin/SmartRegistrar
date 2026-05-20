"""Student model."""

from datetime import date
from sqlalchemy import Column, String, Date, Enum as SQLEnum
from enum import Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey

from src.db.base import BaseModel


class StudentStatus(str, Enum):
    """Student status enum."""

    ACTIVE = "active"
    GRADUATED = "graduated"
    DROPPED = "dropped"
    SUSPENDED = "suspended"


class Gender(str, Enum):
    """Gender enum."""

    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class Student(BaseModel):
    """Student record model."""

    __tablename__ = "students"

    dli = Column(String(50), unique=True, nullable=False, index=True)  # Designated Learning Institution number
    jamb_reg = Column(String(20), nullable=True, index=True)  # JAMB registration number
    
    surname = Column(String(100), nullable=False)
    firstname = Column(String(100), nullable=False)
    othernames = Column(String(200), nullable=True)
    
    faculty = Column(String(200), nullable=False)
    department = Column(String(200), nullable=False)
    programme = Column(String(200), nullable=False)
    level = Column(String(20), nullable=False)  # e.g., "100", "200", "400"
    
    status = Column(SQLEnum(StudentStatus), default=StudentStatus.ACTIVE, nullable=False, index=True)
    
    dob = Column(Date, nullable=True)
    gender = Column(SQLEnum(Gender), nullable=True)
    
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    
    admission_date = Column(Date, nullable=True)
    graduation_date = Column(Date, nullable=True)
    address = Column(String(500), nullable=True)

    # Relationships
    transcript_requests = relationship("TranscriptRequest", back_populates="student")
    certificates = relationship("Certificate", back_populates="student")

    def __repr__(self) -> str:
        return f"<Student {self.dli} - {self.surname}>"

    @property
    def full_name(self) -> str:
        """Get student's full name."""
        parts = [self.surname, self.firstname, self.othernames] if self.othernames else [self.surname, self.firstname]
        return " ".join(filter(None, parts))

