"""PDF generation utilities."""

from datetime import datetime
import hashlib
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

from src.core.config import get_settings
from src.utils.qr import generate_qr_code, get_verification_url

settings = get_settings()


def generate_document_pdf(
    doc_no: str,
    title: str,
    content: str,
    issued_by: str,
    issued_at: datetime,
    verification_token: str,
) -> BytesIO:
    """Generate PDF for an issued document with QR code."""
    buffer = BytesIO()
    
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20*mm,
        leftMargin=20*mm,
        topMargin=20*mm,
        bottomMargin=20*mm,
    )

    # Story content
    story = []
    
    # Header
    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    heading_style = styles["Heading1"]
    normal_style = styles["Normal"]
    
    # Add JBU logo placeholder (to be replaced)
    story.append(Paragraph("JIMOH BABALOLA UNIVERSITY", title_style))
    story.append(Paragraph("OFFICE OF THE REGISTRAR", heading_style))
    story.append(Spacer(1, 12))
    
    # Document info
    story.append(Paragraph(f"Document Number: {doc_no}", normal_style))
    story.append(Paragraph(f"Title: {title}", normal_style))
    story.append(Spacer(1, 12))
    
    # Content
    story.append(Paragraph(content, normal_style))
    story.append(Spacer(1, 12))
    
    # Footer
    story.append(Spacer(1, 20))
    story.append(Paragraph(f"Issued by: {issued_by}", normal_style))
    story.append(Paragraph(f"Date: {issued_at.strftime('%d %b %Y')}", normal_style))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Powered by SMAT Concept & Innovative Solutions Ltd", normal_style))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    
    return buffer


def generate_transcript_pdf(
    student_name: str,
    student_dli: str,
    programme: str,
    faculty: str,
    department: str,
    degree_class: str,
    graduation_date: str,
    verification_token: str,
) -> BytesIO:
    """Generate transcript PDF."""
    buffer = BytesIO()
    
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20*mm,
        leftMargin=20*mm,
        topMargin=20*mm,
        bottomMargin=20*mm,
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Header
    story.append(Paragraph("JIMOH BABALOLA UNIVERSITY", styles["Title"]))
    story.append(Paragraph("OFFICIAL TRANSCRIPT", styles["Heading1"]))
    story.append(Spacer(1, 12))
    
    # Student info
    story.append(Paragraph(f"Student Name: {student_name}", styles["Normal"]))
    story.append(Paragraph(f"DLI Number: {student_dli}", styles["Normal"]))
    story.append(Paragraph(f"Programme: {programme}", styles["Normal"]))
    story.append(Paragraph(f"Faculty: {faculty}", styles["Normal"]))
    story.append(Paragraph(f"Department: {department}", styles["Normal"]))
    story.append(Paragraph(f"Degree Class: {degree_class}", styles["Normal"]))
    story.append(Paragraph(f"Graduation Date: {graduation_date}", styles["Normal"]))
    story.append(Spacer(1, 20))
    
    # Results table would go here (stub)
    story.append(Paragraph("ACADEMIC RESULTS", styles["Heading2"]))
    story.append(Paragraph("(To be populated with actual results)", styles["Normal"]))
    
    # Footer
    story.append(Spacer(1, 20))
    story.append(Paragraph("Powered by SMAT Concept & Innovative Solutions Ltd", styles["Normal"]))
    
    doc.build(story)
    buffer.seek(0)
    
    return buffer


def generate_qr_hash(content: str) -> str:
    """Generate SHA-256 hash for document verification."""
    return hashlib.sha256(content.encode()).hexdigest()

