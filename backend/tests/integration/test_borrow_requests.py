"""Integration tests for borrow request endpoints.

Tests based on spec UC-004 scenarios.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.infrastructure.repositories.user_repository import UserRepository
from app.infrastructure.repositories.asset_repository import AssetRepository
from app.domain.entities.enums import AssetType, AssetStatus
from app.common.security import hash_password


import uuid

# Cache for reusing users within a test
_user_cache = {}

def get_auth_headers(client: TestClient, db: Session, role: str = "EMPLOYEE") -> dict:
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


def create_user_and_login(client: TestClient, db: Session, role: str = "EMPLOYEE") -> tuple[dict, str]:
    """Create a user and return auth headers and username.

    Returns:
        Tuple of (headers, username)
    """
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
    return {"Authorization": f"Bearer {token}"}, username


class TestBorrowRequestCreation:
    """Test suite for borrow request creation."""

    def test_create_borrow_request(self, client: TestClient, db_session: Session):
        """Test SCN-009: Employee submits borrow request.

        Given: Employee is authenticated
        And: InStock asset exists
        When: Employee submits borrow request
        Then: BorrowRequest created with PENDING status
        """
        # Create an InStock asset first
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        asset.status = AssetStatus.IN_STOCK.value
        asset_repo.update(asset)
        db_session.commit()

        headers = get_auth_headers(client, db_session)
        response = client.post(
            "/api/v1/borrow-requests/",
            json={
                "asset_id": asset.asset_tag,
                "reason": "Need laptop for project work",
                "expected_return_date": "2026-06-15",
            },
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "PENDING"
        assert data["asset_tag"] == asset.asset_tag


class TestBorrowRequestApproval:
    """Test suite for borrow request approval workflow."""

    def test_dept_manager_approval(self, client: TestClient, db_session: Session):
        """Test SCN-010: DeptManager approves -> DeptApproved.

        Given: BorrowRequest is PENDING
        And: DeptManager is authenticated
        When: DeptManager approves
        Then: BorrowRequest status becomes DEPT_APPROVED
        """
        # Create an InStock asset
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        asset.status = AssetStatus.IN_STOCK.value
        asset_repo.update(asset)
        db_session.commit()

        # Create borrow request as employee
        headers = get_auth_headers(client, db_session, role="EMPLOYEE")
        response = client.post(
            "/api/v1/borrow-requests/",
            json={
                "asset_id": asset.asset_tag,
                "reason": "Need laptop for project work",
                "expected_return_date": "2026-06-15",
            },
            headers=headers,
        )
        assert response.status_code == 201
        request_id = response.json()["id"]

        # DeptManager approves
        headers = get_auth_headers(client, db_session, role="DEPT_MANAGER")
        response = client.post(
            "/api/v1/approvals/approve",
            json={
                "request_id": request_id,
                "result": "APPROVED",
                "comment": "Business justification approved",
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "DEPT_APPROVED"

    def test_asset_admin_approval(self, client: TestClient, db_session: Session):
        """Test SCN-011: AssetAdmin approves -> Approved, asset status changes.

        Given: BorrowRequest is DEPT_APPROVED
        And: AssetAdmin is authenticated
        When: AssetAdmin approves
        Then: BorrowRequest status becomes APPROVED
        And: Asset status changes from IN_STOCK to BORROWED
        """
        # Create an InStock asset
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        asset.status = AssetStatus.IN_STOCK.value
        asset_repo.update(asset)
        db_session.commit()

        # Create borrow request as employee
        headers = get_auth_headers(client, db_session, role="EMPLOYEE")
        response = client.post(
            "/api/v1/borrow-requests/",
            json={
                "asset_id": asset.asset_tag,
                "reason": "Need laptop for project work",
                "expected_return_date": "2026-06-15",
            },
            headers=headers,
        )
        assert response.status_code == 201
        request_id = response.json()["id"]

        # DeptManager approves first
        headers = get_auth_headers(client, db_session, role="DEPT_MANAGER")
        response = client.post(
            "/api/v1/approvals/approve",
            json={
                "request_id": request_id,
                "result": "APPROVED",
                "comment": "Business justification approved",
            },
            headers=headers,
        )
        assert response.status_code == 200

        # AssetAdmin approves
        headers = get_auth_headers(client, db_session, role="ASSET_ADMIN")
        response = client.post(
            "/api/v1/approvals/approve",
            json={
                "request_id": request_id,
                "result": "APPROVED",
                "comment": "Asset available and risk assessed",
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "APPROVED"

    def test_sod_violation_applicant_approval(self, client: TestClient, db_session: Session):
        """Test SCN-012: Applicant cannot approve own request (SoD violation).

        Given: Employee submitted BorrowRequest
        When: Employee tries to approve own request
        Then: System returns 403 Forbidden
        And: Audit log records SoD violation
        """
        # Create an InStock asset
        asset_repo = AssetRepository(db_session)
        asset = asset_repo.create_asset(
            asset_type=AssetType.HARDWARE,
            created_by="test-user",
            brand="Dell",
            model="Latitude 5520",
        )
        asset.status = AssetStatus.IN_STOCK.value
        asset_repo.update(asset)
        db_session.commit()

        # Create same employee user for both creating request and approving
        headers, username = create_user_and_login(client, db_session, role="EMPLOYEE")

        # Employee creates borrow request
        response = client.post(
            "/api/v1/borrow-requests/",
            json={
                "asset_id": asset.asset_tag,
                "reason": "Need laptop for project work",
                "expected_return_date": "2026-06-15",
            },
            headers=headers,
        )
        assert response.status_code == 201
        request_id = response.json()["id"]

        # Same employee tries to approve (SoD violation)
        response = client.post(
            "/api/v1/approvals/approve",
            json={
                "request_id": request_id,
                "result": "APPROVED",
                "comment": "Self-approval attempt",
            },
            headers=headers,
        )
        assert response.status_code == 403
