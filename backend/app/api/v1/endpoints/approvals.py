"""Approval endpoints.

This module implements approval operations for borrow requests based on UC-004.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id
from app.domain.entities.borrow_request import (
    BorrowRequest,
    BorrowRequestApproval,
    BorrowRequestStatus,
)

router = APIRouter()


@router.get("/pending", response_model=List[BorrowRequest])
async def list_pending_approvals(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> List[BorrowRequest]:
    """List pending approvals for current user.

    Returns:
        List of borrow requests pending approval by current user

    Notes:
        - DeptManager sees requests from their department (status=DEPT_APPROVED)
        - AssetAdmin sees requests with status=DEPT_APPROVED
    """
    # TODO(blueprint): Implement pending approval listing
    raise NotImplementedError("Pending approval listing not implemented")


@router.post("/approve", response_model=BorrowRequest)
async def approve_borrow_request(
    approval_data: BorrowRequestApproval,
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
) -> BorrowRequest:
    """Approve borrow request.

    Implements:
    - SCN-010 (DeptManager approves -> DeptApproved)
    - SCN-011 (AssetAdmin approves -> Approved, asset status changes)

    Args:
        approval_data: Approval decision with optional comment
        db: Database session
        current_user_id: Current authenticated user ID (DeptManager or AssetAdmin)

    Returns:
        Updated borrow request
    """
    from app.application.services.borrow_request_service import BorrowRequestService
    from app.common.errors import SoDViolationError, ValidationError
    from app.infrastructure.repositories.borrow_request_repository import BorrowRequestRepository
    from fastapi import HTTPException

    service = BorrowRequestService(db)
    repo = BorrowRequestRepository(db)

    # Handle SoD violation separately to return 403
    try:
        if approval_data.result.upper() == "APPROVED":
            # Check current status to determine which approval method to use
            request = repo.get_by_id(approval_data.request_id)
            if not request:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Borrow request not found")

            if request.status == BorrowRequestStatus.PENDING.value:
                # First approval: DeptManager approval
                result = service.approve_by_dept_manager(
                    request_code=approval_data.request_id,
                    approver_id=current_user_id,
                    comment=approval_data.comment,
                )
            elif request.status == BorrowRequestStatus.DEPT_APPROVED.value:
                # Second approval: AssetAdmin approval with stock-out
                result = service.approve_by_asset_admin(
                    request_id=approval_data.request_id,
                    approver_id=current_user_id,
                    comment=approval_data.comment,
                )
            else:
                raise ValidationError(f"Cannot approve request in {request.status} status")
        else:
            result = service.reject(
                request_id=approval_data.request_id,
                approver_id=current_user_id,
                reason=approval_data.comment or "Rejected",
            )
        return result
    except SoDViolationError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/reject", response_model=BorrowRequest)
async def reject_borrow_request(
    approval_data: BorrowRequestApproval,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> BorrowRequest:
    """Reject borrow request.

    Args:
        approval_data: Rejection with required comment explaining reason
        db: Database session
        current_user: Current authenticated user (DeptManager or AssetAdmin)

    Returns:
        Updated borrow request with Rejected status
    """
    # TODO(blueprint): Implement rejection
    raise NotImplementedError("Borrow request rejection not implemented")
