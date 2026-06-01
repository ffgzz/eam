"""Enum definitions for domain entities.

This module defines enums based on spec.ir.yaml states and business rules.
"""
from enum import Enum


class AssetStatus(str, Enum):
    """Asset status enum based on spec state machine.

    States: PLANNED, ORDERED, RECEIVED, IN_STOCK, RESERVED, IN_USE,
    BORROWED, IN_TRANSIT, UNDER_MAINTENANCE, QUARANTINED, RETIRED,
    DISPOSED, LOST, STOLEN
    """
    PLANNED = "PLANNED"
    ORDERED = "ORDERED"
    RECEIVED = "RECEIVED"
    IN_STOCK = "IN_STOCK"
    RESERVED = "RESERVED"
    IN_USE = "IN_USE"
    BORROWED = "BORROWED"
    IN_TRANSIT = "IN_TRANSIT"
    UNDER_MAINTENANCE = "UNDER_MAINTENANCE"
    QUARANTINED = "QUARANTINED"
    RETIRED = "RETIRED"
    DISPOSED = "DISPOSED"
    LOST = "LOST"
    STOLEN = "STOLEN"


class AssetType(str, Enum):
    """Asset type enum."""
    HARDWARE = "HARDWARE"
    SOFTWARE = "SOFTWARE"
    CLOUD = "CLOUD"
    GENERAL = "GENERAL"


class BorrowRequestStatus(str, Enum):
    """Borrow request status enum based on dual-approval flow."""
    PENDING = "PENDING"  # Initial state
    DEPT_APPROVED = "DEPT_APPROVED"  # Department manager approved
    ADMIN_APPROVED = "ADMIN_APPROVED"  # Asset admin approved
    APPROVED = "APPROVED"  # Fully approved
    REJECTED = "REJECTED"  # Rejected
    CLOSED = "CLOSED"  # Closed/Returned


class ApprovalResult(str, Enum):
    """Approval result enum."""
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class ReturnAcceptanceResult(str, Enum):
    """Return acceptance result enum.

    Based on spec UC-005: normal, damaged, missing, lost
    """
    NORMAL = "NORMAL"  # 正常归还
    DAMAGED = "DAMAGED"  # 损坏归还
    MISSING = "MISSING"  # 缺失归还
    LOST = "LOST"  # 丢失归还


class RoleType(str, Enum):
    """Role type enum based on spec ROLE-001 to ROLE-008."""
    EMPLOYEE = "EMPLOYEE"  # 普通员工
    DEPT_MANAGER = "DEPT_MANAGER"  # 部门经理
    ASSET_ADMIN = "ASSET_ADMIN"  # 资产管理员
    PROCUREMENT = "PROCUREMENT"  # 采购人员
    FINANCE = "FINANCE"  # 财务人员
    SECURITY_OFFICER = "SECURITY_OFFICER"  # 安全管理员
    AUDITOR = "AUDITOR"  # 审计员
    SYSTEM_ADMIN = "SYSTEM_ADMIN"  # 系统管理员


class RepairStatus(str, Enum):
    """Repair order status enum."""
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class InventoryStatus(str, Enum):
    """Inventory task status enum."""
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"


class RetirementStatus(str, Enum):
    """Retirement request status enum."""
    PENDING = "PENDING"
    FINANCE_APPROVED = "FINANCE_APPROVED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
