"""
Application entry point
"""
import uvicorn
from app.config import settings

if __name__ == "__main__":
    # Use import string for reload mode, direct import otherwise
    if settings.API_RELOAD:
        uvicorn.run(
            "app.main:app",
            host=settings.API_HOST,
            port=settings.API_PORT,
            reload=True
        )
    else:
        from app.main import app
        uvicorn.run(
            app,
            host=settings.API_HOST,
            port=settings.API_PORT,
            reload=False
        )

