"""
Disease detection service
"""
from PIL import Image
from typing import Dict, List, Tuple
import io

from app.config import settings
from app.core.exceptions import ImageProcessingError, InvalidImageFormatError
from app.models.model_loader import ModelLoader
from app.utils.image_processor import ImageProcessor


class DetectionService:
    """Service for detecting diseases in wheat leaf images"""
    
    def __init__(self):
        self.model_loader = ModelLoader()
        self.image_processor = ImageProcessor()
        self._model = None
    
    @property
    def model(self):
        """Lazy load model"""
        if self._model is None:
            self._model = self.model_loader.load_model()
        return self._model
    
    def validate_image(self, image: Image.Image) -> None:
        """
        Validate image dimensions and format
        
        Args:
            image: PIL Image object
            
        Raises:
            InvalidImageFormatError: If image is invalid
        """
        width, height = image.size
        
        if width < settings.MIN_IMAGE_SIZE or height < settings.MIN_IMAGE_SIZE:
            raise InvalidImageFormatError(
                f"Image dimensions too small. Minimum {settings.MIN_IMAGE_SIZE}x{settings.MIN_IMAGE_SIZE} pixels required."
            )
        
        if width > settings.MAX_IMAGE_SIZE or height > settings.MAX_IMAGE_SIZE:
            raise InvalidImageFormatError(
                f"Image dimensions too large. Maximum {settings.MAX_IMAGE_SIZE}x{settings.MAX_IMAGE_SIZE} pixels allowed."
            )
    
    def process_image(self, file_contents: bytes) -> Image.Image:
        """
        Process and validate uploaded image file
        
        Args:
            file_contents: Raw image file bytes
            
        Returns:
            PIL Image object
            
        Raises:
            ImageProcessingError: If image cannot be processed
        """
        try:
            image = Image.open(io.BytesIO(file_contents))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            self.validate_image(image)
            return image
            
        except Exception as e:
            raise ImageProcessingError(f"Failed to process image: {str(e)}")
    
    def detect_disease(self, image: Image.Image) -> Dict:
        """
        Detect disease in wheat leaf image
        
        Args:
            image: PIL Image object
            
        Returns:
            Dictionary with detection results
        """
        # Preprocess image
        processed_image = self.image_processor.preprocess(image)
        
        # Get prediction from model
        prediction = self.model_loader.predict(
            self.model,
            processed_image,
            settings.DISEASE_CLASSES
        )
        
        # Get top K predictions
        top_predictions = self._get_top_predictions(
            prediction,
            settings.DISEASE_CLASSES,
            k=settings.TOP_K_PREDICTIONS
        )
        
        return {
            "disease": prediction["disease"],
            "confidence": prediction["confidence"],
            "top_predictions": top_predictions
        }
    
    def _get_top_predictions(
        self, 
        prediction: Dict, 
        class_names: List[str], 
        k: int = 3
    ) -> List[Dict]:
        """
        Get top K predictions (placeholder for now)
        
        Args:
            prediction: Model prediction result
            class_names: List of class names
            k: Number of top predictions to return
            
        Returns:
            List of top K predictions
        """
        # TODO: Implement when model returns full probability distribution
        return [
            {
                "name": prediction["disease"],
                "confidence": prediction["confidence"]
            }
        ]

