"""
Dataset analysis script
Analyzes the wheat disease dataset structure and statistics
"""
import os
from pathlib import Path
from collections import defaultdict
from PIL import Image
import json


def analyze_dataset(data_dir: Path = Path("data")):
    """Analyze dataset structure and statistics"""
    
    print("=" * 60)
    print("Wheat Disease Dataset Analysis")
    print("=" * 60)
    print()
    
    # Find all class folders
    train_dir = data_dir / "train"
    valid_dir = data_dir / "valid"
    test_dir = data_dir / "test"
    
    # Get classes from train directory
    if not train_dir.exists():
        print(f"❌ Train directory not found: {train_dir}")
        return
    
    classes = [d.name for d in train_dir.iterdir() if d.is_dir()]
    classes.sort()
    
    print(f"📁 Found {len(classes)} classes:")
    print()
    
    # Statistics
    stats = {
        "classes": [],
        "total_images": 0,
        "train_images": 0,
        "valid_images": 0,
        "test_images": 0
    }
    
    # Analyze each class
    for class_name in classes:
        class_stats = {
            "name": class_name,
            "train_count": 0,
            "valid_count": 0,
            "test_count": 0,
            "total": 0
        }
        
        # Count train images
        train_class_dir = train_dir / class_name
        if train_class_dir.exists():
            train_images = list(train_class_dir.glob("*.png")) + \
                          list(train_class_dir.glob("*.jpg")) + \
                          list(train_class_dir.glob("*.jpeg"))
            class_stats["train_count"] = len(train_images)
        
        # Count valid images (check for different naming patterns)
        valid_patterns = [
            f"{class_name.lower().replace(' ', '_')}_valid",
            f"{class_name.lower().replace(' ', '_')}_test_valid",
            class_name.lower().replace(' ', '_')
        ]
        
        valid_count = 0
        for pattern in valid_patterns:
            valid_class_dir = valid_dir / pattern
            if valid_class_dir.exists():
                valid_images = list(valid_class_dir.glob("*.png")) + \
                              list(valid_class_dir.glob("*.jpg")) + \
                              list(valid_class_dir.glob("*.jpeg"))
                valid_count = len(valid_images)
                break
        
        class_stats["valid_count"] = valid_count
        
        # Count test images
        test_patterns = [
            f"{class_name.lower().replace(' ', '_')}_test",
            class_name.lower().replace(' ', '_')
        ]
        
        test_count = 0
        for pattern in test_patterns:
            test_class_dir = test_dir / pattern
            if test_class_dir.exists():
                test_images = list(test_class_dir.glob("*.png")) + \
                             list(test_class_dir.glob("*.jpg")) + \
                             list(test_class_dir.glob("*.jpeg"))
                test_count = len(test_images)
                break
        
        class_stats["test_count"] = test_count
        class_stats["total"] = class_stats["train_count"] + class_stats["valid_count"] + class_stats["test_count"]
        
        stats["classes"].append(class_stats)
        stats["train_images"] += class_stats["train_count"]
        stats["valid_images"] += class_stats["valid_count"]
        stats["test_images"] += class_stats["test_count"]
        stats["total_images"] += class_stats["total"]
        
        # Print class info
        print(f"  {class_name:30s} | Train: {class_stats['train_count']:4d} | "
              f"Valid: {class_stats['valid_count']:4d} | Test: {class_stats['test_count']:4d} | "
              f"Total: {class_stats['total']:4d}")
    
    print()
    print("=" * 60)
    print("Summary Statistics")
    print("=" * 60)
    print(f"Total Classes: {len(classes)}")
    print(f"Total Images: {stats['total_images']:,}")
    print(f"  - Train: {stats['train_images']:,} ({stats['train_images']/stats['total_images']*100:.1f}%)")
    print(f"  - Valid: {stats['valid_images']:,} ({stats['valid_images']/stats['total_images']*100:.1f}%)")
    print(f"  - Test: {stats['test_images']:,} ({stats['test_images']/stats['total_images']*100:.1f}%)")
    print()
    
    # Check for class imbalance
    train_counts = [c["train_count"] for c in stats["classes"]]
    min_count = min(train_counts)
    max_count = max(train_counts)
    imbalance_ratio = max_count / min_count if min_count > 0 else 0
    
    print("Class Balance:")
    print(f"  Min images per class: {min_count}")
    print(f"  Max images per class: {max_count}")
    print(f"  Imbalance ratio: {imbalance_ratio:.2f}x")
    
    if imbalance_ratio > 3:
        print("  ⚠️  Warning: Significant class imbalance detected!")
        print("     Consider using class weights during training.")
    else:
        print("  ✅ Class distribution is relatively balanced.")
    
    print()
    
    # Sample image analysis
    print("Sample Image Analysis:")
    sample_image = None
    for class_name in classes:
        train_class_dir = train_dir / class_name
        if train_class_dir.exists():
            images = list(train_class_dir.glob("*.png")) + list(train_class_dir.glob("*.jpg"))
            if images:
                try:
                    img = Image.open(images[0])
                    print(f"  {class_name}: {img.size[0]}x{img.size[1]}, Mode: {img.mode}")
                    sample_image = img
                except Exception as e:
                    print(f"  {class_name}: Error reading image - {e}")
                break
    
    print()
    
    # Save statistics to JSON
    output_file = data_dir / "dataset_stats.json"
    with open(output_file, "w") as f:
        json.dump(stats, f, indent=2)
    print(f"✅ Statistics saved to: {output_file}")
    
    return stats


if __name__ == "__main__":
    data_dir = Path("data")
    if not data_dir.exists():
        print(f"❌ Data directory not found: {data_dir}")
        print("Please make sure your dataset is in the 'data' folder.")
    else:
        stats = analyze_dataset(data_dir)

