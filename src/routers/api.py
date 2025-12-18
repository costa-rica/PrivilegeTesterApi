"""
API endpoints for privilege testing.
"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, Optional

from src.config import settings
from src.modules.file_operations import write_to_project_resources


router = APIRouter()


class HealthResponse(BaseModel):
    """Response model for health check endpoint."""
    status: str
    message: str


class WriteFileRequest(BaseModel):
    """Request model for writing a file."""
    filename: str
    content: str


class WriteFileResponse(BaseModel):
    """Response model for write file operations."""
    success: bool
    message: str
    filename: Optional[str] = None
    path: Optional[str] = None
    size_bytes: Optional[int] = None
    permissions: Optional[str] = None
    timestamp: Optional[str] = None
    error: Optional[str] = None
    path_attempted: Optional[str] = None
    details: Optional[str] = None


@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """
    Health check endpoint to verify the API is running.

    Returns:
        HealthResponse: Status information about the API.
    """
    return HealthResponse(
        status="healthy",
        message="PrivilegeTesterApi is running"
    )


@router.post("/write-to-project-resources", response_model=WriteFileResponse, tags=["File Operations"])
async def write_file_to_project_resources(request: WriteFileRequest) -> WriteFileResponse:
    """
    Attempt to write a .txt file to the project resources directory.

    This endpoint tests the user's write permissions to the configured
    project resources directory (PATH_PROJECT_RESOURCES from .env).

    Args:
        request: WriteFileRequest containing filename and content

    Returns:
        WriteFileResponse: Result of the write operation including success status,
                          file details if successful, or error information if failed.
    """
    result = write_to_project_resources(
        content=request.content,
        filename=request.filename,
        target_path=settings.path_project_resources
    )

    return WriteFileResponse(**result)
