"""
Image preprocessing utilities
"""
import numpy as np
from PIL import Image
from typing import Tuple

from app.config import settings


class ImageProcessor:
    """Image preprocessing for model inference"""
    
    def preprocess(
        self, 
        image: Image.Image, 
        target_size: Tuple[int, int] = None
    ) -> np.ndarray:
        """
        Preprocess image for model inference
        
        Args:
            image: PIL Image object
            target_size: Target size for resizing (width, height)
            
        Returns:
            Preprocessed image array ready for model input
        """
        if target_size is None:
            target_size = settings.IMAGE_SIZE
        
        # Resize image
        image = image.resize(target_size, Image.LANCZOS)
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert to numpy array and normalize (ensure float32)
        img_array = np.array(image).astype(np.float32)
        img_array = img_array / 255.0
        # Ensure it's float32 (not float64)
        img_array = img_array.astype(np.float32)
        
        # Normalize with ImageNet stats
        mean = np.array(settings.IMAGE_MEAN)
        std = np.array(settings.IMAGE_STD)
        img_array = (img_array - mean) / std
        
        # Convert to tensor format (C, H, W)
        img_array = img_array.transpose((2, 0, 1))
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array

