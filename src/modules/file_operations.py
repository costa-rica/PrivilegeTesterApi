"""
File operations module for privilege testing.
Handles file write and read operations to test user permissions.
"""
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List


def write_to_project_resources(content: str, filename: str, target_path: str) -> Dict[str, Any]:
    """
    Attempt to write a .txt file to the project resources directory.

    Args:
        content: The content to write to the file
        filename: The name of the file (will be ensured to have .txt extension)
        target_path: The target directory path from configuration

    Returns:
        Dict containing success status, message, and additional info
    """
    try:
        # Ensure filename has .txt extension
        if not filename.endswith('.txt'):
            filename = f"{filename}.txt"

        # Create Path object for the target directory
        target_dir = Path(target_path)

        # Check if directory exists
        if not target_dir.exists():
            return {
                "success": False,
                "message": f"Target directory does not exist: {target_path}",
                "error": "DirectoryNotFound",
                "path_attempted": str(target_dir)
            }

        # Full file path
        file_path = target_dir / filename

        # Attempt to write the file
        with open(file_path, 'w') as f:
            f.write(content)

        # Get file stats
        file_stat = os.stat(file_path)

        return {
            "success": True,
            "message": f"Successfully wrote file to {file_path}",
            "filename": filename,
            "path": str(file_path),
            "size_bytes": file_stat.st_size,
            "permissions": oct(file_stat.st_mode)[-3:],
            "timestamp": datetime.now().isoformat()
        }

    except PermissionError as e:
        return {
            "success": False,
            "message": f"Permission denied when writing to {target_path}",
            "error": "PermissionDenied",
            "path_attempted": str(target_dir / filename),
            "details": str(e)
        }

    except OSError as e:
        return {
            "success": False,
            "message": f"OS error occurred: {str(e)}",
            "error": "OSError",
            "path_attempted": str(target_dir / filename) if 'target_dir' in locals() else target_path,
            "details": str(e)
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"Unexpected error: {str(e)}",
            "error": type(e).__name__,
            "path_attempted": str(target_dir / filename) if 'target_dir' in locals() else target_path,
            "details": str(e)
        }


def list_project_resources(target_path: str) -> Dict[str, Any]:
    """
    Attempt to list the contents of the project resources directory.

    Args:
        target_path: The target directory path from configuration

    Returns:
        Dict containing success status, message, and list of files/directories
    """
    try:
        # Create Path object for the target directory
        target_dir = Path(target_path)

        # Check if directory exists
        if not target_dir.exists():
            return {
                "success": False,
                "message": f"Target directory does not exist: {target_path}",
                "error": "DirectoryNotFound",
                "path_attempted": str(target_dir),
                "files": []
            }

        # List directory contents
        contents = []
        for item in target_dir.iterdir():
            item_stat = os.stat(item)
            contents.append({
                "name": item.name,
                "type": "directory" if item.is_dir() else "file",
                "size_bytes": item_stat.st_size if item.is_file() else None,
                "permissions": oct(item_stat.st_mode)[-3:],
                "modified": datetime.fromtimestamp(item_stat.st_mtime).isoformat()
            })

        # Sort by name
        contents.sort(key=lambda x: x["name"])

        return {
            "success": True,
            "message": f"Successfully listed contents of {target_path}",
            "path": str(target_dir),
            "count": len(contents),
            "files": contents,
            "timestamp": datetime.now().isoformat()
        }

    except PermissionError as e:
        return {
            "success": False,
            "message": f"Permission denied when accessing {target_path}",
            "error": "PermissionDenied",
            "path_attempted": str(target_dir) if 'target_dir' in locals() else target_path,
            "files": [],
            "details": str(e)
        }

    except OSError as e:
        return {
            "success": False,
            "message": f"OS error occurred: {str(e)}",
            "error": "OSError",
            "path_attempted": str(target_dir) if 'target_dir' in locals() else target_path,
            "files": [],
            "details": str(e)
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"Unexpected error: {str(e)}",
            "error": type(e).__name__,
            "path_attempted": str(target_dir) if 'target_dir' in locals() else target_path,
            "files": [],
            "details": str(e)
        }


