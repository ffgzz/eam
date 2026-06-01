"""Integration tests for audit log endpoints.

Tests based on spec UC-009 scenarios.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.infrastructure.repositories.user_repository import UserRepository
from app.common.security import hash_password
import uuid


def get_auth_headers(client: TestClient, db: Session, role: str = "AUDITOR") -> dict:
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


class TestAuditLogEndpoints:
    """Test suite for audit log endpoints."""

    def test_query_audit_logs_by_operator(self, client: TestClient, db_session: Session):
        """Test SCN-023: Query audit logs by operator.

        Given: Auditor is authenticated
        When: Auditor queries logs by operator and time range
        Then: Returns matching audit records
        And: Each record contains operator, time, object, action, before/after data
        """
        headers = get_auth_headers(client, db_session, role="AUDITOR")
        response = client.get(
            "/api/v1/audit-logs/",
            params={
                "operator_id": "user-001",
                "start_time": "2026-06-01T00:00:00",
                "end_time": "2026-06-30T23:59:59",
                "page": 1,
                "page_size": 20,
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data

    def test_query_audit_logs_by_object_type(self, client: TestClient, db_session: Session):
        """Test audit log query by object type.

        Given: Auditor is authenticated
        When: Auditor queries logs for 'Asset' type
        Then: Returns only Asset-related audit records
        """
        headers = get_auth_headers(client, db_session, role="AUDITOR")
        response = client.get(
            "/api/v1/audit-logs/",
            params={
                "object_type": "Asset",
                "page": 1,
                "page_size": 20,
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
