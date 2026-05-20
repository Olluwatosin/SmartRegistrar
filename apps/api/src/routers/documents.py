"""Documents router."""

from typing import Optional
from datetime import datetime
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session
from pydantic import BaseModel, field_serializer

from src.db import get_db
from src.core.security import get_current_user_id
from src.models import Document, DocumentStatus, DocumentCategory, DocumentApproval, User
from src.utils.idgen import generate_doc_no
from src.utils.qr import generate_qr_code, get_verification_url
from src.utils.pdf import generate_document_pdf, generate_qr_hash

router = APIRouter()


class DocumentCreate(BaseModel):
    """Document creation model."""
    title: str
    category: str = "memo"
    body_html: str


class DocumentUpdate(BaseModel):
    """Document update model."""
    title: Optional[str] = None
    body_html: Optional[str] = None


class DocumentResponse(BaseModel):
    """Document response model."""
    id: UUID
    doc_no: Optional[str]
    title: str
    category: str
    status: str
    owner_id: UUID
    
    @field_serializer('id', 'owner_id')
    def serialize_uuid(self, value: UUID) -> str:
        return str(value)
    
    class Config:
        from_attributes = True


class ApprovalAction(BaseModel):
    """Approval action model."""
    action: str  # approve, reject, request_changes
    comment: Optional[str] = None


@router.get("/", response_model=list[DocumentResponse])
async def list_documents(
    status_filter: Optional[str] = None,
    search: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """List documents with optional filters."""
    query = db.query(Document).filter(Document.is_deleted == False)
    
    if status_filter:
        query = query.filter(Document.status == status_filter)
    
    if search:
        query = query.filter(
            or_(
                Document.title.ilike(f"%{search}%"),
                Document.doc_no.ilike(f"%{search}%"),
            )
        )
    
    documents = query.offset(skip).limit(limit).all()
    return documents


@router.post("/", response_model=DocumentResponse)
async def create_document(
    data: DocumentCreate,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Create a new document/memo."""
    document = Document(
        title=data.title,
        category=data.category,
        body_html=data.body_html,
        status=DocumentStatus.DRAFT,
        owner_id=user_id,
    )
    
    db.add(document)
    db.commit()
    db.refresh(document)
    
    return document


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: str,
    db: Session = Depends(get_db),
):
    """Get a specific document."""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.is_deleted == False
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    return document


@router.patch("/{document_id}", response_model=DocumentResponse)
async def update_document(
    document_id: str,
    data: DocumentUpdate,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Update a document (only if draft)."""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.is_deleted == False
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    if document.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if document.status != DocumentStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Can only update draft documents")
    
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(document, field, value)
    
    db.commit()
    db.refresh(document)
    
    return document


@router.post("/{document_id}/submit")
async def submit_document(
    document_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Submit document for approval."""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.is_deleted == False
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    if document.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if document.status != DocumentStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Document already submitted")
    
    # Move to review status
    document.status = DocumentStatus.REVIEW
    # TODO: Set current_approver_id based on approval workflow
    
    db.commit()
    
    return {"message": "Document submitted for approval"}


@router.post("/{document_id}/approve")
async def approve_document(
    document_id: str,
    action: ApprovalAction,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Approve, reject, or request changes to a document."""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.is_deleted == False
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    if document.status not in [DocumentStatus.REVIEW, DocumentStatus.DRAFT]:
        raise HTTPException(status_code=400, detail="Document not in review")
    
    # Record approval
    approval = DocumentApproval(
        document_id=document.id,
        step_no=1,  # TODO: Calculate based on workflow
        approver_id=user_id,
        action=action.action.upper(),
        comment=action.comment,
        acted_at=datetime.utcnow(),
    )
    db.add(approval)
    
    # Update document status
    if action.action.lower() == "approve":
        document.status = DocumentStatus.APPROVED
    elif action.action.lower() == "reject":
        document.status = DocumentStatus.DRAFT
    else:
        document.status = DocumentStatus.DRAFT
    
    db.commit()
    
    return {"message": f"Document {action.action}"}


@router.post("/{document_id}/issue")
async def issue_document(
    document_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id),
):
    """Issue a document (generate PDF and QR code)."""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.is_deleted == False
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    if document.status != DocumentStatus.APPROVED:
        raise HTTPException(status_code=400, detail="Document must be approved first")
    
    # Generate document number if not exists
    if not document.doc_no:
        document.doc_no = generate_doc_no()
    
    # Generate verification token
    verification_token = f"{document.doc_no}-{user_id[:8]}"
    qr_url = get_verification_url(verification_token)
    
    # Generate PDF
    # TODO: Implement actual PDF generation with QR code
    pdf_data = generate_document_pdf(
        doc_no=document.doc_no,
        title=document.title,
        content=document.body_html,
        issued_by="Registrar",
        issued_at=datetime.utcnow(),
        verification_token=verification_token,
    )
    
    # TODO: Upload PDF to S3 and get URL
    # document.file_url = upload_to_s3(pdf_data)
    document.qr_code_url = qr_url
    document.status = DocumentStatus.ISSUED
    document.issued_at = datetime.utcnow()
    
    db.commit()
    
    return {"message": "Document issued successfully", "doc_no": document.doc_no}

