"""
Model architecture builder using EfficientNet-B2
"""
import torch
import torch.nn as nn
from torchvision import models
from typing import Optional


def build_model(
    num_classes: int,
    pretrained: bool = True,
    freeze_backbone: bool = False
) -> nn.Module:
    """
    Build EfficientNet-B2 model for wheat disease classification
    
    Args:
        num_classes: Number of disease classes
        pretrained: Whether to use pre-trained weights
        freeze_backbone: Whether to freeze backbone layers (for feature extraction)
    
    Returns:
        Model ready for training
    """
    # Load pre-trained EfficientNet-B2
    model = models.efficientnet_b2(pretrained=pretrained)
    
    # Get number of features in the classifier
    num_features = model.classifier[1].in_features
    
    # Replace classifier with custom one for our number of classes
    model.classifier = nn.Sequential(
        nn.Dropout(p=0.3, inplace=True),
        nn.Linear(num_features, num_classes)
    )
    
    # Freeze backbone if needed (for feature extraction stage)
    if freeze_backbone:
        for param in model.features.parameters():
            param.requires_grad = False
    
    return model


def count_parameters(model: nn.Module) -> dict:
    """
    Count trainable and total parameters in model
    
    Args:
        model: PyTorch model
    
    Returns:
        Dictionary with parameter counts
    """
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    
    return {
        "total": total_params,
        "trainable": trainable_params,
        "frozen": total_params - trainable_params
    }


if __name__ == "__main__":
    # Test model building
    model = build_model(num_classes=15, pretrained=True, freeze_backbone=False)
    params = count_parameters(model)
    
    print("Model Architecture:")
    print(model)
    print(f"\nTotal parameters: {params['total']:,}")
    print(f"Trainable parameters: {params['trainable']:,}")
    print(f"Frozen parameters: {params['frozen']:,}")
    
    # Test forward pass
    x = torch.randn(1, 3, 224, 224)
    with torch.no_grad():
        output = model(x)
    print(f"\nOutput shape: {output.shape}")  # Should be (1, 15)
