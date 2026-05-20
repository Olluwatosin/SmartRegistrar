"""Students router."""

from typing import Optional
from uuid import UUID
import csv
from io import StringIO
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy import or_
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict, field_serializer

from src.db import get_db
from src.models import Student, StudentStatus
from src.utils.idgen import generate_tracking_no

router = APIRouter()


class StudentCreate(BaseModel):
    """Student creation model."""
    dli: str
    jamb_reg: Optional[str] = None
    surname: str
    firstname: str
    othernames: Optional[str] = None
    faculty: str
    department: str
    programme: str
    level: str
    email: Optional[str] = None
    phone: Optional[str] = None


class StudentResponse(BaseModel):
    """Student response model."""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    dli: str
    surname: str
    firstname: str
    faculty: str
    department: str
    programme: str
    level: str
    status: str
    
    @field_serializer('id')
    def serialize_id(self, value: UUID) -> str:
        return str(value)


@router.get("/", response_model=list[StudentResponse])
async def list_students(
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List students with optional search."""
    query = db.query(Student).filter(Student.is_deleted == False)
    
    if search:
        query = query.filter(
            or_(
                Student.surname.ilike(f"%{search}%"),
                Student.firstname.ilike(f"%{search}%"),
                Student.dli.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%"),
            )
        )
    
    students = query.offset(skip).limit(limit).all()
    return students


@router.post("/", response_model=StudentResponse)
async def create_student(data: StudentCreate, db: Session = Depends(get_db)):
    """Create a new student."""
    # Check if DLI already exists
    existing = db.query(Student).filter(
        Student.dli == data.dli,
        Student.is_deleted == False
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Student with this DLI already exists")
    
    student = Student(
        dli=data.dli,
        jamb_reg=data.jamb_reg,
        surname=data.surname,
        firstname=data.firstname,
        othernames=data.othernames,
        faculty=data.faculty,
        department=data.department,
        programme=data.programme,
        level=data.level,
        email=data.email,
        phone=data.phone,
        status=StudentStatus.ACTIVE,
    )
    
    db.add(student)
    db.commit()
    db.refresh(student)
    
    return student


@router.post("/bulk-upload")
async def bulk_upload_students(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Bulk upload students from CSV."""
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be CSV")
    
    content = await file.read()
    csv_data = StringIO(content.decode('utf-8'))
    reader = csv.DictReader(csv_data)
    
    created = 0
    errors = []
    
    for row in reader:
        try:
            existing = db.query(Student).filter(Student.dli == row['dli'], Student.is_deleted == False).first()
            if existing:
                errors.append(f"DLI {row['dli']} already exists")
                continue
            
            student = Student(
                dli=row['dli'],
                jamb_reg=row.get('jamb_reg'),
                surname=row['surname'],
                firstname=row['firstname'],
                othernames=row.get('othernames'),
                faculty=row['faculty'],
                department=row['department'],
                programme=row['programme'],
                level=row['level'],
                email=row.get('email'),
                phone=row.get('phone'),
                status=StudentStatus.ACTIVE,
            )
            db.add(student)
            created += 1
        except Exception as e:
            errors.append(f"Row {row.get('dli', 'unknown')}: {str(e)}")
    
    db.commit()
    return {"created": created, "errors": errors}


@router.get("/{student_id}", response_model=StudentResponse)
async def get_student(student_id: str, db: Session = Depends(get_db)):
    """Get a specific student."""
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.is_deleted == False
    ).first()
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return student


