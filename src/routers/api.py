"""
API endpoints for privilege testing.
"""
from fastapi import APIRouter
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional, List, Union

from src.config import settings
from src.modules.file_operations import (
    write_to_project_resources,
    list_project_resources,
    download_project_resource
)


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


class FileInfo(BaseModel):
    """Model for file/directory information."""
    name: str
    type: str
    size_bytes: Optional[int] = None
    permissions: str
    modified: str


class ListFilesResponse(BaseModel):
    """Response model for list files operations."""
    success: bool
    message: str
    path: Optional[str] = None
    count: Optional[int] = None
    files: List[FileInfo] = []
    timestamp: Optional[str] = None
    error: Optional[str] = None
    path_attempted: Optional[str] = None
    details: Optional[str] = None


class ErrorResponse(BaseModel):
    """Response model for error cases."""
    success: bool
    message: str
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


@router.get("/list-project-resources", response_model=ListFilesResponse, tags=["File Operations"])
async def list_files_in_project_resources() -> ListFilesResponse:
    """
    Attempt to list the contents of the project resources directory.

    This endpoint tests the user's read permissions to the configured
    project resources directory (PATH_PROJECT_RESOURCES from .env).

    Returns:
        ListFilesResponse: Result of the list operation including success status,
                          file/directory listing if successful, or error information if failed.
    """
    result = list_project_resources(target_path=settings.path_project_resources)

    return ListFilesResponse(**result)


@router.get("/download-project-resources/{filename}", response_model=None, tags=["File Operations"])
async def download_file_from_project_resources(filename: str):
    """
    Attempt to download a file from the project resources directory.

    This endpoint tests the user's read permissions to files in the configured
    project resources directory (PATH_PROJECT_RESOURCES from .env).

    Args:
        filename: The name of the file to download

    Returns:
        FileResponse: The file for download if successful
        JSONResponse: Error information if the operation failed
    """
    result = download_project_resource(
        filename=filename,
        target_path=settings.path_project_resources
    )

    if result["success"]:
        return FileResponse(
            path=result["file_path"],
            filename=result["filename"],
            media_type="application/octet-stream"
        )
    else:
        # Return error as JSON
        error_response = ErrorResponse(
            success=result["success"],
            message=result["message"],
            error=result.get("error"),
            path_attempted=result.get("path_attempted"),
            details=result.get("details")
        )
        return JSONResponse(
            status_code=404 if result.get("error") in ["FileNotFound", "DirectoryNotFound"] else 403,
            content=error_response.model_dump()
        )
