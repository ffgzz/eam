"""Integration tests for asset endpoints.

Tests based on spec UC-002 and UC-003 scenarios.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.infrastructure.repositories.user_repository import UserRepository
from app.infrastructure.repositories.asset_repository import AssetRepository
from app.domain.entities.asset_orm import AssetORM
from app.common.security import hash_password
from app.domain.entities.enums import AssetType, AssetStatus


def get_auth_headers(client: TestClient, db: Session, role: str = "ASSET_ADMIN") -> dict:
    """Helper to get auth headers for testing."""
    user_repo = UserRepository(db)
    user_repo.create_with_password(
        username="testadmin",
        display_name="Test Admin",
        hashed_password=hash_password("password"),
        roles=[role],
    )
    login_response = client.post(
        "/api/v1/auth/login",
        json={"username": "testadmin", "password": "password"},
    )
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestAssetEndpoints:
    """Test suite for asset endpoints."""

    def test_list_assets_with_pagination(self, client: TestClient, db_session: Session):
        """Test SCN-005: Multi-condition query with pagination.

        Given: Multiple assets exist with different types, statuses, departments
        When: User queries with filters
        Then: Returns matching assets with pagination
        """
        headers = get_auth_headers(client, db_session)
        response = client.get(
            "/api/v1/assets/",
            params={
                "asset_type": "HARDWARE",
                "status": "IN_STOCK",
                "page": 1,
                "page_size": 20,
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert "page" in data

    def test_get_asset_detail(self, client: TestClient, db_session: Session):
        """Test SCN-006: View asset detail with lifecycle history.

        Given: Asset exists with history
        When: User views asset detail
        Then: Shows asset info, current status, and lifecycle timeline
        """
        # Create an asset first
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        db_session.commit()

        headers = get_auth_headers(client, db_session)
        response = client.get(f"/api/v1/assets/{asset.asset_tag}", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["asset_tag"] == asset.asset_tag
        assert data["brand"] == "Dell"


class TestAssetCreation:
    """Test suite for asset creation."""

    def test_create_asset_generates_unique_tag(self, client: TestClient, db_session: Session):
        """Test SCN-004: Create asset generates unique asset tag.

        Given: AssetAdmin is authenticated
        When: AssetAdmin creates new asset with details
        Then: System generates unique asset_tag
        And: Asset status is PLANNED
        And: Audit log is created
        """
        headers = get_auth_headers(client, db_session)
        response = client.post(
            "/api/v1/assets/",
            json={
                "asset_type": "HARDWARE",
                "brand": "Dell",
                "model": "Latitude 5520",
                "serial_number": "SN123456",
            },
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert "asset_tag" in data
        assert data["asset_tag"].startswith("HW-")
        assert data["status"] == "PLANNED"


class TestAssetStockIn:
    """Test suite for asset stock-in (入库)."""

    def test_stock_in_acceptance_pass(self, client: TestClient, db_session: Session):
        """Test SCN-007: Acceptance pass -> InStock.

        Given: Asset is in RECEIVED status
        When: AssetAdmin submits acceptance with 'pass'
        Then: Asset status becomes IN_STOCK
        And: Audit log is created
        """
        # Create an asset in RECEIVED status
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        asset.status = AssetStatus.RECEIVED.value
        asset_repo.update(asset)
        db_session.commit()

        headers = get_auth_headers(client, db_session)
        response = client.post(
            f"/api/v1/assets/{asset.asset_tag}/stock-in",
            json={
                "acceptance_result": "pass",
                "acceptance_comment": "All items verified",
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "IN_STOCK"

    def test_stock_in_acceptance_fail(self, client: TestClient, db_session: Session):
        """Test SCN-008: Acceptance fail -> remains RECEIVED.

        Given: Asset is in RECEIVED status
        When: AssetAdmin submits acceptance with 'fail'
        Then: Asset status remains RECEIVED
        And: System shows failure reason
        """
        # Create an asset in RECEIVED status
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        asset.status = AssetStatus.RECEIVED.value
        asset_repo.update(asset)
        db_session.commit()

        headers = get_auth_headers(client, db_session)
        response = client.post(
            f"/api/v1/assets/{asset.asset_tag}/stock-in",
            json={
                "acceptance_result": "fail",
                "acceptance_comment": "Missing components",
            },
            headers=headers,
        )
        assert response.status_code == 400
        # Asset should still be in RECEIVED status
        db_session.refresh(asset)
        assert asset.status == AssetStatus.RECEIVED.value
