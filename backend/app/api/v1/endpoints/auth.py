"""Authentication endpoints.

This module implements login/logout based on spec UC-001 scenarios.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.domain.entities.user import UserLogin, Token
from app.application.services.auth_service import AuthService
from app.common.errors import UnauthorizedError

router = APIRouter()


@router.post("/login", response_model=Token)
async def login(
    credentials: UserLogin,
    db: Session = Depends(get_db),
) -> Token:
    """Authenticate user and return JWT token.

    Implements SCN-001 (valid login) and SCN-002 (invalid credentials).

    Args:
        credentials: Username and password
        db: Database session

    Returns:
        JWT token with user information

    Raises:
        HTTPException: 401 if credentials are invalid
    """
    auth_service = AuthService(db)
    try:
        user = auth_service.authenticate_user(
            username=credentials.username,
            password=credentials.password,
        )
        return auth_service.create_token_for_user(user)
    except UnauthorizedError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e.message),
        )


@router.post("/logout")
async def logout():
    """Logout current user.

    Returns:
        Success message
    """
    # Token-based auth - client discards token
    return {"message": "Logged out successfully"}


@router.get("/me", response_model=dict)
async def get_current_user_info():
    """Get current authenticated user information.

    Returns:
        Current user details
    """
    # TODO(blueprint): Implement current user info retrieval
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Current user info not implemented",
    )
