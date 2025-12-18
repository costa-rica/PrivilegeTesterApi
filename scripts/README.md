# Scripts

Utility scripts for PrivilegeTesterApi.

## test_endpoints.py

Tests all API endpoints and outputs simple Success/Fail results.

### Usage

```bash
# Install dependencies first (if not already installed)
pip install -r requirements.txt

# Run the test script
python scripts/test_endpoints.py
```

### Configuration

Edit the `URL_BASE` variable at the top of the script to change the target server:

```python
URL_BASE = "https://test.dashanddata.com"  # Default
# URL_BASE = "http://localhost:8000"       # For local testing
```

### Example Output

```
Testing endpoints at: https://test.dashanddata.com
============================================================
GET /health: Success
POST /write-to-project-resources: Success
GET /list-project-resources: Success
GET /download-project-resources/{filename}: Success
GET /list-home: Fail (error: PermissionDenied)
POST /write-to-home: Fail (error: PermissionDenied)
GET /syslog: Fail (error: FileNotFound)
============================================================
```
