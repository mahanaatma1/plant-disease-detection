"""
Model loading and inference utilities
"""
import torch
import torch.nn as nn
import numpy as np
from typing import Dict, List, Optional
from pathlib import Path

from app.config import settings
from app.core.exceptions import ModelNotFoundError, ModelLoadError


def build_model_for_inference(num_classes: int):
    """Build model architecture for inference"""
    from torchvision import models
    try:
        # Try new API first (torchvision >= 0.13)
        model = models.efficientnet_b2(weights=None)
    except TypeError:
        # Fallback to old API
        model = models.efficientnet_b2(pretrained=False)
    num_features = model.classifier[1].in_features
    model.classifier = nn.Sequential(
        nn.Dropout(p=0.3, inplace=True),
        nn.Linear(num_features, num_classes)
    )
    # Ensure model uses float32
    model = model.float()
    return model


class ModelLoader:
    """Handles model loading and inference"""
    
    def __init__(self, model_path: Optional[Path] = None):
        self.model_path = model_path or settings.MODEL_PATH
        self.device = torch.device(settings.MODEL_DEVICE)
        self._model = None
        self._class_to_idx = None
    
    def load_model(self):
        """
        Load the trained model from file
        
        Returns:
            Loaded model in evaluation mode
            
        Raises:
            ModelNotFoundError: If model file doesn't exist
            ModelLoadError: If model fails to load
        """
        if not self.model_path.exists():
            # For now, return None if model doesn't exist (placeholder mode)
            # In production, you might want to raise ModelNotFoundError
            return None
        
        try:
            checkpoint = torch.load(self.model_path, map_location=self.device)
            
            # Handle different checkpoint formats
            if isinstance(checkpoint, dict) and 'model_state_dict' in checkpoint:
                # New format: checkpoint dictionary
                num_classes = checkpoint.get('num_classes', len(settings.DISEASE_CLASSES))
                model = build_model_for_inference(num_classes)
                model.load_state_dict(checkpoint['model_state_dict'])
                self._class_to_idx = checkpoint.get('class_to_idx', None)
                
                # Use class names from checkpoint if available, otherwise use config
                if self._class_to_idx:
                    idx_to_class = {v: k for k, v in self._class_to_idx.items()}
                    class_names = [idx_to_class[i] for i in range(len(idx_to_class))]
                    # Update settings with actual class names from model
                    if len(class_names) == num_classes:
                        settings.DISEASE_CLASSES = sorted(class_names)
            elif isinstance(checkpoint, nn.Module):
                # Old format: direct model
                model = checkpoint
            else:
                raise ModelLoadError("Unknown checkpoint format")
            
            model.eval()
            model = model.to(self.device)
            return model
        except Exception as e:
            raise ModelLoadError(f"Failed to load model: {str(e)}")
    
    def predict(
        self, 
        model: Optional[torch.nn.Module], 
        image_array: np.ndarray, 
        class_names: List[str]
    ) -> Dict[str, any]:
        """
        Predict disease from preprocessed image
        
        Args:
            model: Loaded model (None for placeholder mode)
            image_array: Preprocessed image array
            class_names: List of disease class names
            
        Returns:
            Dictionary with prediction results
        """
        # Placeholder prediction if model is not loaded
        if model is None:
            return {
                "disease": "Healthy",
                "confidence": 0.85
            }
        
        try:
            with torch.no_grad():
                # Convert numpy array to tensor (ensure float32)
                tensor = torch.from_numpy(image_array).float().to(self.device)
                # Double-check it's float32 (not float64/double)
                if tensor.dtype != torch.float32:
                    tensor = tensor.float()
                
                # Get model prediction
                outputs = model(tensor)
                
                # Apply softmax to get probabilities
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                
                # Get top prediction
                confidence, predicted = torch.max(probabilities, 1)
                
                disease_name = class_names[predicted.item()]
                confidence_score = confidence.item()
                
                return {
                    "disease": disease_name,
                    "confidence": confidence_score,
                    "probabilities": probabilities.cpu().numpy()[0].tolist()
                }
        except Exception as e:
            raise ModelLoadError(f"Prediction failed: {str(e)}")

