"""Audit log endpoints.

This module implements audit log query based on UC-009.
"""
from typing import Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id
from app.domain.entities.audit_log import (
    AuditLog,
    AuditLogQuery,
    AuditLogListResponse,
)

router = APIRouter()


@router.get("/", response_model=AuditLogListResponse)
async def list_audit_logs(
    operator_id: Optional[str] = None,
    object_type: Optional[str] = None,
    object_id: Optional[str] = None,
    action: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
) -> AuditLogListResponse:
    """Query audit logs with filters.

    Implements SCN-023 (query audit logs by operator, time range, etc).

    Args:
        operator_id: Filter by operator user ID
        object_type: Filter by object type (Asset, BorrowRequest, etc)
        object_id: Filter by specific object ID
        action: Filter by action (create, update, delete, etc)
        start_time: Filter by start time
        end_time: Filter by end time
        page: Page number
        page_size: Items per page
        db: Database session
        current_user_id: Current authenticated user ID (Auditor or SystemAdmin)

    Returns:
        Paginated list of audit logs
    """
    from app.application.services.audit_service import AuditService

    service = AuditService(db)
    return service.list_audit_logs(
        operator_id=operator_id,
        object_type=object_type,
        object_id=object_id,
        action=action,
        start_time=start_time,
        end_time=end_time,
        page=page,
        page_size=page_size,
    )


@router.get("/{log_id}", response_model=AuditLog)
async def get_audit_log(
    log_id: str,
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
) -> AuditLog:
    """Get audit log by ID.

    Args:
        log_id: Audit log ID
        db: Database session
        current_user_id: Current authenticated user ID

    Returns:
        Audit log details with before/after data
    """
    from app.application.services.audit_service import AuditService
    from app.common.errors import NotFoundError
    from fastapi import HTTPException

    service = AuditService(db)
    try:
        return service.get_audit_log(log_id)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
