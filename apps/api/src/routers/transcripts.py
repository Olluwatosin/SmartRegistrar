"""Transcripts router."""

from typing import Optional
from datetime import datetime
from decimal import Decimal
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, field_serializer

from src.db import get_db
from src.core.security import get_current_user_id
from src.models import TranscriptRequest, RequestStatus, DestinationType, Student
from src.utils.idgen import generate_tracking_no
from src.utils.pdf import generate_transcript_pdf

router = APIRouter()


class TranscriptRequestCreate(BaseModel):
    """Transcript request creation model."""
    student_id: str
    destination_type: str
    destination_address: str
    fee_amount: Decimal


class TranscriptRequestResponse(BaseModel):
    """Transcript request response model."""
    id: UUID
    student_id: UUID
    destination_type: str
    destination_address: str
    status: str
    tracking_no: Optional[str]
    
    @field_serializer('id', 'student_id')
    def serialize_uuid(self, value: UUID) -> str:
        return str(value)
    
    class Config:
        from_attributes = True


@router.get("/requests", response_model=list[TranscriptRequestResponse])
async def list_transcript_requests(
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List transcript requests."""
    query = db.query(TranscriptRequest).filter(TranscriptRequest.is_deleted == False)
    
    if status:
        query = query.filter(TranscriptRequest.status == status)
    
    requests = query.offset(skip).limit(limit).all()
    return requests


@router.post("/requests", response_model=TranscriptRequestResponse)
async def create_transcript_request(
    data: TranscriptRequestCreate,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Create a new transcript request."""
    # Verify student exists
    student = db.query(Student).filter(
        Student.id == data.student_id,
        Student.is_deleted == False
    ).first()
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    request = TranscriptRequest(
        student_id=data.student_id,
        destination_type=data.destination_type,
        destination_address=data.destination_address,
        fee_amount=data.fee_amount,
        status=RequestStatus.SUBMITTED,
    )
    
    db.add(request)
    db.commit()
    db.refresh(request)
    
    return request


@router.get("/requests/{request_id}", response_model=TranscriptRequestResponse)
async def get_transcript_request(
    request_id: str,
    db: Session = Depends(get_db),
):
    """Get a specific transcript request."""
    request = db.query(TranscriptRequest).filter(
        TranscriptRequest.id == request_id,
        TranscriptRequest.is_deleted == False
    ).first()
    
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    return request


@router.post("/requests/{request_id}/pay")
async def mark_as_paid(
    request_id: str,
    db: Session = Depends(get_db),
):
    """Mark transcript request as paid."""
    request = db.query(TranscriptRequest).filter(
        TranscriptRequest.id == request_id,
        TranscriptRequest.is_deleted == False
    ).first()
    
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    request.paid_at = datetime.utcnow()
    request.status = RequestStatus.IN_REVIEW
    
    db.commit()
    
    return {"message": "Payment recorded"}


@router.post("/requests/{request_id}/approve")
async def approve_transcript_request(
    request_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Approve and issue transcript."""
    request = db.query(TranscriptRequest).filter(
        TranscriptRequest.id == request_id,
        TranscriptRequest.is_deleted == False
    ).first()
    
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    if request.status != RequestStatus.IN_REVIEW:
        raise HTTPException(status_code=400, detail="Request not in review")
    
    # Generate tracking number
    if not request.tracking_no:
        request.tracking_no = generate_tracking_no()
    
    # Generate transcript PDF
    student = db.query(Student).filter(Student.id == request.student_id).first()
    
    pdf_data = generate_transcript_pdf(
        student_name=f"{student.surname} {student.firstname}",
        student_dli=student.dli,
        programme=student.programme,
        faculty=student.faculty,
        department=student.department,
        degree_class="Second Class Upper",  # TODO: Calculate from results
        graduation_date=str(student.graduation_date) if student.graduation_date else "Pending",
        verification_token=request.tracking_no,
    )
    
    # TODO: Upload PDF to S3
    # request.file_url = upload_to_s3(pdf_data)
    
    request.status = RequestStatus.APPROVED
    request.issued_at = datetime.utcnow()
    
    db.commit()
    
    return {"message": "Transcript issued", "tracking_no": request.tracking_no}


@router.post("/requests/{request_id}/dispatch")
async def dispatch_transcript(
    request_id: str,
    db: Session = Depends(get_db),
):
    """Mark transcript as dispatched."""
    request = db.query(TranscriptRequest).filter(
        TranscriptRequest.id == request_id,
        TranscriptRequest.is_deleted == False
    ).first()
    
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    request.status = RequestStatus.DISPATCHED
    
    db.commit()
    
    return {"message": "Transcript dispatched"}

