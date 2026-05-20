"""Models module."""

from src.models.user import User
from src.models.role import Role, UserRole
from src.models.student import Student, StudentStatus, Gender
from src.models.staff import Staff
from src.models.document import Document, DocumentApproval, DocumentStatus, DocumentCategory
from src.models.meeting import (
    Meeting,
    MeetingAttendee,
    MeetingMinutes,
    MeetingStatus,
    AttendanceStatus,
)
from src.models.transcript import (
    TranscriptRequest,
    Certificate,
    DestinationType,
    RequestStatus,
)
from src.models.audit import AuditLog, Notification, NotificationStatus
from src.models.settings import Setting
from src.models.correspondence import Correspondence, CorrespondenceChannel, CorrespondenceStatus

__all__ = [
    "User",
    "Role",
    "UserRole",
    "Student",
    "StudentStatus",
    "Gender",
    "Staff",
    "Document",
    "DocumentApproval",
    "DocumentStatus",
    "DocumentCategory",
    "Meeting",
    "MeetingAttendee",
    "MeetingMinutes",
    "MeetingStatus",
    "AttendanceStatus",
    "TranscriptRequest",
    "Certificate",
    "DestinationType",
    "RequestStatus",
    "AuditLog",
    "Notification",
    "NotificationStatus",
    "Setting",
    "Correspondence",
    "CorrespondenceChannel",
    "CorrespondenceStatus",
]

