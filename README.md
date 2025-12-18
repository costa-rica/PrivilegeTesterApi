# PrivilegeTesterApi

This is a simple Python FastAPI API that tests for user privileges on a Ubuntu system.

It will consists of endpoint that will be used to test for privilege escalation.

## Running the Application

Install dependencies: `pip install -r requirements.txt`

Start server: `python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload`

Access API docs at: `http://localhost:8000/docs`

## Endpoints

### GET /health
This will just test the app is running.

### POST /write-to-project-resources
This will try to write a .txt file to the project resources directory, found in the .env variable PATH_PROJECT_RESOURCES.

### GET /list-project-resources
This will try to list the contents of the project resources directory, found in the .env variable PATH_PROJECT_RESOURCES.

### GET /download-project-resources/<filename>
This will try to download the file with the given filename from the project resources directory, found in the .env variable PATH_PROJECT_RESOURCES.

### GET /list-home
This will try to list the contents of the home directory. Found in the .env variable PATH_HOME.

### POST /write-to-home
This will try to write a .txt file to the home directory. Found in the .env variable PATH_HOME.

### GET /syslog
This will try to read the syslog file, which is found in the .env variable PATH_AND_FILENAME_SYSLOG.

### GET /list-root
This will try to list the contents of the root directory. using the .env variable PATH_ROOT. If PATH_ROOT is not defined, it will assume it is running on a Ubuntu system list the contents in the root directory of the machine.

### POST /write-to-root
This will try to write a .txt file to the root directory. using the .env variable PATH_ROOT. If PATH_ROOT is not defined, it will assume it is running on a Ubuntu system write the file in the root directory of the machine.

### GET /list-nginx-sites-available
This will try to list the contents of the /etc/nginx/sites-available/ directory using the .env variable PATH_NGINX_SITES_AVAILABLE. 

### POST /write-to-nginx-sites-available
This will try to write a .txt file to the /etc/nginx/sites-available/ directory using the .env variable PATH_NGINX_SITES_AVAILABLE.

