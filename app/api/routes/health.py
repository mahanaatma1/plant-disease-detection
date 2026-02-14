"""
Health check and info endpoints
"""
from fastapi import APIRouter
from app.schemas.detection import HealthResponse
from app import __version__

router = APIRouter(prefix="", tags=["Health"])


@router.get("/", response_model=dict)
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Wheat Leaf Disease Detection API",
        "version": __version__,
        "endpoints": {
            "health": "/health",
            "detect": "/detect",
            "diseases": "/diseases",
            "docs": "/docs"
        }
    }


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "wheat-disease-detection",
        "version": __version__
    }

