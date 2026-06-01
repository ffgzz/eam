"""FastAPI dependency injection.

This module provides shared dependencies for API endpoints including
authentication, authorization, and database sessions.
"""
from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.user_repository import UserRepository
from app.common.security import decode_access_token
from app.common.errors import UnauthorizedError, ForbiddenError

security = HTTPBearer()


async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> str:
    """Get current authenticated user's ID from JWT token.

    Args:
        credentials: HTTP Bearer token credentials

    Returns:
        User ID from token payload

    Raises:
        HTTPException: If token is invalid or expired
    """
    token = credentials.credentials
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
        )
    return user_id


async def get_current_user(
    user_id: str = Depends(get_current_user_id),
    db: Session = Depends(get_db),
) -> dict:
    """Get current authenticated user's full information.

    Args:
        user_id: User ID from token
        db: Database session

    Returns:
        User dict with all information

    Raises:
        HTTPException: If user not found
    """
    user_repo = UserRepository(db)
    user = user_repo.get(user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return {
        "id": user.id,
        "username": user.username,
        "display_name": user.display_name,
        "department_id": user.department_id,
        "岗位": user.岗位 if hasattr(user, '岗位') else None,
        "is_active": user.is_active,
        "roles": user.roles,
        "created_at": user.created_at,
        "updated_at": user.updated_at,
    }


def require_role(required_roles: list[str]):
    """Dependency factory for role-based authorization.

    Args:
        required_roles: List of role names that are allowed

    Returns:
        Dependency function that validates user role
    """
    async def role_checker(
        user: dict = Depends(get_current_user),
    ) -> dict:
        """Check if current user has required role.

        Args:
            user: Current user dict

        Returns:
            User dict if authorized

        Raises:
            HTTPException: If user doesn't have required role
        """
        user_roles = user.get("roles", [])
        if not any(role in user_roles for role in required_roles):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Required role: {' or '.join(required_roles)}",
            )
        return user

    return role_checker


# Pre-configured role dependencies
require_asset_admin = require_role(["ASSET_ADMIN"])
require_dept_manager = require_role(["DEPT_MANAGER", "ASSET_ADMIN"])
require_auditor = require_role(["AUDITOR"])
require_system_admin = require_role(["SYSTEM_ADMIN"])
