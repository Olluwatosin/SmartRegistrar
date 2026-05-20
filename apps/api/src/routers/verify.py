"""Public verification router."""

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from src.db import SessionLocal
from src.models import Document, TranscriptRequest

router = APIRouter()


@router.get("/verify/{token}", response_class=HTMLResponse)
async def verify_document(token: str):
    """Public document verification endpoint."""
    db = SessionLocal()
    
    try:
        # Try to find document by QR code URL containing token
        document = db.query(Document).filter(
            Document.qr_code_url.contains(token),
            Document.is_deleted == False
        ).first()
        
        if document:
            html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Document Verification</title>
                <style>
                    body {{ font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }}
                    .valid {{ color: green; font-weight: bold; }}
                    .info {{ background: #f5f5f5; padding: 20px; border-radius: 5px; margin: 20px 0; }}
                </style>
            </head>
            <body>
                <h1>Document Verification</h1>
                <div class="valid">✓ VALID</div>
                <div class="info">
                    <p><strong>Document:</strong> {document.title}</p>
                    <p><strong>Number:</strong> {document.doc_no}</p>
                    <p><strong>Issued:</strong> {document.issued_at}</p>
                </div>
                <p style="font-size: 0.8em; color: #666;">Powered by SMAT Concept & Innovative Solutions Ltd</p>
            </body>
            </html>
            """
            return HTMLResponse(content=html)
        
        # Try transcript request
        transcript = db.query(TranscriptRequest).filter(
            TranscriptRequest.qr_code_url.contains(token),
            TranscriptRequest.is_deleted == False
        ).first()
        
        if transcript:
            html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Transcript Verification</title>
                <style>
                    body {{ font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }}
                    .valid {{ color: green; font-weight: bold; }}
                    .info {{ background: #f5f5f5; padding: 20px; border-radius: 5px; margin: 20px 0; }}
                </style>
            </head>
            <body>
                <h1>Transcript Verification</h1>
                <div class="valid">✓ VALID</div>
                <div class="info">
                    <p><strong>Tracking Number:</strong> {transcript.tracking_no}</p>
                    <p><strong>Status:</strong> {transcript.status}</p>
                </div>
                <p style="font-size: 0.8em; color: #666;">Powered by SMAT Concept & Innovative Solutions Ltd</p>
            </body>
            </html>
            """
            return HTMLResponse(content=html)
        
        # Not found
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Document Verification</title>
            <style>
                body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }
                .invalid { color: red; font-weight: bold; }
            </style>
        </head>
        <body>
            <h1>Document Verification</h1>
            <div class="invalid">✗ INVALID / REVOKED</div>
            <p>This document could not be verified. It may have been revoked or the token is invalid.</p>
            <p style="font-size: 0.8em; color: #666;">Powered by SMAT Concept & Innovative Solutions Ltd</p>
        </body>
        </html>
        """
        return HTMLResponse(content=html, status_code=404)
    finally:
        db.close()
