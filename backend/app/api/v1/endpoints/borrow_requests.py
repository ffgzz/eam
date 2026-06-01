"""Borrow request endpoints.

This module implements borrow request creation and management based on UC-004.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id
from app.domain.entities.borrow_request import (
    BorrowRequest,
    BorrowRequestCreate,
    BorrowRequestUpdate,
    BorrowRequestListResponse,
    BorrowRequestStatus,
)

router = APIRouter()


@router.get("/", response_model=BorrowRequestListResponse)
async def list_borrow_requests(
    status: Optional[BorrowRequestStatus] = None,
    applicant_id: Optional[str] = None,
    asset_id: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> BorrowRequestListResponse:
    """List borrow requests with filtering.

    Args:
        status: Filter by request status
        applicant_id: Filter by applicant
        asset_id: Filter by asset
        page: Page number
        page_size: Items per page
        db: Database session
        current_user: Current authenticated user

    Returns:
        Paginated list of borrow requests
    """
    # TODO(blueprint): Implement borrow request listing
    raise NotImplementedError("Borrow request listing not implemented")


@router.get("/{request_id}", response_model=BorrowRequest)
async def get_borrow_request(
    request_id: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> BorrowRequest:
    """Get borrow request by ID.

    Args:
        request_id: Request ID
        db: Database session
        current_user: Current authenticated user

    Returns:
        Borrow request details
    """
    # TODO(blueprint): Implement borrow request retrieval
    raise NotImplementedError("Borrow request retrieval not implemented")


@router.post("/", response_model=BorrowRequest, status_code=status.HTTP_201_CREATED)
async def create_borrow_request(
    request_data: BorrowRequestCreate,
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
) -> BorrowRequest:
    """Create new borrow request.

    Implements SCN-009 (employee submits borrow request).

    Args:
        request_data: Borrow request creation data
        db: Database session
        current_user_id: Current authenticated user ID (employee)

    Returns:
        Created borrow request with Pending status
    """
    from app.application.services.borrow_request_service import BorrowRequestService
    service = BorrowRequestService(db)
    return service.create_borrow_request(request_data, current_user_id)


@router.put("/{request_id}", response_model=BorrowRequest)
async def update_borrow_request(
    request_id: str,
    request_data: BorrowRequestUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> BorrowRequest:
    """Update borrow request (only if Pending and owner).

    Args:
        request_id: Request ID to update
        request_data: Update data
        db: Database session
        current_user: Current authenticated user

    Returns:
        Updated borrow request
    """
    # TODO(blueprint): Implement borrow request update
    raise NotImplementedError("Borrow request update not implemented")


@router.delete("/{request_id}", status_code=status.HTTP_204_NO_CONTENT)
async def cancel_borrow_request(
    request_id: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> None:
    """Cancel borrow request (only if Pending and owner).

    Args:
        request_id: Request ID to cancel
        db: Database session
        current_user: Current authenticated user
    """
    # TODO(blueprint): Implement borrow request cancellation
    raise NotImplementedError("Borrow request cancellation not implemented")
