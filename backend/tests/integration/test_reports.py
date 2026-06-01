"""Integration tests for report endpoints.

Tests based on spec UC-007 scenarios.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.infrastructure.repositories.user_repository import UserRepository
from app.common.security import hash_password
import uuid


def get_auth_headers(client: TestClient, db: Session, role: str = "ASSET_ADMIN") -> dict:
    """Helper to get auth headers for testing."""
    user_repo = UserRepository(db)
    unique_id = str(uuid.uuid4())[:8]
    username = f"testuser_{role.lower()}_{unique_id}"
    user_repo.create_with_password(
        username=username,
        display_name=f"Test {role}",
        hashed_password=hash_password("password"),
        roles=[role],
    )
    login_response = client.post(
        "/api/v1/auth/login",
        json={"username": username, "password": "password"},
    )
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestReportEndpoints:
    """Test suite for report endpoints."""

    def test_dashboard_statistics(self, client: TestClient, db_session: Session):
        """Test SCN-024: Dashboard statistics.

        Given: User is authenticated
        When: User requests dashboard statistics
        Then: Returns asset counts by status and type
        """
        headers = get_auth_headers(client, db_session, role="ASSET_ADMIN")
        response = client.get(
            "/api/v1/reports/dashboard",
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "total_assets" in data
        assert "status_distribution" in data
        assert "in_stock_count" in data
        assert "borrowed_count" in data
