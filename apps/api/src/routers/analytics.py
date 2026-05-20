"""Analytics router."""

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from src.db import get_db
from src.models import Student, Staff, Document, Meeting

router = APIRouter()


@router.get("/summary")
async def get_analytics_summary(db: Session = Depends(get_db)):
    """Get analytics summary for dashboard."""
    # Total students
    total_students = db.query(func.count(Student.id)).filter(Student.is_deleted == False).scalar()
    
    # Total staff  
    total_staff = db.query(func.count(Staff.id)).filter(Staff.is_deleted == False).scalar()
    
    # Pending documents (in review)
    pending_documents = db.query(func.count(Document.id)).filter(
        Document.status.in_(["draft", "review"]),
        Document.is_deleted == False
    ).scalar()
    
    # Upcoming meetings (next 7 days)
    from datetime import datetime, timedelta
    from sqlalchemy import and_
    next_week = datetime.utcnow() + timedelta(days=7)
    upcoming_meetings = db.query(func.count(Meeting.id)).filter(
        and_(
            Meeting.date_time >= datetime.utcnow(),
            Meeting.date_time <= next_week,
            Meeting.is_deleted == False
        )
    ).scalar()
    
    return {
        "total_students": total_students or 0,
        "total_staff": total_staff or 0,
        "pending_documents": pending_documents or 0,
        "upcoming_meetings": upcoming_meetings or 0,
    }


