"""BorrowRequest repository for database operations."""
from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, func
import uuid

from app.domain.entities.borrow_request_orm import BorrowRequestORM
from app.domain.entities.enums import BorrowRequestStatus, AssetStatus
from app.infrastructure.repositories.base import BaseRepository


class BorrowRequestRepository(BaseRepository[BorrowRequestORM]):
    """Repository for BorrowRequest entities."""

    def __init__(self, db: Session):
        """Initialize BorrowRequestRepository.

        Args:
            db: Database session
        """
        super().__init__(BorrowRequestORM, db)

    def get_by_request_code(self, request_code: str) -> Optional[BorrowRequestORM]:
        """Get borrow request by request code.

        Args:
            request_code: Request code to search

        Returns:
            BorrowRequestORM or None if not found
        """
        stmt = select(BorrowRequestORM).where(BorrowRequestORM.request_code == request_code)
        result = self.db.execute(stmt)
        return result.scalar_one_or_none()

    def get_by_id(self, request_id: str) -> Optional[BorrowRequestORM]:
        """Get borrow request by ID.

        Args:
            request_id: Request ID to search

        Returns:
            BorrowRequestORM or None if not found
        """
        return self.db.get(BorrowRequestORM, request_id)

    def create_borrow_request(
        self,
        asset_id: str,
        asset_tag: str,
        asset_name: str,
        applicant_id: str,
        applicant_name: str,
        reason: str,
        expected_return_date,
        created_by: str,
    ) -> BorrowRequestORM:
        """Create a new borrow request.

        Args:
            asset_id: Asset ID
            asset_tag: Asset tag
            asset_name: Asset name
            applicant_id: Applicant user ID
            applicant_name: Applicant display name
            reason: Borrow reason
            expected_return_date: Expected return date
            created_by: Creator user ID

        Returns:
            Created BorrowRequestORM
        """
        import uuid as uuid_module
        request_code = f"BR-{uuid_module.uuid4().hex[:8].upper()}"

        borrow_request = BorrowRequestORM(
            id=str(uuid_module.uuid4()),
            request_code=request_code,
            applicant_id=applicant_id,
            applicant_name=applicant_name,
            asset_id=asset_id,
            asset_tag=asset_tag,
            asset_name=asset_name,
            reason=reason,
            expected_return_date=expected_return_date,
            status=BorrowRequestStatus.PENDING.value,
            approval_history=[],
            created_by=created_by,
        )
        return self.create(borrow_request)

    def list_with_filters(
        self,
        status: Optional[BorrowRequestStatus] = None,
        applicant_id: Optional[str] = None,
        asset_id: Optional[str] = None,
        skip: int = 0,
        limit: int = 20,
    ) -> Tuple[List[BorrowRequestORM], int]:
        """List borrow requests with filters and pagination.

        Args:
            status: Filter by status
            applicant_id: Filter by applicant
            asset_id: Filter by asset
            skip: Number of records to skip
            limit: Maximum number of records

        Returns:
            Tuple of (list of borrow requests, total count)
        """
        conditions = []
        if status:
            conditions.append(BorrowRequestORM.status == status.value)
        if applicant_id:
            conditions.append(BorrowRequestORM.applicant_id == applicant_id)
        if asset_id:
            conditions.append(BorrowRequestORM.asset_id == asset_id)

        # Count total
        count_stmt = select(func.count(BorrowRequestORM.id))
        if conditions:
            count_stmt = count_stmt.where(and_(*conditions))
        total = self.db.execute(count_stmt).scalar() or 0

        # Get paginated results
        stmt = select(BorrowRequestORM)
        if conditions:
            stmt = stmt.where(and_(*conditions))
        stmt = stmt.offset(skip).limit(limit).order_by(BorrowRequestORM.created_at.desc())
        requests = list(self.db.execute(stmt).scalars().all())

        return requests, total

    def update_status(self, request_code: str, new_status: BorrowRequestStatus) -> Optional[BorrowRequestORM]:
        """Update borrow request status.

        Args:
            request_code: Request code
            new_status: New status

        Returns:
            Updated BorrowRequestORM or None
        """
        request = self.get_by_request_code(request_code)
        if request:
            request.status = new_status.value
            return self.update(request)
        return None

    def add_approval_record(
        self, request_code: str, approver_id: str, approver_name: str, result: str, comment: Optional[str] = None
    ) -> Optional[BorrowRequestORM]:
        """Add approval record to borrow request.

        Args:
            request_code: Request code
            approver_id: Approver user ID
            approver_name: Approver display name
            result: Approval result
            comment: Optional comment

        Returns:
            Updated BorrowRequestORM or None
        """
        from datetime import datetime
        request = self.get_by_request_code(request_code)
        if request:
            history = request.approval_history or []
            history.append({
                "approver_id": approver_id,
                "approver_name": approver_name,
                "result": result,
                "comment": comment,
                "timestamp": datetime.utcnow().isoformat(),
            })
            request.approval_history = history
            return self.update(request)
        return None