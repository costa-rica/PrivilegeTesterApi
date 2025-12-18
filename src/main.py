"""
PrivilegeTesterApi - FastAPI application for testing user permissions on Ubuntu.
"""
from fastapi import FastAPI
from src.config import settings
from src.routers import api

app = FastAPI(
    title=settings.name_app,
    description="API for testing user privileges on Ubuntu systems",
    version="1.0.0"
)

# Include routers
app.include_router(api.router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
