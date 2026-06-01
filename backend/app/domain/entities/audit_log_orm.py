"""AuditLog ORM model for SQLAlchemy.

This module defines the SQLAlchemy ORM model for AuditLog entity.
"""
from datetime import datetime
from typing import Optional, Dict, Any
import uuid

from sqlalchemy import String, DateTime, JSON, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base, TimestampMixin


class AuditLogORM(Base, TimestampMixin):
    """SQLAlchemy ORM model for audit logs."""

    __tablename__ = "audit_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    operator_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    operator_name: Mapped[str] = mapped_column(String(100), nullable=False)
    object_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    object_id: Mapped[str] = mapped_column(String(36), nullable=False, index=True)
    action: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    before_data: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    after_data: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    ip: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow, index=True)

    def to_pydantic(self):
        """Convert to Pydantic model."""
        from app.domain.entities.audit_log import AuditLog
        return AuditLog(
            id=self.id,
            operator_id=self.operator_id,
            operator_name=self.operator_name,
            object_type=self.object_type,
            object_id=self.object_id,
            action=self.action,
            before_data=self.before_data,
            after_data=self.after_data,
            ip=self.ip,
            user_agent=self.user_agent,
            timestamp=self.timestamp,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )