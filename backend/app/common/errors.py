"""Error definitions for EAMS backend.

This module defines error codes and exception classes based on spec NFR requirements.
"""
from typing import Any, Dict, Optional


class EAMSError(Exception):
    """Base exception for all EAMS errors."""

    def __init__(
        self,
        code: str,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        self.code = code
        self.message = message
        self.details = details or {}
        super().__init__(message)


class NotFoundError(EAMSError):
    """Resource not found error."""

    def __init__(self, resource: str, resource_id: str):
        super().__init__(
            code="NOT_FOUND",
            message=f"{resource} with id '{resource_id}' not found",
            details={"resource": resource, "resource_id": resource_id},
        )


class ValidationError(EAMSError):
    """Input validation error."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            code="VALIDATION_ERROR",
            message=message,
            details=details,
        )


class UnauthorizedError(EAMSError):
    """Authentication required or failed error."""

    def __init__(self, message: str = "Authentication required"):
        super().__init__(
            code="UNAUTHORIZED",
            message=message,
        )


class ForbiddenError(EAMSError):
    """Permission denied error (403)."""

    def __init__(self, message: str = "Permission denied"):
        super().__init__(
            code="FORBIDDEN",
            message=message,
        )


class DuplicateError(EAMSError):
    """Duplicate resource error."""

    def __init__(self, resource: str, field: str, value: str):
        super().__init__(
            code="DUPLICATE",
            message=f"{resource} with {field}='{value}' already exists",
            details={"resource": resource, "field": field, "value": value},
        )


class InvalidStateTransitionError(EAMSError):
    """Invalid asset state transition error."""

    def __init__(self, current_state: str, target_state: str):
        super().__init__(
            code="INVALID_STATE_TRANSITION",
            message=f"Cannot transition from {current_state} to {target_state}",
            details={"current_state": current_state, "target_state": target_state},
        )


class AssetNotAvailableError(EAMSError):
    """Asset not available for operation error."""

    def __init__(self, asset_id: str, reason: str):
        super().__init__(
            code="ASSET_NOT_AVAILABLE",
            message=f"Asset {asset_id} is not available: {reason}",
            details={"asset_id": asset_id, "reason": reason},
        )


class SoDViolationError(EAMSError):
    """Separation of Duties violation error."""

    def __init__(self, message: str = "SoD violation: applicant cannot approve own request"):
        super().__init__(
            code="SOD_VIOLATION",
            message=message,
        )


# Error codes reference
ERROR_CODES = {
    "NOT_FOUND": "Resource not found",
    "VALIDATION_ERROR": "Input validation failed",
    "UNAUTHORIZED": "Authentication required",
    "FORBIDDEN": "Permission denied",
    "DUPLICATE": "Duplicate resource",
    "INVALID_STATE_TRANSITION": "Invalid state transition",
    "ASSET_NOT_AVAILABLE": "Asset not available",
    "SOD_VIOLATION": "Separation of Duties violation",
}
