"""ApprovalRecord entity definitions.

This module defines the ApprovalRecord entity based on spec.ir.yaml ENT-005.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ApprovalRecordBase(BaseModel):
    """Base approval record model."""

    request_id: str = Field(..., description="关联申请ID")
    approver_id: str = Field(..., description="审批人用户ID")
    approver_name: str = Field(..., description="审批人姓名")
    result: str = Field(..., description="审批结果：Approved/Rejected")
    comment: Optional[str] = Field(None, description="审批意见")


class ApprovalRecordCreate(ApprovalRecordBase):
    """Approval record creation model."""
    pass


class ApprovalRecord(ApprovalRecordBase):
    """Approval record model for API responses."""
    id: str = Field(..., description="审批记录唯一标识")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        from_attributes = True
