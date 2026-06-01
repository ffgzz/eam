"""Department entity definitions.

This module defines the Department entity based on spec.ir.yaml ENT-002.
"""
from typing import Optional
from pydantic import BaseModel, Field


class DepartmentBase(BaseModel):
    """Base department model."""

    name: str = Field(..., min_length=1, max_length=100, description="部门名称")


class DepartmentCreate(DepartmentBase):
    """Department creation model."""
    parent_id: Optional[str] = Field(None, description="父部门ID")


class Department(DepartmentBase):
    """Department model for API responses."""
    id: str = Field(..., description="部门唯一标识")
    parent_id: Optional[str] = Field(None, description="父部门ID")

    class Config:
        from_attributes = True
