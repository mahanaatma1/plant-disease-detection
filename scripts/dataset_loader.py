"""
Custom PyTorch Dataset class for wheat disease images
"""
import os
from pathlib import Path
from typing import Tuple, Optional, Dict
from PIL import Image
import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms


class WheatDiseaseDataset(Dataset):
    """Dataset class for wheat disease images"""
    
    def __init__(
        self,
        data_dir: Path,
        split: str = "train",
        transform: Optional[transforms.Compose] = None,
        class_to_idx: Optional[Dict[str, int]] = None
    ):
        """
        Initialize dataset
        
        Args:
            data_dir: Root directory containing train/valid/test folders
            split: One of 'train', 'valid', 'test'
            transform: Image transformations
            class_to_idx: Mapping from class name to index (for consistency)
        """
        self.data_dir = Path(data_dir)
        self.split = split
        self.transform = transform
        
        # Load images and labels
        self.images = []
        self.labels = []
        
        # Class mapping (normalize names)
        self.class_mapping = {
            "Aphid": "Aphid",
            "Black Rust": "Black Rust",
            "Blast": "Blast",
            "Brown Rust": "Brown Rust",
            "Common Root Rot": "Common Root Rot",
            "Fusarium Head Blight": "Fusarium Head Blight",
            "Healthy": "Healthy",
            "Leaf Blight": "Leaf Blight",
            "Mildew": "Mildew",
            "Mite": "Mite",
            "Septoria": "Septoria",
            "Smut": "Smut",
            "Stem fly": "Stem fly",
            "Tan spot": "Tan spot",
            "Yellow Rust": "Yellow Rust"
        }
        
        # Folder name mappings for different splits
        self.folder_mappings = {
            "train": {
                "Aphid": "Aphid",
                "Black Rust": "Black Rust",
                "Blast": "Blast",
                "Brown Rust": "Brown Rust",
                "Common Root Rot": "Common Root Rot",
                "Fusarium Head Blight": "Fusarium Head Blight",
                "Healthy": "Healthy",
                "Leaf Blight": "Leaf Blight",
                "Mildew": "Mildew",
                "Mite": "Mite",
                "Septoria": "Septoria",
                "Smut": "Smut",
                "Stem fly": "Stem fly",
                "Tan spot": "Tan spot",
                "Yellow Rust": "Yellow Rust"
            },
            "valid": {
                "Aphid": "aphid_valid",
                "Black Rust": "black_rust_valid",
                "Blast": "blast_test_valid",
                "Brown Rust": "brown_rust_valid",
                "Common Root Rot": "common_root_rot_valid",
                "Fusarium Head Blight": "fusarium_head_blight_valid",
                "Healthy": "healthy_valid",
                "Leaf Blight": "leaf_blight_valid",
                "Mildew": "mildew_valid",
                "Mite": "mite_valid",
                "Septoria": "septoria_valid",
                "Smut": "smut_valid",
                "Stem fly": "stem_fly_valid",
                "Tan spot": "tan_spot_valid",
                "Yellow Rust": "yellow_rust_valid"
            },
            "test": {
                "Aphid": "aphid_test",
                "Black Rust": "black_rust_test",
                "Blast": "blast_test",
                "Brown Rust": "brown_rust_test",
                "Common Root Rot": "common_root_rot_test",
                "Fusarium Head Blight": "fusarium_head_blight_test",
                "Healthy": "healthy_test",
                "Leaf Blight": "leaf_blight_test",
                "Mildew": "mildew_test",
                "Mite": "mite_test",
                "Septoria": "septoria_test",
                "Smut": "smut_test",
                "Stem fly": "stem_fly_test",
                "Tan spot": "tan_spot_test",
                "Yellow Rust": "yellow_rust_test"
            }
        }
        
        # Get class names
        self.class_names = sorted(self.class_mapping.keys())
        
        # Create class_to_idx if not provided
        if class_to_idx is None:
            self.class_to_idx = {cls: idx for idx, cls in enumerate(self.class_names)}
        else:
            self.class_to_idx = class_to_idx
        
        self.idx_to_class = {idx: cls for cls, idx in self.class_to_idx.items()}
        
        # Load images
        self._load_images()
    
    def _load_images(self):
        """Load all images and their labels"""
        split_dir = self.data_dir / self.split
        
        if not split_dir.exists():
            raise ValueError(f"Split directory not found: {split_dir}")
        
        folder_map = self.folder_mappings[self.split]
        
        for class_name, folder_name in folder_map.items():
            class_dir = split_dir / folder_name
            
            if not class_dir.exists():
                print(f"Warning: Class directory not found: {class_dir}")
                continue
            
            label = self.class_to_idx[class_name]
            
            # Load all images in the folder
            for img_file in class_dir.glob("*.png"):
                self.images.append(str(img_file))
                self.labels.append(label)
            
            for img_file in class_dir.glob("*.jpg"):
                self.images.append(str(img_file))
                self.labels.append(label)
            
            for img_file in class_dir.glob("*.jpeg"):
                self.images.append(str(img_file))
                self.labels.append(label)
    
    def __len__(self) -> int:
        return len(self.images)
    
    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, int]:
        """Get image and label at index"""
        img_path = self.images[idx]
        label = self.labels[idx]
        
        # Load image
        try:
            image = Image.open(img_path).convert('RGB')
        except Exception as e:
            print(f"Error loading image {img_path}: {e}")
            # Return a black image as fallback
            image = Image.new('RGB', (224, 224))
        
        # Apply transformations
        if self.transform:
            image = self.transform(image)
        
        return image, label
    
    def get_class_names(self):
        """Get list of class names"""
        return self.class_names


