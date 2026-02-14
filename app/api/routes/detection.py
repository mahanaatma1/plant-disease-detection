"""
Disease detection endpoints
"""
from fastapi import APIRouter, File, UploadFile
from fastapi.responses import JSONResponse

from app.schemas.detection import DetectionResponse, DiseasesListResponse
from app.services.detection_service import DetectionService
from app.config import settings
from app.core.exceptions import InvalidImageFormatError

router = APIRouter(prefix="", tags=["Detection"])

# Initialize service
detection_service = DetectionService()


@router.get("/diseases", response_model=DiseasesListResponse)
async def get_diseases():
    """Get list of detectable wheat diseases"""
    return {
        "diseases": settings.DISEASE_CLASSES,
        "count": len(settings.DISEASE_CLASSES)
    }


@router.post("/detect", response_model=DetectionResponse)
async def detect_disease(file: UploadFile = File(...)):
    """
    Detect disease in wheat leaf image
    
    - **file**: Image file (JPEG, PNG, etc.)
    
    Returns:
    - disease: Name of detected disease
    - confidence: Confidence score (0-1)
    - description: Brief description of the detection
    - image_info: Image metadata
    - top_predictions: Top K predictions with confidence scores
    """
    # Validate file type
    if file.content_type not in settings.ALLOWED_IMAGE_TYPES:
        raise InvalidImageFormatError(
            f"Invalid file type. Allowed types: {', '.join(settings.ALLOWED_IMAGE_TYPES)}"
        )
    
    # Read and process image
    contents = await file.read()
    image = detection_service.process_image(contents)
    
    # Get image metadata
    width, height = image.size
    image_info = {
        "format": image.format,
        "size": f"{width}x{height}",
        "mode": image.mode
    }
    
    # Detect disease
    result = detection_service.detect_disease(image)
    
    return JSONResponse({
        "success": True,
        "disease": result["disease"],
        "confidence": round(result["confidence"], 4),
        "description": f"Detected: {result['disease']}",
        "image_info": image_info,
        "top_predictions": result.get("top_predictions")
    })

