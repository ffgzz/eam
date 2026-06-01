"""Asset repository for database operations."""
from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select, func, and_

from app.domain.entities.asset_orm import AssetORM
from app.domain.entities.enums import AssetStatus, AssetType
from app.infrastructure.repositories.base import BaseRepository


class AssetRepository(BaseRepository[AssetORM]):
    """Repository for Asset entities."""

    def __init__(self, db: Session):
        """Initialize AssetRepository.

        Args:
            db: Database session
        """
        super().__init__(AssetORM, db)

    def get_by_asset_tag(self, asset_tag: str) -> Optional[AssetORM]:
        """Get asset by asset tag.

        Args:
            asset_tag: Asset tag to search

        Returns:
            AssetORM or None if not found
        """
        stmt = select(AssetORM).where(AssetORM.asset_tag == asset_tag)
        result = self.db.execute(stmt)
        return result.scalar_one_or_none()

    def create_asset(
        self,
        asset_type: AssetType,
        created_by: str,
        brand: Optional[str] = None,
        model: Optional[str] = None,
        serial_number: Optional[str] = None,
        purchase_date=None,
        purchase_amount: Optional[float] = None,
        warranty_expiry=None,
        location: Optional[str] = None,
        description: Optional[str] = None,
        department_id: Optional[str] = None,
        responsible_id: Optional[str] = None,
    ) -> AssetORM:
        """Create a new asset.

        Args:
            asset_type: Asset type enum
            created_by: User ID of creator
            brand: Brand name
            model: Model name
            serial_number: Serial number
            purchase_date: Purchase date
            purchase_amount: Purchase amount
            warranty_expiry: Warranty expiry date
            location: Location
            description: Description
            department_id: Department ID
            responsible_id: Responsible user ID

        Returns:
            Created AssetORM
        """
        import uuid
        asset_tag = self._generate_asset_tag(asset_type)

        asset = AssetORM(
            id=str(uuid.uuid4()),
            asset_tag=asset_tag,
            asset_type=asset_type.value,
            status=AssetStatus.PLANNED.value,
            brand=brand,
            model=model,
            serial_number=serial_number,
            purchase_date=purchase_date,
            purchase_amount=purchase_amount,
            warranty_expiry=warranty_expiry,
            location=location,
            description=description,
            department_id=department_id,
            responsible_id=responsible_id,
            created_by=created_by,
        )
        return self.create(asset)

    def _generate_asset_tag(self, asset_type: AssetType) -> str:
        """Generate a unique asset tag.

        Args:
            asset_type: Asset type

        Returns:
            Unique asset tag
        """
        import uuid
        prefix_map = {
            AssetType.HARDWARE: "HW",
            AssetType.SOFTWARE: "SW",
            AssetType.CLOUD: "CL",
            AssetType.GENERAL: "GN",
        }
        prefix = prefix_map.get(asset_type, "XX")
        uuid_str = str(uuid.uuid4()).replace("-", "")[:8].upper()
        return f"{prefix}-{uuid_str}"

    def list_with_filters(
        self,
        asset_type: Optional[AssetType] = None,
        status: Optional[AssetStatus] = None,
        department_id: Optional[str] = None,
        responsible_id: Optional[str] = None,
        location: Optional[str] = None,
        keyword: Optional[str] = None,
        skip: int = 0,
        limit: int = 20,
    ) -> Tuple[List[AssetORM], int]:
        """List assets with filters and pagination.

        Args:
            asset_type: Filter by asset type
            status: Filter by status
            department_id: Filter by department
            responsible_id: Filter by responsible user
            location: Filter by location
            keyword: Keyword search
            skip: Number of records to skip
            limit: Maximum number of records

        Returns:
            Tuple of (list of assets, total count)
        """
        conditions = []
        if asset_type:
            conditions.append(AssetORM.asset_type == asset_type.value)
        if status:
            conditions.append(AssetORM.status == status.value)
        if department_id:
            conditions.append(AssetORM.department_id == department_id)
        if responsible_id:
            conditions.append(AssetORM.responsible_id == responsible_id)
        if location:
            conditions.append(AssetORM.location == location)
        if keyword:
            keyword_filter = f"%{keyword}%"
            conditions.append(
                (AssetORM.brand.ilike(keyword_filter)) |
                (AssetORM.model.ilike(keyword_filter)) |
                (AssetORM.serial_number.ilike(keyword_filter)) |
                (AssetORM.asset_tag.ilike(keyword_filter))
            )

        # Count total
        count_stmt = select(func.count(AssetORM.id))
        if conditions:
            count_stmt = count_stmt.where(and_(*conditions))
        total = self.db.execute(count_stmt).scalar() or 0

        # Get paginated results
        stmt = select(AssetORM)
        if conditions:
            stmt = stmt.where(and_(*conditions))
        stmt = stmt.offset(skip).limit(limit).order_by(AssetORM.created_at.desc())
        assets = list(self.db.execute(stmt).scalars().all())

        return assets, total

    def update_status(self, asset_tag: str, new_status: AssetStatus) -> Optional[AssetORM]:
        """Update asset status.

        Args:
            asset_tag: Asset tag
            new_status: New status

        Returns:
            Updated AssetORM or None
        """
        asset = self.get_by_asset_tag(asset_tag)
        if asset:
            asset.status = new_status.value
            return self.update(asset)
        return None
