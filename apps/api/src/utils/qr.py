"""QR code generation utilities."""

import io
import qrcode
from qrcode.image.pil import PilImage

from src.core.config import get_settings

settings = get_settings()


def generate_qr_code(data: str) -> bytes:
    """Generate QR code image as bytes."""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to bytes
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    
    return buffer.read()


def get_verification_url(token: str) -> str:
    """Generate verification URL for QR code."""
    base = settings.base_url.rstrip("/")
    return f"{base}/verify/{token}"