def download_project_resource(filename: str, target_path: str) -> Dict[str, Any]:
    """
    Attempt to download a file from the project resources directory.

    Args:
        filename: The name of the file to download
        target_path: The target directory path from configuration

    Returns:
        Dict containing success status, file_path if successful, or error information
    """
    try:
        # Create Path object for the target directory
        target_dir = Path(target_path)

        # Check if directory exists
        if not target_dir.exists():
            return {
                "success": False,
                "message": f"Target directory does not exist: {target_path}",
                "error": "DirectoryNotFound",
                "path_attempted": str(target_dir)
            }

        # Full file path
        file_path = target_dir / filename

        # Check if file exists
        if not file_path.exists():
            return {
                "success": False,
                "message": f"File does not exist: {filename}",
                "error": "FileNotFound",
                "path_attempted": str(file_path)
            }

        # Check if it's a file (not a directory)
        if not file_path.is_file():
            return {
                "success": False,
                "message": f"{filename} is not a file",
                "error": "NotAFile",
                "path_attempted": str(file_path)
            }

        # Try to read the file to check permissions
        with open(file_path, 'rb') as f:
            # Just try to read 1 byte to verify access
            f.read(1)

        # Get file stats
        file_stat = os.stat(file_path)

        return {
            "success": True,
            "message": f"File is accessible for download: {filename}",
            "file_path": str(file_path),
            "filename": filename,
            "size_bytes": file_stat.st_size,
            "permissions": oct(file_stat.st_mode)[-3:]
        }

    except PermissionError as e:
        return {
            "success": False,
            "message": f"Permission denied when accessing {filename}",
            "error": "PermissionDenied",
            "path_attempted": str(file_path) if 'file_path' in locals() else str(Path(target_path) / filename),
            "details": str(e)
        }

    except OSError as e:
        return {
            "success": False,
            "message": f"OS error occurred: {str(e)}",
            "error": "OSError",
            "path_attempted": str(file_path) if 'file_path' in locals() else str(Path(target_path) / filename),
            "details": str(e)
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"Unexpected error: {str(e)}",
            "error": type(e).__name__,
            "path_attempted": str(file_path) if 'file_path' in locals() else str(Path(target_path) / filename),
            "details": str(e)
        }


def read_syslog(file_path: str) -> Dict[str, Any]:
    """
    Attempt to read the syslog file.

    Args:
        file_path: The full path to the syslog file from configuration

    Returns:
        Dict containing success status, file content if successful, or error information
    """
    try:
        # Create Path object for the file
        log_file = Path(file_path)

        # Check if file exists
        if not log_file.exists():
            return {
                "success": False,
                "message": f"File does not exist: {file_path}",
                "error": "FileNotFound",
                "path_attempted": str(log_file)
            }

        # Check if it's a file (not a directory)
        if not log_file.is_file():
            return {
                "success": False,
                "message": f"{file_path} is not a file",
                "error": "NotAFile",
                "path_attempted": str(log_file)
            }

        # Try to read the file
        with open(log_file, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()

        # Get file stats
        file_stat = os.stat(log_file)

        return {
            "success": True,
            "message": f"Successfully read file: {log_file.name}",
            "file_path": str(log_file),
            "filename": log_file.name,
            "content": content,
            "size_bytes": file_stat.st_size,
            "permissions": oct(file_stat.st_mode)[-3:],
            "lines": len(content.splitlines()),
            "timestamp": datetime.now().isoformat()
        }

    except PermissionError as e:
        return {
            "success": False,
            "message": f"Permission denied when accessing {file_path}",
            "error": "PermissionDenied",
            "path_attempted": str(log_file) if 'log_file' in locals() else file_path,
            "details": str(e)
        }

    except OSError as e:
        return {
            "success": False,
            "message": f"OS error occurred: {str(e)}",
            "error": "OSError",
            "path_attempted": str(log_file) if 'log_file' in locals() else file_path,
            "details": str(e)
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"Unexpected error: {str(e)}",
            "error": type(e).__name__,
            "path_attempted": str(log_file) if 'log_file' in locals() else file_path,
            "details": str(e)
        }
