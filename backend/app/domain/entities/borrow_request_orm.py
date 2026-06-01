"""BorrowRequest ORM model for SQLAlchemy.

This module defines the SQLAlchemy ORM model for BorrowRequest entity.
"""
from datetime import datetime, date
from typing import Optional, List
import uuid

from sqlalchemy import String, Date, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base, TimestampMixin
from app.domain.entities.enums import BorrowRequestStatus


class BorrowRequestORM(Base, TimestampMixin):
    """SQLAlchemy ORM model for borrow requests."""

    __tablename__ = "borrow_requests"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    request_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    applicant_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    applicant_name: Mapped[str] = mapped_column(String(100), nullable=False)
    asset_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    asset_tag: Mapped[str] = mapped_column(String(50), nullable=False)
    asset_name: Mapped[str] = mapped_column(String(200), nullable=False)
    reason: Mapped[str] = mapped_column(Text, nullable=False)
    expected_return_date: Mapped[date] = mapped_column(Date, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default=BorrowRequestStatus.PENDING.value)
    approval_history: Mapped[Optional[List[dict]]] = mapped_column(JSON, nullable=True, default=list)
    created_by: Mapped[str] = mapped_column(String(36), nullable=False)

    def to_pydantic(self):
        """Convert to Pydantic model."""
        from app.domain.entities.borrow_request import BorrowRequest, ApprovalInfo
        from app.domain.entities.enums import BorrowRequestStatus

        approval_list = []
        if self.approval_history:
            for item in self.approval_history:
                approval_list.append(ApprovalInfo(**item))

        return BorrowRequest(
            id=self.id,
            request_code=self.request_code,
            applicant_id=self.applicant_id,
            applicant_name=self.applicant_name,
            asset_id=self.asset_id,
            asset_tag=self.asset_tag,
            asset_name=self.asset_name,
            reason=self.reason,
            expected_return_date=self.expected_return_date,
            status=BorrowRequestStatus(self.status),
            approval_history=approval_list,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )