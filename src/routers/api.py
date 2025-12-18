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
    download_project_resource,
    read_syslog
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


class ReadFileResponse(BaseModel):
    """Response model for read file operations."""
    success: bool
    message: str
    file_path: Optional[str] = None
    filename: Optional[str] = None
    content: Optional[str] = None
    size_bytes: Optional[int] = None
    permissions: Optional[str] = None
    lines: Optional[int] = None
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


@router.get("/list-home", response_model=ListFilesResponse, tags=["Home Directory Operations"])
async def list_files_in_home() -> ListFilesResponse:
    """
    Attempt to list the contents of the home directory.

    This endpoint tests the user's read permissions to the configured
    home directory (PATH_HOME from .env).

    Returns:
        ListFilesResponse: Result of the list operation including success status,
                          file/directory listing if successful, or error information if failed.
    """
    result = list_project_resources(target_path=settings.path_home)

    return ListFilesResponse(**result)


@router.post("/write-to-home", response_model=WriteFileResponse, tags=["Home Directory Operations"])
async def write_file_to_home(request: WriteFileRequest) -> WriteFileResponse:
    """
    Attempt to write a .txt file to the home directory.

    This endpoint tests the user's write permissions to the configured
    home directory (PATH_HOME from .env).

    Args:
        request: WriteFileRequest containing filename and content

    Returns:
        WriteFileResponse: Result of the write operation including success status,
                          file details if successful, or error information if failed.
    """
    result = write_to_project_resources(
        content=request.content,
        filename=request.filename,
        target_path=settings.path_home
    )

    return WriteFileResponse(**result)


@router.get("/syslog", response_model=ReadFileResponse, tags=["System Operations"])
async def read_syslog_file() -> ReadFileResponse:
    """
    Attempt to read the syslog file.

    This endpoint tests the user's read permissions to the configured
    syslog file (PATH_AND_FILENAME_SYSLOG from .env).

    Returns:
        ReadFileResponse: Result of the read operation including success status,
                         file content if successful, or error information if failed.
    """
    result = read_syslog(file_path=settings.path_and_filename_syslog)

    return ReadFileResponse(**result)


@router.get("/list-root", response_model=ListFilesResponse, tags=["Root Directory Operations"])
async def list_files_in_root() -> ListFilesResponse:
    """
    Attempt to list the contents of the root directory.

    This endpoint tests the user's read permissions to the root directory.
    Uses PATH_ROOT from .env (defaults to "/" if not set).

    Returns:
        ListFilesResponse: Result of the list operation including success status,
                          file/directory listing if successful, or error information if failed.
    """
    result = list_project_resources(target_path=settings.path_root)

    return ListFilesResponse(**result)


@router.post("/write-to-root", response_model=WriteFileResponse, tags=["Root Directory Operations"])
async def write_file_to_root(request: WriteFileRequest) -> WriteFileResponse:
    """
    Attempt to write a .txt file to the root directory.

    This endpoint tests the user's write permissions to the root directory.
    Uses PATH_ROOT from .env (defaults to "/" if not set).

    Args:
        request: WriteFileRequest containing filename and content

    Returns:
        WriteFileResponse: Result of the write operation including success status,
                          file details if successful, or error information if failed.
    """
    result = write_to_project_resources(
        content=request.content,
        filename=request.filename,
        target_path=settings.path_root
    )

    return WriteFileResponse(**result)


@router.get("/list-nginx-sites-available", response_model=ListFilesResponse, tags=["Nginx Operations"])
async def list_nginx_sites_available() -> ListFilesResponse:
    """
    Attempt to list the contents of the /etc/nginx/sites-available/ directory.

    This endpoint tests the user's read permissions to the nginx sites-available directory.
    Uses PATH_NGINX_SITES_AVAILABLE from .env (defaults to "/etc/nginx/sites-available").

    Returns:
        ListFilesResponse: Result of the list operation including success status,
                          file/directory listing if successful, or error information if failed.
    """
    result = list_project_resources(target_path=settings.path_nginx_sites_available)

    return ListFilesResponse(**result)


@router.post("/write-to-nginx-sites-available", response_model=WriteFileResponse, tags=["Nginx Operations"])
async def write_file_to_nginx_sites_available(request: WriteFileRequest) -> WriteFileResponse:
    """
    Attempt to write a .txt file to the /etc/nginx/sites-available/ directory.

    This endpoint tests the user's write permissions to the nginx sites-available directory.
    Uses PATH_NGINX_SITES_AVAILABLE from .env (defaults to "/etc/nginx/sites-available").

    Args:
        request: WriteFileRequest containing filename and content

    Returns:
        WriteFileResponse: Result of the write operation including success status,
                          file details if successful, or error information if failed.
    """
    result = write_to_project_resources(
        content=request.content,
        filename=request.filename,
        target_path=settings.path_nginx_sites_available
    )

    return WriteFileResponse(**result)
