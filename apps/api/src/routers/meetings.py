"""Meetings router."""

from datetime import datetime
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, field_serializer

from src.db import get_db
from src.core.security import get_current_user_id
from src.models import Meeting, MeetingAttendee, MeetingMinutes, MeetingStatus, AttendanceStatus

router = APIRouter()


class MeetingCreate(BaseModel):
    """Meeting creation model."""
    title: str
    date_time: datetime
    venue: Optional[str] = None
    agenda_html: Optional[str] = None


class AttendeeAdd(BaseModel):
    """Add attendee model."""
    user_id: str
    role: Optional[str] = None


class MeetingResponse(BaseModel):
    """Meeting response model."""
    id: UUID
    title: str
    date_time: datetime
    venue: Optional[str]
    status: str
    
    @field_serializer('id')
    def serialize_id(self, value: UUID) -> str:
        return str(value)
    
    class Config:
        from_attributes = True


@router.get("/", response_model=list[MeetingResponse])
async def list_meetings(
    status: Optional[str] = None,
    upcoming: bool = False,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List meetings with optional filters."""
    query = db.query(Meeting).filter(Meeting.is_deleted == False)
    
    if status:
        query = query.filter(Meeting.status == status)
    
    if upcoming:
        query = query.filter(Meeting.date_time >= datetime.utcnow())
    
    meetings = query.order_by(Meeting.date_time).offset(skip).limit(limit).all()
    return meetings


@router.post("/", response_model=MeetingResponse)
async def create_meeting(
    data: MeetingCreate,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Create a new meeting."""
    meeting = Meeting(
        title=data.title,
        date_time=data.date_time,
        venue=data.venue,
        agenda_html=data.agenda_html,
        convener_id=user_id,
        status=MeetingStatus.SCHEDULED,
    )
    
    db.add(meeting)
    db.commit()
    db.refresh(meeting)
    
    return meeting


@router.get("/{meeting_id}", response_model=MeetingResponse)
async def get_meeting(
    meeting_id: str,
    db: Session = Depends(get_db),
):
    """Get a specific meeting."""
    meeting = db.query(Meeting).filter(
        Meeting.id == meeting_id,
        Meeting.is_deleted == False
    ).first()
    
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    
    return meeting


@router.post("/{meeting_id}/attendees")
async def add_attendee(
    meeting_id: str,
    data: AttendeeAdd,
    db: Session = Depends(get_db),
):
    """Add an attendee to a meeting."""
    meeting = db.query(Meeting).filter(
        Meeting.id == meeting_id,
        Meeting.is_deleted == False
    ).first()
    
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    
    # Check if already an attendee
    existing = db.query(MeetingAttendee).filter(
        MeetingAttendee.meeting_id == meeting_id,
        MeetingAttendee.user_id == data.user_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="User already an attendee")
    
    attendee = MeetingAttendee(
        meeting_id=meeting_id,
        user_id=data.user_id,
        role=data.role,
        attendance_status=AttendanceStatus.PENDING,
    )
    
    db.add(attendee)
    db.commit()
    
    return {"message": "Attendee added"}


@router.post("/{meeting_id}/attendance")
async def mark_attendance(
    meeting_id: str,
    user_id: str,
    status: str,
    db: Session = Depends(get_db),
):
    """Mark attendance for a meeting."""
    attendee = db.query(MeetingAttendee).filter(
        MeetingAttendee.meeting_id == meeting_id,
        MeetingAttendee.user_id == user_id
    ).first()
    
    if not attendee:
        raise HTTPException(status_code=404, detail="Attendee not found")
    
    attendee.attendance_status = status
    db.commit()
    
    return {"message": "Attendance marked"}


@router.post("/{meeting_id}/minutes")
async def create_minutes(
    meeting_id: str,
    minutes_html: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Create minutes for a meeting."""
    meeting = db.query(Meeting).filter(
        Meeting.id == meeting_id,
        Meeting.is_deleted == False
    ).first()
    
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    
    # Create minutes
    minutes = MeetingMinutes(
        meeting_id=meeting_id,
        recorder_id=user_id,
        minutes_html=minutes_html,
    )
    
    db.add(minutes)
    db.commit()
    
    return {"message": "Minutes created"}


@router.post("/{meeting_id}/approve-minutes")
async def approve_minutes(
    meeting_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Approve meeting minutes."""
    minutes = db.query(MeetingMinutes).filter(
        MeetingMinutes.meeting_id == meeting_id
    ).first()
    
    if not minutes:
        raise HTTPException(status_code=404, detail="Minutes not found")
    
    minutes.approved_by_id = user_id
    minutes.approved_at = datetime.utcnow()
    
    # TODO: Generate PDF with QR code
    
    db.commit()
    
    return {"message": "Minutes approved"}

