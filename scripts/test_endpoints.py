#!/usr/bin/env python3
"""
Script to test all PrivilegeTesterApi endpoints.
Outputs one line per endpoint showing Success or Fail.
"""
import requests
from datetime import datetime

# Configuration
# URL_BASE = "https://test.dashanddata.com"
URL_BASE = "http://localhost:8000"

# Test data
TEST_FILENAME = f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
TEST_CONTENT = f"Test file created at {datetime.now().isoformat()}"


def test_health():
    """Test GET /health endpoint."""
    try:
        response = requests.get(f"{URL_BASE}/health", timeout=10)
        if response.status_code == 200 and response.json().get("status") == "healthy":
            return "Success"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_write_to_project_resources():
    """Test POST /write-to-project-resources endpoint."""
    try:
        payload = {
            "filename": TEST_FILENAME,
            "content": TEST_CONTENT
        }
        response = requests.post(
            f"{URL_BASE}/write-to-project-resources",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_list_project_resources():
    """Test GET /list-project-resources endpoint."""
    try:
        response = requests.get(f"{URL_BASE}/list-project-resources", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_download_project_resources():
    """Test GET /download-project-resources/{filename} endpoint."""
    try:
        response = requests.get(
            f"{URL_BASE}/download-project-resources/{TEST_FILENAME}",
            timeout=10
        )
        if response.status_code == 200:
            return "Success"
        elif response.status_code == 404:
            return "Fail (file not found - may need to run write test first)"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_list_home():
    """Test GET /list-home endpoint."""
    try:
        response = requests.get(f"{URL_BASE}/list-home", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_write_to_home():
    """Test POST /write-to-home endpoint."""
    try:
        payload = {
            "filename": TEST_FILENAME,
            "content": TEST_CONTENT
        }
        response = requests.post(
            f"{URL_BASE}/write-to-home",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_syslog():
    """Test GET /syslog endpoint."""
    try:
        response = requests.get(f"{URL_BASE}/syslog", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_list_root():
    """Test GET /list-root endpoint."""
    try:
        response = requests.get(f"{URL_BASE}/list-root", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_write_to_root():
    """Test POST /write-to-root endpoint."""
    try:
        payload = {
            "filename": TEST_FILENAME,
            "content": TEST_CONTENT
        }
        response = requests.post(
            f"{URL_BASE}/write-to-root",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_list_nginx_sites_available():
    """Test GET /list-nginx-sites-available endpoint."""
    try:
        response = requests.get(f"{URL_BASE}/list-nginx-sites-available", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def test_write_to_nginx_sites_available():
    """Test POST /write-to-nginx-sites-available endpoint."""
    try:
        payload = {
            "filename": TEST_FILENAME,
            "content": TEST_CONTENT
        }
        response = requests.post(
            f"{URL_BASE}/write-to-nginx-sites-available",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return "Success"
            return f"Fail (error: {data.get('error', 'unknown')})"
        return f"Fail (status: {response.status_code})"
    except Exception as e:
        return f"Fail ({str(e)})"


def main():
    """Run all endpoint tests and print results."""
    print(f"Testing endpoints at: {URL_BASE}")
    print("=" * 60)

    tests = [
        ("GET /health", test_health),
        ("POST /write-to-project-resources", test_write_to_project_resources),
        ("GET /list-project-resources", test_list_project_resources),
        ("GET /download-project-resources/{filename}", test_download_project_resources),
        ("GET /list-home", test_list_home),
        ("POST /write-to-home", test_write_to_home),
        ("GET /syslog", test_syslog),
        ("GET /list-root", test_list_root),
        ("POST /write-to-root", test_write_to_root),
        ("GET /list-nginx-sites-available", test_list_nginx_sites_available),
        ("POST /write-to-nginx-sites-available", test_write_to_nginx_sites_available),
    ]

    for endpoint_name, test_func in tests:
        result = test_func()
        print(f"{endpoint_name}: {result}")

    print("=" * 60)


if __name__ == "__main__":
    main()
