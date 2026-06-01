"""API v1 router aggregating all endpoints."""
from fastapi import APIRouter

from app.api.v1.endpoints import auth, assets, borrow_requests, approvals, returns, audit_logs, reports, users, departments

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(departments.router, prefix="/departments", tags=["Departments"])
api_router.include_router(assets.router, prefix="/assets", tags=["Assets"])
api_router.include_router(borrow_requests.router, prefix="/borrow-requests", tags=["BorrowRequests"])
api_router.include_router(approvals.router, prefix="/approvals", tags=["Approvals"])
api_router.include_router(returns.router, prefix="/returns", tags=["Returns"])
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["AuditLogs"])
api_router.include_router(reports.router, prefix="/reports", tags=["Reports"])
