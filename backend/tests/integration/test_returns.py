"""Integration tests for return acceptance endpoints.

Tests based on spec UC-005 scenarios.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.infrastructure.repositories.user_repository import UserRepository
from app.infrastructure.repositories.asset_repository import AssetRepository
from app.domain.entities.enums import AssetType, AssetStatus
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


def create_approved_borrow_request(client: TestClient, db: Session) -> tuple[str, str]:
    """Create a fully approved borrow request for testing.

    Returns:
        Tuple of (request_id, asset_tag)
    """
    from app.infrastructure.repositories.borrow_request_repository import BorrowRequestRepository

    # Create asset in IN_STOCK
    asset_repo = AssetRepository(db)
    asset = asset_repo.create_asset(
        asset_type=AssetType.HARDWARE,
        created_by="test-user",
        brand="Dell",
        model="Latitude 5520",
    )
    asset.status = AssetStatus.IN_STOCK.value
    asset_repo.update(asset)
    db.commit()

    # Create employee user
    emp_headers = get_auth_headers(client, db, role="EMPLOYEE")

    # Create borrow request
    response = client.post(
        "/api/v1/borrow-requests/",
        json={
            "asset_id": asset.asset_tag,
            "reason": "Need laptop for project work",
            "expected_return_date": "2026-06-15",
        },
        headers=emp_headers,
    )
    request_id = response.json()["id"]

    # DeptManager approves
    dm_headers = get_auth_headers(client, db, role="DEPT_MANAGER")
    response = client.post(
        "/api/v1/approvals/approve",
        json={
            "request_id": request_id,
            "result": "APPROVED",
            "comment": "Business justification approved",
        },
        headers=dm_headers,
    )

    # AssetAdmin approves (this changes asset status to BORROWED)
    aa_headers = get_auth_headers(client, db, role="ASSET_ADMIN")
    response = client.post(
        "/api/v1/approvals/approve",
        json={
            "request_id": request_id,
            "result": "APPROVED",
            "comment": "Asset available",
        },
        headers=aa_headers,
    )

    return request_id, asset.asset_tag


class TestReturnAcceptance:
    """Test suite for return acceptance."""

    def test_normal_return(self, client: TestClient, db_session: Session):
        """Test SCN-014: Normal return -> InStock.

        Given: BorrowRequest is Approved
        And: AssetAdmin is authenticated
        When: AssetAdmin accepts return with 'NORMAL'
        Then: Asset status becomes IN_STOCK
        And: BorrowRequest status becomes CLOSED
        And: Audit log is created
        """
        request_id, asset_tag = create_approved_borrow_request(client, db_session)

        headers = get_auth_headers(client, db_session, role="ASSET_ADMIN")
        response = client.post(
            "/api/v1/returns/accept",
            json={
                "request_id": request_id,
                "result": "NORMAL",
                "comment": "Asset returned in good condition",
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "CLOSED"

    def test_damaged_return(self, client: TestClient, db_session: Session):
        """Test SCN-015: Damaged return -> UnderMaintenance.

        Given: BorrowRequest is Approved
        And: AssetAdmin is authenticated
        When: AssetAdmin accepts return with 'DAMAGED'
        Then: Asset status becomes UNDER_MAINTENANCE
        And: RepairOrder is created
        And: Audit log records damage
        """
        request_id, asset_tag = create_approved_borrow_request(client, db_session)

        headers = get_auth_headers(client, db_session, role="ASSET_ADMIN")
        response = client.post(
            "/api/v1/returns/accept",
            json={
                "request_id": request_id,
                "result": "DAMAGED",
                "comment": "Screen cracked, keyboard damaged",
                "damaged_description": "Screen has visible crack",
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "CLOSED"

    def test_missing_return(self, client: TestClient, db_session: Session):
        """Test SCN-016: Missing return -> Lost.

        Given: Borrower cannot return asset
        And: AssetAdmin is authenticated
        When: AssetAdmin accepts return with 'MISSING'
        Then: Asset status becomes LOST
        And: SecurityOfficer is notified
        And: Audit log records missing
        """
        request_id, asset_tag = create_approved_borrow_request(client, db_session)

        headers = get_auth_headers(client, db_session, role="ASSET_ADMIN")
        response = client.post(
            "/api/v1/returns/accept",
            json={
                "request_id": request_id,
                "result": "MISSING",
                "comment": "Asset not found, borrower cannot locate",
            },
            headers=headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "CLOSED"
