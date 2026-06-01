"""
EAMS Backend Application Entry Point.

This module initializes the FastAPI application with all routers and middleware.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.infrastructure.database.session import engine
from app.infrastructure.database.base import Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EAMS - Enterprise Asset Management System",
    description="企业级资产管理系统 API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(api_router, prefix="/api/v1")


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "eams-backend"}


@app.get("/")
def root():
    """Root endpoint."""
    return {"message": "EAMS Backend API", "version": "1.0.0"}
