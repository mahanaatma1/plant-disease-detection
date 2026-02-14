"""
Custom exception classes
"""
from fastapi import HTTPException, status


class ImageProcessingError(HTTPException):
    """Raised when image processing fails"""
    def __init__(self, detail: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Image processing error: {detail}"
        )


class InvalidImageFormatError(HTTPException):
    """Raised when image format is invalid"""
    def __init__(self, detail: str = "Invalid image format"):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail
        )


class ModelNotFoundError(HTTPException):
    """Raised when model file is not found"""
    def __init__(self, detail: str = "Model file not found"):
        super().__init__(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=detail
        )


class ModelLoadError(HTTPException):
    """Raised when model fails to load"""
    def __init__(self, detail: str = "Failed to load model"):
        super().__init__(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=detail
        )

