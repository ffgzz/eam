"""BorrowRequest entity definitions.

This module defines the BorrowRequest entity based on spec.ir.yaml ENT-004.
"""
from datetime import datetime, date
from typing import List, Optional
from pydantic import BaseModel, Field
from app.domain.entities.enums import BorrowRequestStatus


class BorrowRequestBase(BaseModel):
    """Base borrow request model."""

    reason: str = Field(..., min_length=1, description="借用原因")
    expected_return_date: date = Field(..., description="预计归还时间")


class BorrowRequestCreate(BorrowRequestBase):
    """Borrow request creation model."""
    asset_id: str = Field(..., description="资产ID")


class BorrowRequestUpdate(BaseModel):
    """Borrow request update model."""
    reason: Optional[str] = Field(None, min_length=1)
    expected_return_date: Optional[date] = None


class ApprovalInfo(BaseModel):
    """Approval information in borrow request."""
    approver_id: str
    approver_name: str
    result: str
    comment: Optional[str] = None
    timestamp: datetime


class BorrowRequest(BorrowRequestBase):
    """Borrow request model for API responses."""
    id: str = Field(..., description="申请唯一标识")
    applicant_id: str = Field(..., description="申请人用户ID")
    applicant_name: str = Field(..., description="申请人姓名")
    asset_id: str = Field(..., description="资产ID")
    asset_tag: str = Field(..., description="资产编号")
    asset_name: str = Field(..., description="资产名称")
    status: BorrowRequestStatus = Field(BorrowRequestStatus.PENDING)
    approval_history: List[ApprovalInfo] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class BorrowRequestInDB(BorrowRequest):
    """Borrow request model stored in database."""
    pass


class BorrowRequestQuery(BaseModel):
    """Borrow request query parameters."""
    status: Optional[BorrowRequestStatus] = None
    applicant_id: Optional[str] = None
    asset_id: Optional[str] = None
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)


class BorrowRequestListResponse(BaseModel):
    """Borrow request list response with pagination."""
    items: list[BorrowRequest]
    total: int
    page: int
    page_size: int
    total_pages: int


class BorrowRequestApproval(BaseModel):
    """Borrow request approval model."""
    request_id: str = Field(..., description="申请ID")
    result: str = Field(..., description="审批结果：Approved/Rejected")
    comment: Optional[str] = Field(None, description="审批意见")
