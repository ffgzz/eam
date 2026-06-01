"""Asset service for business logic."""
from typing import Optional, List, Tuple
from datetime import date

from sqlalchemy.orm import Session

from app.domain.entities.asset import Asset, AssetCreate, AssetListResponse
from app.domain.entities.asset_orm import AssetORM
from app.domain.entities.enums import AssetType, AssetStatus
from app.domain.state_machine import AssetStateMachine, InvalidStateTransitionError
from app.infrastructure.repositories.asset_repository import AssetRepository
from app.common.errors import NotFoundError, ValidationError


class AssetService:
    """Service for asset operations."""

    def __init__(self, db: Session):
        """Initialize AssetService.

        Args:
            db: Database session
        """
        self.db = db
        self.asset_repo = AssetRepository(db)

    def create_asset(self, asset_data: AssetCreate, created_by: str) -> Asset:
        """Create a new asset.

        Args:
            asset_data: Asset creation data
            created_by: User ID of creator

        Returns:
            Created Asset
        """
        asset_type = asset_data.asset_type
        asset = self.asset_repo.create_asset(
            asset_type=asset_type,
            created_by=created_by,
            brand=asset_data.brand,
            model=asset_data.model,
            serial_number=asset_data.serial_number,
            purchase_date=asset_data.purchase_date,
            purchase_amount=asset_data.purchase_amount,
            warranty_expiry=asset_data.warranty_expiry,
            location=asset_data.location,
            description=asset_data.description,
            department_id=asset_data.department_id,
            responsible_id=asset_data.responsible_id,
        )
        return asset.to_pydantic()

    def get_asset(self, asset_tag: str) -> Asset:
        """Get asset by tag.

        Args:
            asset_tag: Asset tag

        Returns:
            Asset

        Raises:
            NotFoundError: If asset not found
        """
        asset = self.asset_repo.get_by_asset_tag(asset_tag)
        if not asset:
            raise NotFoundError("Asset", asset_tag)
        return asset.to_pydantic()

    def list_assets(
        self,
        asset_type: Optional[AssetType] = None,
        status: Optional[AssetStatus] = None,
        department_id: Optional[str] = None,
        responsible_id: Optional[str] = None,
        location: Optional[str] = None,
        keyword: Optional[str] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> AssetListResponse:
        """List assets with filters and pagination.

        Args:
            asset_type: Filter by asset type
            status: Filter by status
            department_id: Filter by department
            responsible_id: Filter by responsible user
            location: Filter by location
            keyword: Keyword search
            page: Page number (1-indexed)
            page_size: Items per page

        Returns:
            AssetListResponse with items and pagination info
        """
        skip = (page - 1) * page_size
        assets, total = self.asset_repo.list_with_filters(
            asset_type=asset_type,
            status=status,
            department_id=department_id,
            responsible_id=responsible_id,
            location=location,
            keyword=keyword,
            skip=skip,
            limit=page_size,
        )
        total_pages = (total + page_size - 1) // page_size

        return AssetListResponse(
            items=[asset.to_pydantic() for asset in assets],
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        )

    def stock_in_asset(
        self,
        asset_tag: str,
        acceptance_result: str,
        acceptance_comment: Optional[str] = None,
        supplier: Optional[str] = None,
    ) -> Asset:
        """Stock in (入库) an asset after acceptance.

        Args:
            asset_tag: Asset tag
            acceptance_result: 'pass' or 'fail'
            acceptance_comment: Optional comment
            supplier: Optional supplier name

        Returns:
            Updated Asset

        Raises:
            NotFoundError: If asset not found
            ValidationError: If acceptance fails
        """
        asset = self.asset_repo.get_by_asset_tag(asset_tag)
        if not asset:
            raise NotFoundError("Asset", asset_tag)

        if acceptance_result == "pass":
            # Valid transition: RECEIVED -> IN_STOCK
            current_status = AssetStatus(asset.status)
            if current_status != AssetStatus.RECEIVED:
                raise ValidationError(
                    f"Asset must be in RECEIVED status for stock-in, current status: {current_status}"
                )
            new_status = AssetStatus.IN_STOCK
            asset.status = new_status.value
            asset = self.asset_repo.update(asset)
            return asset.to_pydantic()
        else:
            # Acceptance failed - keep in current status (RECEIVED) or return to supplier
            raise ValidationError("Asset acceptance failed, asset remains in RECEIVED status")
