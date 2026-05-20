"""Staff router."""

from datetime import date
from typing import Optional
from uuid import UUID
import csv
from io import StringIO
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy import or_
from sqlalchemy.orm import Session
from pydantic import BaseModel, field_serializer

from src.db import get_db
from src.models import Staff
from src.utils.idgen import generate_staff_no

router = APIRouter()


class StaffCreate(BaseModel):
    """Staff creation model."""
    staff_no: Optional[str] = None
    surname: str
    firstname: str
    othernames: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    role_title: str
    department: str
    appointment_date: Optional[date] = None
    leave_balance: int = 0


class StaffUpdate(BaseModel):
    """Staff update model."""
    surname: Optional[str] = None
    firstname: Optional[str] = None
    othernames: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    role_title: Optional[str] = None
    department: Optional[str] = None
    leave_balance: Optional[int] = None
    status: Optional[str] = None
    disciplinary_notes: Optional[str] = None


class StaffResponse(BaseModel):
    """Staff response model."""
    id: UUID
    staff_no: str
    surname: str
    firstname: str
    othernames: Optional[str]
    role_title: str
    department: str
    status: str
    
    @field_serializer('id')
    def serialize_id(self, value: UUID) -> str:
        return str(value)
    
    class Config:
        from_attributes = True


@router.get("/", response_model=list[StaffResponse])
async def list_staff(
    search: Optional[str] = None,
    department: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List staff with optional search and filter."""
    query = db.query(Staff).filter(Staff.is_deleted == False)
    
    if search:
        query = query.filter(
            or_(
                Staff.surname.ilike(f"%{search}%"),
                Staff.firstname.ilike(f"%{search}%"),
                Staff.staff_no.ilike(f"%{search}%"),
                Staff.email.ilike(f"%{search}%"),
            )
        )
    
    if department:
        query = query.filter(Staff.department.ilike(f"%{department}%"))
    
    staff_list = query.offset(skip).limit(limit).all()
    return staff_list


@router.post("/", response_model=StaffResponse)
async def create_staff(data: StaffCreate, db: Session = Depends(get_db)):
    """Create a new staff member."""
    # Generate staff number if not provided
    if not data.staff_no:
        data.staff_no = generate_staff_no(data.department, 2024)
    
    # Check if staff number already exists
    existing = db.query(Staff).filter(
        Staff.staff_no == data.staff_no,
        Staff.is_deleted == False
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Staff with this staff number already exists")
    
    staff = Staff(
        staff_no=data.staff_no,
        surname=data.surname,
        firstname=data.firstname,
        othernames=data.othernames,
        email=data.email,
        phone=data.phone,
        role_title=data.role_title,
        department=data.department,
        appointment_date=data.appointment_date,
        leave_balance=data.leave_balance,
        status="active",
    )
    
    db.add(staff)
    db.commit()
    db.refresh(staff)
    
    return staff


@router.post("/bulk-upload")
async def bulk_upload_staff(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Bulk upload staff from CSV."""
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be CSV")
    
    content = await file.read()
    csv_data = StringIO(content.decode('utf-8'))
    reader = csv.DictReader(csv_data)
    
    created = 0
    errors = []
    
    for row in reader:
        try:
            staff_no = row.get('staff_no') or generate_staff_no(row['department'], 2024)
            
            existing = db.query(Staff).filter(Staff.staff_no == staff_no, Staff.is_deleted == False).first()
            if existing:
                errors.append(f"Staff No {staff_no} already exists")
                continue
            
            staff = Staff(
                staff_no=staff_no,
                surname=row['surname'],
                firstname=row['firstname'],
                othernames=row.get('othernames'),
                email=row.get('email'),
                phone=row.get('phone'),
                role_title=row['role_title'],
                department=row['department'],
                appointment_date=date.fromisoformat(row['appointment_date']) if row.get('appointment_date') else None,
                leave_balance=int(row.get('leave_balance', 0)),
                status="active",
            )
            db.add(staff)
            created += 1
        except Exception as e:
            errors.append(f"Row {row.get('staff_no', 'unknown')}: {str(e)}")
    
    db.commit()
    return {"created": created, "errors": errors}


@router.get("/{staff_id}", response_model=StaffResponse)
async def get_staff(staff_id: str, db: Session = Depends(get_db)):
    """Get a specific staff member."""
    staff = db.query(Staff).filter(
        Staff.id == staff_id,
        Staff.is_deleted == False
    ).first()
    
    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")
    
    return staff


@router.patch("/{staff_id}", response_model=StaffResponse)
async def update_staff(
    staff_id: str,
    data: StaffUpdate,
    db: Session = Depends(get_db),
):
    """Update a staff member."""
    staff = db.query(Staff).filter(
        Staff.id == staff_id,
        Staff.is_deleted == False
    ).first()
    
    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")
    
    # Update fields
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(staff, field, value)
    
    db.commit()
    db.refresh(staff)
    
    return staff

