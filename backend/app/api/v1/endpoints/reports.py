"""Report and statistics endpoints.

This module implements dashboard statistics based on UC-010.
"""
from typing import Dict, Any
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id

router = APIRouter()


class DashboardStats(BaseModel):
    """Dashboard statistics model."""
    total_assets: int = 0
    in_stock_count: int = 0
    borrowed_count: int = 0
    under_maintenance_count: int = 0
    overdue_borrow_count: int = 0
    status_distribution: Dict[str, int] = {}


@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
) -> DashboardStats:
    """Get dashboard statistics.

    Implements SCN-024 (view dashboard with statistics cards).

    Returns:
        Dashboard statistics including:
        - Total asset count
        - In-stock count
        - Borrowed count
        - Under maintenance count
        - Overdue borrow count
        - Status distribution
    """
    from sqlalchemy import select, func
    from app.domain.entities.asset_orm import AssetORM
    from app.domain.entities.enums import AssetStatus
    from app.domain.entities.borrow_request_orm import BorrowRequestORM
    from app.domain.entities.enums import BorrowRequestStatus

    # Count total assets
    total_stmt = select(func.count(AssetORM.id))
    total_assets = db.execute(total_stmt).scalar() or 0

    # Count by status
    status_stmt = select(AssetORM.status, func.count(AssetORM.id)).group_by(AssetORM.status)
    status_results = db.execute(status_stmt).all()

    status_distribution = {}
    in_stock_count = 0
    borrowed_count = 0
    under_maintenance_count = 0

    for status, count in status_results:
        status_distribution[status] = count
        if status == AssetStatus.IN_STOCK.value:
            in_stock_count = count
        elif status == AssetStatus.BORROWED.value:
            borrowed_count = count
        elif status == AssetStatus.UNDER_MAINTENANCE.value:
            under_maintenance_count = count

    # Count by type
    type_stmt = select(AssetORM.asset_type, func.count(AssetORM.id)).group_by(AssetORM.asset_type)
    type_results = db.execute(type_stmt).all()
    type_distribution = {asset_type: count for asset_type, count in type_results}

    # Count overdue borrows
    from datetime import date
    today = date.today()
    overdue_stmt = select(func.count(BorrowRequestORM.id)).where(
        BorrowRequestORM.status == BorrowRequestStatus.APPROVED.value,
        BorrowRequestORM.expected_return_date < today
    )
    overdue_borrow_count = db.execute(overdue_stmt).scalar() or 0

    return DashboardStats(
        total_assets=total_assets,
        in_stock_count=in_stock_count,
        borrowed_count=borrowed_count,
        under_maintenance_count=under_maintenance_count,
        overdue_borrow_count=overdue_borrow_count,
        status_distribution=status_distribution,
    )


@router.get("/asset-status-distribution")
async def get_asset_status_distribution(
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN", "DEPT_MANAGER", "FINANCE"])),
) -> Dict[str, int]:
    """Get asset count by status.

    Args:
        db: Database session
        current_user: Current authenticated user

    Returns:
        Dictionary mapping status to count
    """
    # TODO(blueprint): Implement status distribution
    raise NotImplementedError("Asset status distribution not implemented")


@router.get("/department-asset-count")
async def get_department_asset_count(
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN", "DEPT_MANAGER"])),
) -> Dict[str, int]:
    """Get asset count by department.

    Args:
        db: Database session
        current_user: Current authenticated user

    Returns:
        Dictionary mapping department to asset count
    """
    # TODO(blueprint): Implement department asset count
    raise NotImplementedError("Department asset count not implemented")


@router.get("/overdue-rate")
async def get_overdue_rate(
    days: int = Query(30, ge=1),
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN"])),
) -> Dict[str, Any]:
    """Get overdue borrow rate statistics.

    Args:
        days: Time window in days
        db: Database session
        current_user: Current authenticated user

    Returns:
        Overdue rate statistics
    """
    # TODO(blueprint): Implement overdue rate
    raise NotImplementedError("Overdue rate not implemented")
