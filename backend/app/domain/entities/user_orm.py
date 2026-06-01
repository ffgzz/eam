"""User ORM model for SQLAlchemy.

This module defines the SQLAlchemy ORM model for User entity.
"""
from datetime import datetime
from typing import List, Optional

from sqlalchemy import String, Boolean, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base, TimestampMixin


class UserORM(Base, TimestampMixin):
    """SQLAlchemy ORM model for users."""

    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(__import__("uuid").uuid4()))
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    display_name: Mapped[str] = mapped_column(String(100), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    department_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    岗位: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    roles: Mapped[str] = mapped_column(Text, default="[]")  # JSON serialized list

    def get_roles(self) -> List[str]:
        """Get roles as list."""
        import json
        if not self.roles:
            return []
        return json.loads(self.roles)

    def set_roles(self, roles: List[str]) -> None:
        """Set roles from list."""
        import json
        self.roles = json.dumps(roles)

    def to_pydantic(self):
        """Convert to Pydantic model."""
        from app.domain.entities.user import User, UserInDB
        return UserInDB(
            id=self.id,
            username=self.username,
            display_name=self.display_name,
            department_id=self.department_id,
            岗位=self.岗位,
            is_active=self.is_active,
            roles=self.get_roles(),
            hashed_password=self.hashed_password,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
