"""Integration tests for authentication endpoints.

Tests based on spec UC-001 scenarios.
"""
import pytest
from fastapi.testclient import TestClient


class TestAuthEndpoints:
    """Test suite for authentication endpoints."""

    def test_login_success(self, client: TestClient, test_user: dict):
        """Test SCN-001: Valid login returns token.

        Given: User exists in system
        When: User submits valid credentials
        Then: System returns JWT token
        """
        response = client.post(
            "/api/v1/auth/login",
            json={
                "username": test_user["username"],
                "password": test_user["password"],
            },
        )
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "user" in data
        assert data["user"]["username"] == test_user["username"]

    def test_login_invalid_credentials(self, client: TestClient, test_user: dict):
        """Test SCN-002: Invalid credentials returns 401.

        Given: User exists in system
        When: User submits wrong password
        Then: System returns 401 Unauthorized
        """
        response = client.post(
            "/api/v1/auth/login",
            json={
                "username": test_user["username"],
                "password": "wrongpassword",
            },
        )
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"

    def test_login_nonexistent_user(self, client: TestClient, test_user: dict):
        """Test login with non-existent user returns 401.

        When: User submits credentials for non-existent user
        Then: System returns 401 Unauthorized
        """
        response = client.post(
            "/api/v1/auth/login",
            json={
                "username": "nonexistent",
                "password": "somepassword",
            },
        )
        assert response.status_code == 401

    def test_logout(self, client: TestClient):
        """Test logout endpoint.

        When: User calls logout
        Then: Session is invalidated
        """
        response = client.post("/api/v1/auth/logout")
        assert response.status_code == 200
        assert response.json()["message"] == "Logged out successfully"


class TestRBACAuthorization:
    """Test suite for RBAC authorization."""

    def test_auditor_cannot_create_asset(self, client: TestClient, db_session):
        """Test SCN-003: Auditor with read-only role cannot create assets.

        Given: Auditor is authenticated
        When: Auditor attempts to create an asset
        Then: System returns 403 Forbidden
        """
        # Create an auditor user in the test database
        from app.infrastructure.repositories.user_repository import UserRepository
        from app.common.security import hash_password

        user_repo = UserRepository(db_session)
        user_repo.create_with_password(
            username="auditor",
            display_name="Auditor User",
            hashed_password=hash_password("password"),
            roles=["AUDITOR"],
        )

        # Login as auditor
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "auditor", "password": "password"},
        )
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]

        # Attempt to create asset without proper role
        response = client.post(
            "/api/v1/assets/",
            json={
                "asset_type": "HARDWARE",
                "brand": "Test",
                "model": "Model X",
            },
            headers={"Authorization": f"Bearer {token}"},
        )
        # Should be forbidden for auditor role (no ASSET_ADMIN role)
        assert response.status_code == 403, f"Expected 403, got {response.status_code}"
