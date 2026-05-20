"""ID generation utilities."""

from datetime import datetime
import random
import string


def generate_doc_no() -> str:
    """Generate document number (e.g., DOC/2024/001)."""
    year = datetime.utcnow().year
    num = random.randint(1, 999)
    return f"DOC/{year}/{num:03d}"


def generate_tracking_no() -> str:
    """Generate tracking number for transcripts."""
    prefix = "TR"
    year = datetime.utcnow().year
    num = random.randint(100000, 999999)
    return f"{prefix}{year}{num}"


def generate_ref_no() -> str:
    """Generate reference number for correspondences."""
    date_str = datetime.utcnow().strftime("%Y%m%d")
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"REF/{date_str}/{random_str}"


def generate_staff_no(department: str, year: int) -> str:
    """Generate staff number."""
    dept_code = department[:3].upper()
    num = random.randint(100, 999)
    return f"{dept_code}/{year}/{num:03d}"

