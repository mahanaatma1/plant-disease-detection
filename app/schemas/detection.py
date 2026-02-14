"""
Schemas for disease detection endpoints
"""
from pydantic import BaseModel, Field
from typing import List, Optional


class DiseaseInfo(BaseModel):
    """Disease information"""
    name: str = Field(..., description="Name of the disease")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")


class ImageInfo(BaseModel):
    """Image metadata"""
    format: Optional[str] = Field(None, description="Image format")
    size: str = Field(..., description="Image dimensions (width x height)")
    mode: Optional[str] = Field(None, description="Image color mode")


class DetectionResponse(BaseModel):
    """Response schema for disease detection"""
    success: bool = Field(..., description="Whether the detection was successful")
    disease: str = Field(..., description="Detected disease name")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    description: str = Field(..., description="Description of the detection")
    image_info: ImageInfo = Field(..., description="Image metadata")
    top_predictions: Optional[List[DiseaseInfo]] = Field(
        None, 
        description="Top K predictions"
    )


class DiseasesListResponse(BaseModel):
    """Response schema for diseases list"""
    diseases: List[str] = Field(..., description="List of detectable diseases")
    count: int = Field(..., description="Number of diseases")


class HealthResponse(BaseModel):
    """Response schema for health check"""
    status: str = Field(..., description="Service status")
    service: str = Field(..., description="Service name")
    version: Optional[str] = Field(None, description="API version")

