"""Audit log service layer.

This service handles audit log creation and query.
"""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session

from app.domain.entities.audit_log import AuditLog, AuditLogCreate, AuditLogListResponse
from app.infrastructure.repositories.audit_log_repository import AuditLogRepository
from app.common.errors import NotFoundError


class AuditService:
    """Service for audit log operations."""

    def __init__(self, db: Session):
        """Initialize audit service.

        Args:
            db: Database session
        """
        self.db = db
        self.audit_repo = AuditLogRepository(db)

    def create_audit_log(self, log_data: AuditLogCreate) -> AuditLog:
        """Create audit log entry.

        This should be called after all critical business operations.

        Args:
            log_data: Audit log creation data

        Returns:
            Created audit log
        """
        audit_log = self.audit_repo.create_audit_log(
            operator_id=log_data.operator_id,
            operator_name=log_data.operator_name,
            object_type=log_data.object_type,
            object_id=log_data.object_id,
            action=log_data.action,
            before_data=log_data.before_data,
            after_data=log_data.after_data,
            ip=log_data.ip,
            user_agent=log_data.user_agent,
        )
        return audit_log.to_pydantic()

    def list_audit_logs(
        self,
        operator_id: Optional[str] = None,
        object_type: Optional[str] = None,
        object_id: Optional[str] = None,
        action: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> AuditLogListResponse:
        """List audit logs with filters and pagination.

        Args:
            operator_id: Filter by operator
            object_type: Filter by object type
            object_id: Filter by object ID
            action: Filter by action
            start_time: Filter by start time
            end_time: Filter by end time
            page: Page number
            page_size: Items per page

        Returns:
            Paginated audit log response
        """
        skip = (page - 1) * page_size
        logs, total = self.audit_repo.list_with_filters(
            operator_id=operator_id,
            object_type=object_type,
            object_id=object_id,
            action=action,
            start_time=start_time,
            end_time=end_time,
            skip=skip,
            limit=page_size,
        )
        total_pages = (total + page_size - 1) // page_size

        return AuditLogListResponse(
            items=[log.to_pydantic() for log in logs],
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        )

    def get_audit_log(self, log_id: str) -> AuditLog:
        """Get audit log by ID.

        Args:
            log_id: Audit log ID

        Returns:
            Audit log details

        Raises:
            NotFoundError: If audit log not found
        """
        log = self.audit_repo.get(log_id)
        if not log:
            raise NotFoundError("AuditLog", log_id)
        return log.to_pydantic()
