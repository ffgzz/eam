"""Asset ORM model for SQLAlchemy.

This module defines the SQLAlchemy ORM model for Asset entity.
"""
from datetime import datetime, date
from typing import Optional
import uuid

from sqlalchemy import String, Float, Date, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base, TimestampMixin
from app.domain.entities.enums import AssetStatus, AssetType


class AssetORM(Base, TimestampMixin):
    """SQLAlchemy ORM model for assets."""

    __tablename__ = "assets"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    asset_tag: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    asset_type: Mapped[str] = mapped_column(String(20), nullable=False)  # AssetType enum as string
    status: Mapped[str] = mapped_column(String(20), nullable=False, default=AssetStatus.PLANNED.value)
    brand: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    model: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    serial_number: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    purchase_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    purchase_amount: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    warranty_expiry: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    location: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    department_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    responsible_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    created_by: Mapped[str] = mapped_column(String(36), nullable=False)

    def to_pydantic(self):
        """Convert to Pydantic model."""
        from app.domain.entities.asset import Asset
        return Asset(
            asset_tag=self.asset_tag,
            asset_type=AssetType(self.asset_type),
            status=AssetStatus(self.status),
            brand=self.brand,
            model=self.model,
            serial_number=self.serial_number,
            purchase_date=self.purchase_date,
            purchase_amount=self.purchase_amount,
            warranty_expiry=self.warranty_expiry,
            location=self.location,
            description=self.description,
            department_id=self.department_id,
            responsible_id=self.responsible_id,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
