"""Document and memo models."""

from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, Enum as SQLEnum, ForeignKey, Integer
from enum import Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.db.base import BaseModel


class DocumentStatus(str, Enum):
    """Document status enum."""

    DRAFT = "draft"
    REVIEW = "review"
    APPROVED = "approved"
    ISSUED = "issued"


class DocumentCategory(str, Enum):
    """Document category enum."""

    MEMO = "memo"
    CIRCULAR = "circular"
    NOTICE = "notice"
    LETTER = "letter"
    REPORT = "report"


class Document(BaseModel):
    """Document/Memo model."""

    __tablename__ = "documents"

    doc_no = Column(String(100), unique=True, nullable=True, index=True)
    title = Column(String(500), nullable=False, index=True)
    category = Column(SQLEnum(DocumentCategory), default=DocumentCategory.MEMO, nullable=False)
    
    body_html = Column(Text, nullable=False)
    status = Column(SQLEnum(DocumentStatus), default=DocumentStatus.DRAFT, nullable=False, index=True)
    
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    current_approver_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    
    issued_at = Column(DateTime(timezone=True), nullable=True)
    qr_code_url = Column(String(500), nullable=True)
    file_url = Column(String(500), nullable=True)

    # Relationships
    owner = relationship("User", foreign_keys=[owner_id], backref="owned_documents")
    current_approver = relationship("User", foreign_keys=[current_approver_id])
    approvals = relationship("DocumentApproval", back_populates="document", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Document {self.doc_no} - {self.title}>"


class DocumentApproval(BaseModel):
    """Document approval history model."""

    __tablename__ = "document_approvals"

    document_id = Column(UUID(as_uuid=True), ForeignKey("documents.id"), nullable=False, index=True)
    step_no = Column(Integer, nullable=False)  # Approval step sequence
    approver_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    action = Column(String(20), nullable=False)  # APPROVE, REJECT, REQUEST_CHANGES
    comment = Column(Text, nullable=True)
    
    acted_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    document = relationship("Document", back_populates="approvals", foreign_keys=[document_id])
    approver = relationship("User", foreign_keys=[approver_id])

    def __repr__(self) -> str:
        return f"<DocumentApproval doc_id={self.document_id} action={self.action}>"

