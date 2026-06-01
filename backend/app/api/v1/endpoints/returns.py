"""Return and acceptance endpoints.

This module implements return acceptance based on UC-005.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id
from app.domain.entities.borrow_request import BorrowRequest
from app.domain.entities.enums import ReturnAcceptanceResult

router = APIRouter()


class ReturnAcceptanceRequest(BaseModel):
    """Return acceptance request model."""
    request_id: str = Field(..., description="Borrow request ID")
    result: ReturnAcceptanceResult = Field(..., description="Acceptance result")
    comment: str = Field(..., description="Acceptance comment")
    damaged_description: str = Field(None, description="Damage description if damaged")


@router.get("/pending", response_model=List[BorrowRequest])
async def list_pending_returns(
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN"])),
) -> List[BorrowRequest]:
    """List borrow requests ready for return acceptance.

    Returns:
        List of borrow requests with Approved status awaiting return
    """
    # TODO(blueprint): Implement pending return listing
    raise NotImplementedError("Pending return listing not implemented")


@router.post("/accept", response_model=BorrowRequest)
async def accept_return(
    acceptance: ReturnAcceptanceRequest,
    db: Session = Depends(get_db),
    current_user_id: str = Depends(get_current_user_id),
) -> BorrowRequest:
    """Accept asset return with acceptance result.

    Implements:
    - SCN-014 (Normal return -> InStock)
    - SCN-015 (Damaged return -> UnderMaintenance + RepairOrder)
    - SCN-016 (Missing/Lost return -> Lost)

    Args:
        acceptance: Return acceptance data with result
        db: Database session
        current_user_id: Current authenticated user ID (AssetAdmin)

    Returns:
        Updated borrow request and asset status
    """
    from app.application.services.borrow_request_service import BorrowRequestService
    from app.common.errors import ValidationError
    from fastapi import HTTPException

    service = BorrowRequestService(db)

    try:
        result = service.accept_return(
            request_id=acceptance.request_id,
            result=acceptance.result.value,
            comment=acceptance.comment,
            damaged_description=acceptance.damaged_description,
        )
        return result
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
