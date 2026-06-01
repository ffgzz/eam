"""Department management endpoints.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.api.deps import require_role, get_current_user_id
from app.domain.entities.department import Department, DepartmentCreate

router = APIRouter()


@router.get("/", response_model=List[Department])
async def list_departments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> List[Department]:
    """List all departments.

    Returns:
        List of departments
    """
    # TODO(blueprint): Implement department listing
    raise NotImplementedError("Department listing not implemented")


@router.get("/{department_id}", response_model=Department)
async def get_department(
    department_id: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user_id),
) -> Department:
    """Get department by ID.

    Args:
        department_id: Department ID

    Returns:
        Department details
    """
    # TODO(blueprint): Implement department retrieval
    raise NotImplementedError("Department retrieval not implemented")


@router.post("/", response_model=Department, status_code=status.HTTP_201_CREATED)
async def create_department(
    department_data: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role(["SYSTEM_ADMIN"])),
) -> Department:
    """Create new department (SystemAdmin only).

    Args:
        department_data: Department creation data

    Returns:
        Created department
    """
    # TODO(blueprint): Implement department creation
    raise NotImplementedError("Department creation not implemented")
