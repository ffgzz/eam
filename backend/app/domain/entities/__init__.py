"""Domain entities package."""
from app.domain.entities.user import User, UserCreate, UserUpdate, UserInDB
from app.domain.entities.asset import Asset, AssetCreate, AssetUpdate, AssetInDB
from app.domain.entities.borrow_request import (
    BorrowRequest,
    BorrowRequestCreate,
    BorrowRequestUpdate,
    BorrowRequestInDB,
)
from app.domain.entities.approval_record import (
    ApprovalRecord,
    ApprovalRecordCreate,
)
from app.domain.entities.audit_log import AuditLog, AuditLogCreate
from app.domain.entities.department import Department, DepartmentCreate

__all__ = [
    "User",
    "UserCreate",
    "UserUpdate",
    "UserInDB",
    "Asset",
    "AssetCreate",
    "AssetUpdate",
    "AssetInDB",
    "BorrowRequest",
    "BorrowRequestCreate",
    "BorrowRequestUpdate",
    "BorrowRequestInDB",
    "ApprovalRecord",
    "ApprovalRecordCreate",
    "AuditLog",
    "AuditLogCreate",
    "Department",
    "DepartmentCreate",
]
