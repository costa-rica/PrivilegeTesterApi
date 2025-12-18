"""
File operations module for privilege testing.
Handles file write and read operations to test user permissions.
"""
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any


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
