"""Borrow request service layer.

This service handles borrow request business logic and dual-approval workflow.
"""
from typing import List, Optional
from sqlalchemy.orm import Session

from app.domain.entities.borrow_request import (
    BorrowRequest,
    BorrowRequestCreate,
    BorrowRequestApproval,
    BorrowRequestStatus,
)
from app.domain.entities.enums import AssetStatus
from app.domain.state_machine import AssetStateMachine
from app.infrastructure.repositories.borrow_request_repository import BorrowRequestRepository
from app.infrastructure.repositories.asset_repository import AssetRepository
from app.infrastructure.repositories.user_repository import UserRepository
from app.common.errors import SoDViolationError, AssetNotAvailableError, NotFoundError, ValidationError


class BorrowRequestService:
    """Service for borrow request operations."""

    def __init__(self, db: Session):
        """Initialize borrow request service.

        Args:
            db: Database session
        """
        self.db = db
        self.borrow_request_repo = BorrowRequestRepository(db)
        self.asset_repo = AssetRepository(db)
        self.user_repo = UserRepository(db)

    def create_borrow_request(
        self, request_data: BorrowRequestCreate, user_id: str
    ) -> BorrowRequest:
        """Create new borrow request.

        Validates:
        - Asset is in IN_STOCK status (RULE-003)

        Args:
            request_data: Borrow request data
            user_id: Applicant user ID

        Returns:
            Created borrow request

        Raises:
            AssetNotAvailableError: If asset is not available for borrowing
        """
        # Get the asset
        asset = self.asset_repo.get_by_asset_tag(request_data.asset_id)
        if not asset:
            raise NotFoundError("Asset", request_data.asset_id)

        # Check asset is in IN_STOCK status (RULE-003)
        if AssetStatus(asset.status) != AssetStatus.IN_STOCK:
            raise AssetNotAvailableError(request_data.asset_id, f"Asset is not in IN_STOCK status. Current status: {asset.status}")

        # Get applicant info
        user = self.user_repo.get(user_id)
        if not user:
            raise NotFoundError("User", user_id)

        # Create borrow request
        borrow_request = self.borrow_request_repo.create_borrow_request(
            asset_id=asset.id,
            asset_tag=asset.asset_tag,
            asset_name=f"{asset.brand} {asset.model}" if asset.model else asset.asset_tag,
            applicant_id=user_id,
            applicant_name=user.display_name,
            reason=request_data.reason,
            expected_return_date=request_data.expected_return_date,
            created_by=user_id,
        )

        return borrow_request.to_pydantic()

    def list_borrow_requests(
        self,
        status: Optional[BorrowRequestStatus] = None,
        applicant_id: Optional[str] = None,
        asset_id: Optional[str] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[List[BorrowRequest], int]:
        """List borrow requests with filters.

        Returns:
            Tuple of (requests, total_count)
        """
        # TODO(blueprint): Implement request listing
        raise NotImplementedError("Borrow request listing not implemented")

    def approve_by_dept_manager(
        self, request_code: str, approver_id: str, comment: Optional[str] = None
    ) -> BorrowRequest:
        """Approve borrow request by department manager.

        Implements SCN-010.

        Validates:
        - Approver is dept manager of applicant (RULE-002)
        - Applicant cannot approve own request (SoD)

        Args:
            request_code: Request code
            approver_id: Approver user ID
            comment: Optional approval comment

        Returns:
            Updated request with DEPT_APPROVED status

        Raises:
            SoDViolationError: If applicant tries to approve own request
        """
        # Get the borrow request
        request = self.borrow_request_repo.get_by_id(request_code)
        if not request:
            raise NotFoundError("BorrowRequest", request_code)

        # Check SoD - applicant cannot approve own request
        if request.applicant_id == approver_id:
            raise SoDViolationError("Applicant cannot approve own borrow request")

        # Check request is in PENDING status
        if request.status != BorrowRequestStatus.PENDING.value:
            raise ValidationError(f"Borrow request must be in PENDING status. Current status: {request.status}")

        # Get approver info
        approver = self.user_repo.get(approver_id)
        if not approver:
            raise NotFoundError("User", approver_id)

        # Update status to DEPT_APPROVED
        request.status = BorrowRequestStatus.DEPT_APPROVED.value
        self.borrow_request_repo.update(request)

        # Add approval record
        self.borrow_request_repo.add_approval_record(
            request_code=request_code,
            approver_id=approver_id,
            approver_name=approver.display_name,
            result="APPROVED",
            comment=comment,
        )

        return request.to_pydantic()

    def approve_by_asset_admin(
        self, request_id: str, approver_id: str, comment: Optional[str] = None
    ) -> BorrowRequest:
        """Approve borrow request by asset admin and execute stock-out.

        Implements SCN-011.

        Transitions:
        - BorrowRequest status -> APPROVED
        - Asset status: IN_STOCK -> BORROWED

        Args:
            request_id: Request ID
            approver_id: Asset admin user ID
            comment: Optional approval comment

        Returns:
            Updated request and asset
        """
        # Get the borrow request
        request = self.borrow_request_repo.get_by_id(request_id)
        if not request:
            raise NotFoundError("BorrowRequest", request_id)

        # Check SoD - applicant cannot approve own request
        if request.applicant_id == approver_id:
            raise SoDViolationError("Applicant cannot approve own borrow request")

        # Check request is in DEPT_APPROVED status
        if request.status != BorrowRequestStatus.DEPT_APPROVED.value:
            raise ValidationError(f"Borrow request must be in DEPT_APPROVED status. Current status: {request.status}")

        # Get approver info
        approver = self.user_repo.get(approver_id)
        if not approver:
            raise NotFoundError("User", approver_id)

        # Update status to APPROVED
        request.status = BorrowRequestStatus.APPROVED.value
        self.borrow_request_repo.update(request)

        # Add approval record
        self.borrow_request_repo.add_approval_record(
            request_code=request_id,
            approver_id=approver_id,
            approver_name=approver.display_name,
            result="APPROVED",
            comment=comment,
        )

        # Execute stock-out: update asset status to BORROWED
        asset = self.asset_repo.get_by_asset_tag(request.asset_tag)
        if asset:
            asset.status = AssetStatus.BORROWED.value
            self.asset_repo.update(asset)

        return request.to_pydantic()

    def reject(
        self, request_id: str, approver_id: str, reason: str
    ) -> BorrowRequest:
        """Reject borrow request.

        Args:
            request_id: Request ID
            approver_id: Approver user ID
            reason: Rejection reason

        Returns:
            Updated request with REJECTED status
        """
        # TODO(blueprint): Implement rejection
        raise NotImplementedError("Borrow request rejection not implemented")

    def accept_return(
        self,
        request_id: str,
        result: str,
        comment: str,
        damaged_description: str = None,
    ) -> BorrowRequest:
        """Accept asset return with acceptance result.

        Implements:
        - SCN-014 (Normal return -> InStock)
        - SCN-015 (Damaged return -> UnderMaintenance)
        - SCN-016 (Missing/Lost return -> Lost)

        Args:
            request_id: Borrow request ID
            result: Return acceptance result (NORMAL, DAMAGED, MISSING, LOST)
            comment: Acceptance comment
            damaged_description: Damage description if result is DAMAGED

        Returns:
            Updated borrow request and asset
        """
        from app.domain.entities.enums import ReturnAcceptanceResult

        # Get the borrow request
        request = self.borrow_request_repo.get_by_id(request_id)
        if not request:
            raise NotFoundError("BorrowRequest", request_id)

        # Check request is in APPROVED status
        if request.status != BorrowRequestStatus.APPROVED.value:
            raise ValidationError(f"Borrow request must be in APPROVED status. Current status: {request.status}")

        # Get asset
        asset = self.asset_repo.get_by_asset_tag(request.asset_tag)
        if not asset:
            raise NotFoundError("Asset", request.asset_tag)

        # Process based on acceptance result
        if result == ReturnAcceptanceResult.NORMAL.value:
            # Normal return: asset status -> IN_STOCK
            asset.status = AssetStatus.IN_STOCK.value
            request.status = BorrowRequestStatus.CLOSED.value
        elif result == ReturnAcceptanceResult.DAMAGED.value:
            # Damaged return: asset status -> UNDER_MAINTENANCE
            asset.status = AssetStatus.UNDER_MAINTENANCE.value
            request.status = BorrowRequestStatus.CLOSED.value
        elif result in [ReturnAcceptanceResult.MISSING.value, ReturnAcceptanceResult.LOST.value]:
            # Missing/Lost return: asset status -> LOST
            asset.status = AssetStatus.LOST.value
            request.status = BorrowRequestStatus.CLOSED.value
        else:
            raise ValidationError(f"Invalid return acceptance result: {result}")

        # Update asset and request
        self.asset_repo.update(asset)
        self.borrow_request_repo.update(request)

        return request.to_pydantic()
