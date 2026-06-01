"""User entity definitions.

This module defines the User entity based on spec.ir.yaml ENT-001.
"""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class UserBase(BaseModel):
    """Base user model with common fields."""

    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    display_name: str = Field(..., min_length=1, max_length=100, description="显示名称")
    department_id: Optional[str] = Field(None, description="部门ID")
    岗位: Optional[str] = Field(None, max_length=50, description="岗位")
    is_active: bool = Field(True, description="是否激活")


class UserCreate(UserBase):
    """User creation model."""
    password: str = Field(..., min_length=6, description="密码")


class UserUpdate(BaseModel):
    """User update model."""
    display_name: Optional[str] = Field(None, max_length=100)
    department_id: Optional[str] = None
    岗位: Optional[str] = Field(None, max_length=50)
    is_active: Optional[bool] = None


class User(UserBase):
    """User model for API responses."""
    id: str = Field(..., description="用户唯一标识")
    roles: List[str] = Field(default_factory=list, description="角色列表")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UserInDB(User):
    """User model stored in database with hashed password."""
    hashed_password: str = Field(..., description="加密后的密码")


class UserLogin(BaseModel):
    """User login credentials."""
    username: str = Field(..., description="用户名")
    password: str = Field(..., description="密码")


class Token(BaseModel):
    """JWT token response."""
    access_token: str
    token_type: str = "bearer"
    expires_in: int = 3600
    user: User


class TokenPayload(BaseModel):
    """JWT token payload."""
    sub: str  # user id
    exp: datetime