def get_data_transforms(image_size: int = 224, split: str = "train"):
    """
    Get data transformations for training/validation
    
    Args:
        image_size: Target image size
        split: 'train' or 'valid'/'test'
    
    Returns:
        transforms.Compose object
    """
    if split == "train":
        return transforms.Compose([
            transforms.Resize((image_size, image_size)),
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomRotation(degrees=15),
            transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
    else:
        return transforms.Compose([
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])


def create_data_loaders(
    data_dir: Path,
    batch_size: int = 32,
    num_workers: int = 4,
    image_size: int = 224
) -> Tuple[DataLoader, DataLoader, DataLoader, Dict[str, int]]:
    """
    Create data loaders for train, validation, and test sets
    
    Args:
        data_dir: Root directory containing train/valid/test folders
        batch_size: Batch size for training
        num_workers: Number of worker processes for data loading
        image_size: Target image size
    
    Returns:
        Tuple of (train_loader, valid_loader, test_loader, class_to_idx)
    """
    # Create datasets
    train_dataset = WheatDiseaseDataset(
        data_dir=data_dir,
        split="train",
        transform=get_data_transforms(image_size, "train")
    )
    
    # Use same class_to_idx for consistency
    class_to_idx = train_dataset.class_to_idx
    
    valid_dataset = WheatDiseaseDataset(
        data_dir=data_dir,
        split="valid",
        transform=get_data_transforms(image_size, "valid"),
        class_to_idx=class_to_idx
    )
    
    test_dataset = WheatDiseaseDataset(
        data_dir=data_dir,
        split="test",
        transform=get_data_transforms(image_size, "valid"),
        class_to_idx=class_to_idx
    )
    
    # Create data loaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True
    )
    
    valid_loader = DataLoader(
        valid_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    print(f"Train samples: {len(train_dataset)}")
    print(f"Valid samples: {len(valid_dataset)}")
    print(f"Test samples: {len(test_dataset)}")
    print(f"Number of classes: {len(class_to_idx)}")
    
    return train_loader, valid_loader, test_loader, class_to_idx
