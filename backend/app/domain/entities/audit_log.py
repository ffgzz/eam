"""AuditLog entity definitions.

This module defines the AuditLog entity based on spec.ir.yaml ENT-009.
"""
from datetime import datetime
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class AuditLogBase(BaseModel):
    """Base audit log model."""

    operator_id: str = Field(..., description="操作人ID")
    operator_name: str = Field(..., description="操作人姓名")
    object_type: str = Field(..., description="对象类型")
    object_id: str = Field(..., description="对象ID")
    action: str = Field(..., description="动作")
    ip: Optional[str] = Field(None, description="IP地址")
    user_agent: Optional[str] = Field(None, description="用户代理")


class AuditLogCreate(AuditLogBase):
    """Audit log creation model."""
    before_data: Optional[Dict[str, Any]] = Field(None, description="变更前数据")
    after_data: Optional[Dict[str, Any]] = Field(None, description="变更后数据")


class AuditLog(AuditLogBase):
    """Audit log model for API responses."""
    id: str = Field(..., description="日志唯一标识")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    before_data: Optional[Dict[str, Any]] = None
    after_data: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True


class AuditLogQuery(BaseModel):
    """Audit log query parameters."""
    operator_id: Optional[str] = None
    object_type: Optional[str] = None
    object_id: Optional[str] = None
    action: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)


class AuditLogListResponse(BaseModel):
    """Audit log list response with pagination."""
    items: list[AuditLog]
    total: int
    page: int
    page_size: int
    total_pages: int
