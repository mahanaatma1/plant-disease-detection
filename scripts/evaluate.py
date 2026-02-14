"""
Evaluation script for wheat disease detection model
"""
import argparse
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import torch
import torch.nn as nn
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np
import json

from scripts.model_builder import build_model
from scripts.dataset_loader import create_data_loaders


def evaluate_model(
    model_path: Path,
    data_dir: Path,
    batch_size: int = 32,
    device: str = "cpu"
):
    """
    Evaluate model on test set
    
    Args:
        model_path: Path to saved model
        data_dir: Directory containing test folder
        batch_size: Batch size for evaluation
        device: Device to use
    """
    device = torch.device(device if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    
    # Load model checkpoint
    print(f"\nLoading model from: {model_path}")
    checkpoint = torch.load(model_path, map_location=device)
    
    num_classes = checkpoint['num_classes']
    class_to_idx = checkpoint['class_to_idx']
    idx_to_class = {v: k for k, v in class_to_idx.items()}
    
    # Build model
    print("Building model...")
    model = build_model(num_classes=num_classes, pretrained=False)
    model.load_state_dict(checkpoint['model_state_dict'])
    model = model.to(device)
    model.eval()
    
    print(f"Model loaded from epoch {checkpoint['epoch']}")
    print(f"Validation accuracy during training: {checkpoint['valid_acc']:.2f}%")
    
    # Create test loader
    print("\nLoading test dataset...")
    _, _, test_loader, _ = create_data_loaders(
        data_dir=data_dir,
        batch_size=batch_size,
        num_workers=2,
        image_size=224
    )
    
    # Evaluate
    print("\nEvaluating on test set...")
    all_preds = []
    all_labels = []
    
    criterion = nn.CrossEntropyLoss()
    running_loss = 0.0
    correct = 0
    total = 0
    
    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(device)
            labels = labels.to(device)
            
            outputs = model(images)
            loss = criterion(outputs, labels)
            
            running_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
            all_preds.extend(predicted.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())
    
    test_loss = running_loss / len(test_loader)
    test_acc = 100 * correct / total
    
    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    print(f"Test Loss: {test_loss:.4f}")
    print(f"Test Accuracy: {test_acc:.2f}%")
    print(f"Correct: {correct}/{total}")
    
    # Classification report
    class_names = [idx_to_class[i] for i in range(num_classes)]
    print("\n" + "=" * 60)
    print("CLASSIFICATION REPORT")
    print("=" * 60)
    print(classification_report(
        all_labels,
        all_preds,
        target_names=class_names,
        digits=4
    ))
    
    # Confusion matrix
    cm = confusion_matrix(all_labels, all_preds)
    print("\n" + "=" * 60)
    print("CONFUSION MATRIX")
    print("=" * 60)
    print(f"\n{'':15}", end="")
    for i in range(min(10, num_classes)):  # Show first 10 classes
        print(f"{class_names[i][:10]:>12}", end="")
    print()
    
    for i in range(min(10, num_classes)):
        print(f"{class_names[i][:15]:15}", end="")
        for j in range(min(10, num_classes)):
            print(f"{cm[i][j]:12}", end="")
        print()
    
    # Per-class accuracy
    print("\n" + "=" * 60)
    print("PER-CLASS ACCURACY")
    print("=" * 60)
    per_class_acc = cm.diagonal() / cm.sum(axis=1)
    for i, class_name in enumerate(class_names):
        print(f"{class_name:25} {per_class_acc[i]*100:6.2f}%")
    
    # Save results
    results = {
        'test_loss': float(test_loss),
        'test_accuracy': float(test_acc),
        'per_class_accuracy': {class_names[i]: float(per_class_acc[i]*100) for i in range(num_classes)},
        'confusion_matrix': cm.tolist(),
        'class_names': class_names
    }
    
    results_path = model_path.parent / "evaluation_results.json"
    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved to: {results_path}")
    
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate wheat disease detection model")
    parser.add_argument("--model-path", type=str, required=True, help="Path to model file")
    parser.add_argument("--data-dir", type=str, default="data", help="Data directory")
    parser.add_argument("--batch-size", type=int, default=32, help="Batch size")
    parser.add_argument("--device", type=str, default="cpu", help="Device (cpu/cuda)")
    
    args = parser.parse_args()
    
    evaluate_model(
        model_path=Path(args.model_path),
        data_dir=Path(args.data_dir),
        batch_size=args.batch_size,
        device=args.device
    )

