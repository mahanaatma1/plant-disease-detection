"""
Application configuration settings
"""
import os
from pathlib import Path
from typing import List, Tuple


class Settings:
    """Application settings"""
    
    # Base paths
    BASE_DIR: Path = Path(__file__).parent.parent
    MODEL_DIR: Path = BASE_DIR / "models"
    
    # Model configuration
    MODEL_PATH: Path = MODEL_DIR / "wheat_disease_model.pth"
    MODEL_DEVICE: str = os.getenv("MODEL_DEVICE", "cpu")  # cpu or cuda
    
    # Image processing
    IMAGE_SIZE: Tuple[int, int] = (224, 224)
    IMAGE_MEAN: List[float] = [0.485, 0.456, 0.406]
    IMAGE_STD: List[float] = [0.229, 0.224, 0.225]
    MIN_IMAGE_SIZE: int = 50
    MAX_IMAGE_SIZE: int = 4096
    
    # Disease classes (from dataset)
    DISEASE_CLASSES: List[str] = [
        "Aphid",
        "Black Rust",
        "Blast",
        "Brown Rust",
        "Common Root Rot",
        "Fusarium Head Blight",
        "Healthy",
        "Leaf Blight",
        "Mildew",
        "Mite",
        "Septoria",
        "Smut",
        "Stem fly",
        "Tan spot",
        "Yellow Rust"
    ]
    
    # API configuration
    API_TITLE: str = "Wheat Leaf Disease Detection API"
    API_DESCRIPTION: str = "API for detecting diseases in wheat leaf images using deep learning"
    API_VERSION: str = "1.0.0"
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", 8000))
    API_RELOAD: bool = os.getenv("API_RELOAD", "true").lower() == "true"
    
    # CORS configuration
    CORS_ORIGINS: List[str] = ["*"]  # In production, specify actual origins
    
    # Prediction settings
    MIN_CONFIDENCE: float = 0.5
    TOP_K_PREDICTIONS: int = 3
    
    # Allowed image formats
    ALLOWED_IMAGE_TYPES: List[str] = [
        "image/jpeg",
        "image/jpg",
        "image/png",
        "image/bmp"
    ]


settings = Settings()

