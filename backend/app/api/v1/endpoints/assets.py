"""Asset management endpoints.

This module implements asset CRUD and stock-in operations based on UC-002 and UC-003.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id
from app.domain.entities.asset import (
    Asset,
    AssetCreate,
    AssetUpdate,
    AssetStockIn,
    AssetListResponse,
    AssetType,
    AssetStatus,
)
from app.application.services.asset_service import AssetService
from app.common.errors import NotFoundError, ValidationError

router = APIRouter()


@router.get("/", response_model=AssetListResponse)
async def list_assets(
    asset_type: Optional[AssetType] = None,
    status: Optional[AssetStatus] = None,
    department_id: Optional[str] = None,
    responsible_id: Optional[str] = None,
    location: Optional[str] = None,
    keyword: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> AssetListResponse:
    """List assets with filtering and pagination.

    Implements SCN-005 (multi-condition query).

    Args:
        asset_type: Filter by asset type
        status: Filter by asset status
        department_id: Filter by department
        responsible_id: Filter by responsible user
        location: Filter by location
        keyword: Keyword search
        page: Page number
        page_size: Items per page
        db: Database session
        current_user: Current authenticated user

    Returns:
        Paginated list of assets
    """
    asset_service = AssetService(db)
    return asset_service.list_assets(
        asset_type=asset_type,
        status=status,
        department_id=department_id,
        responsible_id=responsible_id,
        location=location,
        keyword=keyword,
        page=page,
        page_size=page_size,
    )


@router.get("/{asset_tag}", response_model=Asset)
async def get_asset(
    asset_tag: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> Asset:
    """Get asset by ID.

    Implements SCN-006 (view asset detail and lifecycle history).

    Args:
        asset_tag: Asset ID (asset_tag)
        db: Database session
        current_user: Current authenticated user

    Returns:
        Asset details with lifecycle history
    """
    asset_service = AssetService(db)
    try:
        return asset_service.get_asset(asset_tag)
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/", response_model=Asset, status_code=status.HTTP_201_CREATED)
async def create_asset(
    asset_data: AssetCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN"])),
) -> Asset:
    """Create new asset.

    Implements SCN-004 (create asset with unique asset tag).

    Args:
        asset_data: Asset creation data
        db: Database session
        current_user: Current authenticated user (must be AssetAdmin)

    Returns:
        Created asset with generated asset_tag
    """
    asset_service = AssetService(db)
    user_id = current_user.get("id", "unknown")
    return asset_service.create_asset(asset_data, created_by=user_id)


@router.put("/{asset_tag}", response_model=Asset)
async def update_asset(
    asset_tag: str,
    asset_data: AssetUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN"])),
) -> Asset:
    """Update asset.

    Args:
        asset_tag: Asset ID to update
        asset_data: Update data
        db: Database session
        current_user: Current authenticated user (must be AssetAdmin)

    Returns:
        Updated asset
    """
    # TODO: Implement update
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Asset update not implemented"
    )


@router.post("/{asset_tag}/stock-in", response_model=Asset)
async def stock_in_asset(
    asset_tag: str,
    stock_in_data: AssetStockIn,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN"])),
) -> Asset:
    """Stock in (入库) asset after acceptance.

    Implements SCN-007 (acceptance pass -> InStock) and SCN-008 (acceptance fail).

    Args:
        asset_tag: Asset ID
        stock_in_data: Stock-in data with acceptance result
        db: Database session
        current_user: Current authenticated user (must be AssetAdmin)

    Returns:
        Updated asset with new status
    """
    asset_service = AssetService(db)
    try:
        return asset_service.stock_in_asset(
            asset_tag=asset_tag,
            acceptance_result=stock_in_data.acceptance_result,
            acceptance_comment=stock_in_data.acceptance_comment,
            supplier=stock_in_data.supplier,
        )
    except NotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/export")
async def export_assets(
    asset_type: Optional[AssetType] = None,
    status: Optional[AssetStatus] = None,
    department_id: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["ASSET_ADMIN", "AUDITOR"])),
) -> dict:
    """Export assets to Excel.

    Args:
        asset_type: Filter by asset type
        status: Filter by status
        department_id: Filter by department
        db: Database session
        current_user: Current authenticated user

    Returns:
        Download URL or file content
    """
    # TODO: Implement export
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Asset export not implemented"
    )
