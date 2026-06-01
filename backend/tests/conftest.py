"""Pytest configuration and fixtures."""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.infrastructure.database.base import Base
from app.infrastructure.database.session import get_db
from app.main import app
from app.infrastructure.repositories.user_repository import UserRepository
from app.common.security import hash_password

# Import all ORM models to register them with Base.metadata
from app.domain.entities.user_orm import UserORM  # noqa: F401
from app.domain.entities.asset_orm import AssetORM  # noqa: F401
from app.domain.entities.borrow_request_orm import BorrowRequestORM  # noqa: F401
from app.domain.entities.audit_log_orm import AuditLogORM  # noqa: F401


# Test database URL - use in-memory SQLite with shared cache
TEST_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,  # Use StaticPool for in-memory SQLite to share connection
    echo=False,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session() -> Session:
    """Create a fresh database session for each test.

    Yields:
        Database session
    """
    # Create tables
    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        # Drop all tables after test
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session: Session) -> TestClient:
    """Create a test client with database override.

    Args:
        db_session: Database session fixture

    Returns:
        FastAPI test client
    """
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def test_user(db_session: Session) -> dict:
    """Create a test user in the database.

    Args:
        db_session: Database session

    Returns:
        Dict with user info including plain password for login
    """
    user_repo = UserRepository(db_session)
    plain_password = "testpassword123"
    user = user_repo.create_with_password(
        username="testuser",
        display_name="Test User",
        hashed_password=hash_password(plain_password),
        department_id="dept-001",
        roles=["EMPLOYEE"],
    )
    return {
        "id": user.id,
        "username": user.username,
        "password": plain_password,
        "display_name": user.display_name,
    }


@pytest.fixture
def sample_user_data() -> dict:
    """Sample user data for testing.

    Returns:
        User creation data dict
    """
    return {
        "username": "newuser",
        "password": "newpassword123",
        "display_name": "New User",
        "department_id": "dept-001",
        "roles": ["EMPLOYEE"],
    }


@pytest.fixture
def sample_asset_data() -> dict:
    """Sample asset data for testing.

    Returns:
        Asset creation data dict
    """
    return {
        "asset_type": "HARDWARE",
        "brand": "Dell",
        "model": "Latitude 5520",
        "serial_number": "SN12345678",
        "purchase_date": "2024-01-15",
        "purchase_amount": 8000.00,
        "location": "Office A",
    }
