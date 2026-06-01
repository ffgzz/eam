"""AuditLog repository for database operations."""
from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, func
from datetime import datetime

from app.domain.entities.audit_log_orm import AuditLogORM
from app.infrastructure.repositories.base import BaseRepository


class AuditLogRepository(BaseRepository[AuditLogORM]):
    """Repository for AuditLog entities."""

    def __init__(self, db: Session):
        """Initialize AuditLogRepository.

        Args:
            db: Database session
        """
        super().__init__(AuditLogORM, db)

    def create_audit_log(
        self,
        operator_id: str,
        operator_name: str,
        object_type: str,
        object_id: str,
        action: str,
        before_data: dict = None,
        after_data: dict = None,
        ip: str = None,
        user_agent: str = None,
    ) -> AuditLogORM:
        """Create a new audit log entry.

        Args:
            operator_id: Operator user ID
            operator_name: Operator display name
            object_type: Object type (Asset, BorrowRequest, etc)
            object_id: Object ID
            action: Action (create, update, delete, approve, reject, etc)
            before_data: Before state data
            after_data: After state data
            ip: IP address
            user_agent: User agent string

        Returns:
            Created AuditLogORM
        """
        import uuid
        audit_log = AuditLogORM(
            id=str(uuid.uuid4()),
            operator_id=operator_id,
            operator_name=operator_name,
            object_type=object_type,
            object_id=object_id,
            action=action,
            before_data=before_data,
            after_data=after_data,
            ip=ip,
            user_agent=user_agent,
            timestamp=datetime.utcnow(),
        )
        return self.create(audit_log)

    def list_with_filters(
        self,
        operator_id: Optional[str] = None,
        object_type: Optional[str] = None,
        object_id: Optional[str] = None,
        action: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        skip: int = 0,
        limit: int = 20,
    ) -> Tuple[List[AuditLogORM], int]:
        """List audit logs with filters and pagination.

        Args:
            operator_id: Filter by operator
            object_type: Filter by object type
            object_id: Filter by object ID
            action: Filter by action
            start_time: Filter by start time
            end_time: Filter by end time
            skip: Number of records to skip
            limit: Maximum number of records

        Returns:
            Tuple of (list of audit logs, total count)
        """
        conditions = []
        if operator_id:
            conditions.append(AuditLogORM.operator_id == operator_id)
        if object_type:
            conditions.append(AuditLogORM.object_type == object_type)
        if object_id:
            conditions.append(AuditLogORM.object_id == object_id)
        if action:
            conditions.append(AuditLogORM.action == action)
        if start_time:
            conditions.append(AuditLogORM.timestamp >= start_time)
        if end_time:
            conditions.append(AuditLogORM.timestamp <= end_time)

        # Count total
        count_stmt = select(func.count(AuditLogORM.id))
        if conditions:
            count_stmt = count_stmt.where(and_(*conditions))
        total = self.db.execute(count_stmt).scalar() or 0

        # Get paginated results
        stmt = select(AuditLogORM)
        if conditions:
            stmt = stmt.where(and_(*conditions))
        stmt = stmt.offset(skip).limit(limit).order_by(AuditLogORM.timestamp.desc())
        logs = list(self.db.execute(stmt).scalars().all())

        return logs, total