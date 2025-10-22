"""
FastAPI Application Entry Point

This module provides the entry point for running the FastAPI application.
Run with: uvicorn main:app --reload
"""

from src.application import create_app

app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=3002,
        reload=True,
        log_level="info",
    )

