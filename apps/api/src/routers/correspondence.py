"""Correspondence router."""

from datetime import date
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import or_
from sqlalchemy.orm import Session
from pydantic import BaseModel

from src.db import get_db
from src.models import Correspondence, CorrespondenceChannel, CorrespondenceStatus
from src.utils.idgen import generate_ref_no

router = APIRouter()


class CorrespondenceCreate(BaseModel):
    """Correspondence creation model."""
    sender: str
    recipient: str
    subject: str
    body: str
    channel: str = "internal"
    due_date: Optional[date] = None


class CorrespondenceResponse(BaseModel):
    """Correspondence response model."""
    id: str
    ref_no: str
    sender: str
    recipient: str
    subject: str
    status: str
    
    class Config:
        from_attributes = True


@router.get("/", response_model=list[CorrespondenceResponse])
async def list_correspondence(
    search: Optional[str] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List correspondence with optional filters."""
    query = db.query(Correspondence).filter(Correspondence.is_deleted == False)
    
    if search:
        query = query.filter(
            or_(
                Correspondence.subject.ilike(f"%{search}%"),
                Correspondence.ref_no.ilike(f"%{search}%"),
            )
        )
    
    if status:
        query = query.filter(Correspondence.status == status)
    
    items = query.offset(skip).limit(limit).all()
    return items


@router.post("/", response_model=CorrespondenceResponse)
async def create_correspondence(
    data: CorrespondenceCreate,
    db: Session = Depends(get_db),
):
    """Create a new correspondence record."""
    ref_no = generate_ref_no()
    
    correspondence = Correspondence(
        ref_no=ref_no,
        sender=data.sender,
        recipient=data.recipient,
        subject=data.subject,
        body=data.body,
        channel=data.channel,
        status=CorrespondenceStatus.PENDING,
        due_date=data.due_date,
    )
    
    db.add(correspondence)
    db.commit()
    db.refresh(correspondence)
    
    return correspondence


@router.get("/{correspondence_id}", response_model=CorrespondenceResponse)
async def get_correspondence(
    correspondence_id: str,
    db: Session = Depends(get_db),
):
    """Get a specific correspondence."""
    correspondence = db.query(Correspondence).filter(
        Correspondence.id == correspondence_id,
        Correspondence.is_deleted == False
    ).first()
    
    if not correspondence:
        raise HTTPException(status_code=404, detail="Correspondence not found")
    
    return correspondence

