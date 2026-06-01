"""Asset entity definitions.

This module defines the Asset entity based on spec.ir.yaml ENT-003.
"""
from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, Field
from app.domain.entities.enums import AssetStatus, AssetType


class AssetBase(BaseModel):
    """Base asset model with common fields."""

    asset_type: AssetType = Field(..., description="资产类型")
    brand: Optional[str] = Field(None, max_length=100, description="品牌")
    model: Optional[str] = Field(None, max_length=100, description="型号")
    serial_number: Optional[str] = Field(None, max_length=100, description="序列号")
    purchase_date: Optional[date] = Field(None, description="采购日期")
    purchase_amount: Optional[float] = Field(None, ge=0, description="采购金额")
    warranty_expiry: Optional[date] = Field(None, description="保修到期日")
    location: Optional[str] = Field(None, max_length=200, description="所在地点")
    description: Optional[str] = Field(None, description="资产描述")


class AssetCreate(AssetBase):
    """Asset creation model."""
    department_id: Optional[str] = Field(None, description="所属部门ID")
    responsible_id: Optional[str] = Field(None, description="责任人用户ID")


class AssetUpdate(BaseModel):
    """Asset update model."""
    brand: Optional[str] = Field(None, max_length=100)
    model: Optional[str] = Field(None, max_length=100)
    serial_number: Optional[str] = Field(None, max_length=100)
    location: Optional[str] = Field(None, max_length=200)
    department_id: Optional[str] = None
    responsible_id: Optional[str] = None
    description: Optional[str] = None


class Asset(AssetBase):
    """Asset model for API responses."""
    asset_tag: str = Field(..., description="资产编号（组织内唯一）")
    status: AssetStatus = Field(AssetStatus.PLANNED, description="资产状态")
    department_id: Optional[str] = Field(None, description="所属部门ID")
    responsible_id: Optional[str] = Field(None, description="责任人用户ID")
    responsible_name: Optional[str] = Field(None, description="责任人姓名")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AssetInDB(Asset):
    """Asset model stored in database."""
    created_by: str = Field(..., description="创建人ID")


class AssetStockIn(BaseModel):
    """Asset stock-in (入库) model."""
    acceptance_result: str = Field(..., description="验收结果：pass/fail")
    acceptance_comment: Optional[str] = Field(None, description="验收说明")
    supplier: Optional[str] = Field(None, max_length=200, description="供应商")


class AssetListQuery(BaseModel):
    """Asset list query parameters."""
    asset_type: Optional[AssetType] = None
    status: Optional[AssetStatus] = None
    department_id: Optional[str] = None
    responsible_id: Optional[str] = None
    location: Optional[str] = None
    keyword: Optional[str] = Field(None, description="关键词搜索")
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)


class AssetListResponse(BaseModel):
    """Asset list response with pagination."""
    items: list[Asset]
    total: int
    page: int
    page_size: int
    total_pages: int
