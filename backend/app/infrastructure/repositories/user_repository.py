"""User repository for database operations."""
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.domain.entities.user_orm import UserORM
from app.infrastructure.repositories.base import BaseRepository


class UserRepository(BaseRepository[UserORM]):
    """Repository for User entities."""

    def __init__(self, db: Session):
        """Initialize UserRepository.

        Args:
            db: Database session
        """
        super().__init__(UserORM, db)

    def get_by_username(self, username: str) -> Optional[UserORM]:
        """Get user by username.

        Args:
            username: Username to search

        Returns:
            UserORM or None if not found
        """
        stmt = select(UserORM).where(UserORM.username == username)
        result = self.db.execute(stmt)
        return result.scalar_one_or_none()

    def create_with_password(
        self,
        username: str,
        display_name: str,
        hashed_password: str,
        department_id: Optional[str] = None,
        roles: Optional[list[str]] = None,
    ) -> UserORM:
        """Create a new user with hashed password.

        Args:
            username: Username
            display_name: Display name
            hashed_password: Hashed password
            department_id: Optional department ID
            roles: Optional list of roles

        Returns:
            Created UserORM
        """
        import uuid
        user = UserORM(
            id=str(uuid.uuid4()),
            username=username,
            display_name=display_name,
            hashed_password=hashed_password,
            department_id=department_id,
        )
        if roles:
            user.set_roles(roles)
        return self.create(user)
