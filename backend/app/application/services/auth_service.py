"""Authentication service."""
from datetime import timedelta
from typing import Optional

from sqlalchemy.orm import Session

from app.domain.entities.user import User, UserInDB, Token
from app.domain.entities.user_orm import UserORM
from app.infrastructure.repositories.user_repository import UserRepository
from app.common.security import (
    verify_password,
    hash_password,
    create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES,
)
from app.common.errors import UnauthorizedError


class AuthService:
    """Service for authentication operations."""

    def __init__(self, db: Session):
        """Initialize AuthService.

        Args:
            db: Database session
        """
        self.db = db
        self.user_repo = UserRepository(db)

    def authenticate_user(self, username: str, password: str) -> UserORM:
        """Authenticate user with username and password.

        Args:
            username: Username
            password: Plain text password

        Returns:
            Authenticated UserORM

        Raises:
            UnauthorizedError: If credentials are invalid
        """
        user = self.user_repo.get_by_username(username)
        if not user:
            raise UnauthorizedError("Invalid username or password")
        if not verify_password(password, user.hashed_password):
            raise UnauthorizedError("Invalid username or password")
        return user

    def create_token_for_user(self, user: UserORM) -> Token:
        """Create JWT token for authenticated user.

        Args:
            user: Authenticated user ORM

        Returns:
            Token with JWT and user info
        """
        access_token = create_access_token(
            data={"sub": user.id, "username": user.username},
            expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        )
        return Token(
            access_token=access_token,
            token_type="bearer",
            expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            user=User(
                id=user.id,
                username=user.username,
                display_name=user.display_name,
                department_id=user.department_id,
                岗位=user.岗位 if hasattr(user, '岗位') else None,
                is_active=user.is_active,
                roles=user.get_roles(),
                created_at=user.created_at,
                updated_at=user.updated_at,
            ),
        )

    def register_user(
        self,
        username: str,
        password: str,
        display_name: str,
        department_id: Optional[str] = None,
        roles: Optional[list[str]] = None,
    ) -> UserORM:
        """Register a new user.

        Args:
            username: Username
            password: Plain text password
            display_name: Display name
            department_id: Optional department ID
            roles: Optional list of roles

        Returns:
            Created UserORM
        """
        hashed = hash_password(password)
        return self.user_repo.create_with_password(
            username=username,
            display_name=display_name,
            hashed_password=hashed,
            department_id=department_id,
            roles=roles,
        )
