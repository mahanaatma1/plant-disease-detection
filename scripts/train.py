"""
Training script for wheat disease detection model
"""
import argparse
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import torch
import torch.nn as nn
import torch.optim as optim
from torch.optim.lr_scheduler import StepLR, ReduceLROnPlateau
import time
from tqdm import tqdm
import json
import signal
import sys

from scripts.model_builder import build_model, count_parameters
from scripts.dataset_loader import create_data_loaders


def train_epoch(model, train_loader, criterion, optimizer, device):
    """Train for one epoch"""
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0
    
    pbar = tqdm(train_loader, desc="Training")
    for images, labels in pbar:
        images = images.to(device)
        labels = labels.to(device)
        
        # Forward pass
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        
        # Backward pass
        loss.backward()
        optimizer.step()
        
        # Statistics
        running_loss += loss.item()
        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
        
        # Update progress bar
        pbar.set_postfix({
            'loss': f'{running_loss / len(train_loader):.4f}',
            'acc': f'{100 * correct / total:.2f}%'
        })
    
    epoch_loss = running_loss / len(train_loader)
    epoch_acc = 100 * correct / total
    
    return epoch_loss, epoch_acc


def validate(model, valid_loader, criterion, device):
    """Validate model"""
    model.eval()
    running_loss = 0.0
    correct = 0
    total = 0
    
    with torch.no_grad():
        pbar = tqdm(valid_loader, desc="Validation")
        for images, labels in pbar:
            images = images.to(device)
            labels = labels.to(device)
            
            outputs = model(images)
            loss = criterion(outputs, labels)
            
            running_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
            pbar.set_postfix({
                'loss': f'{running_loss / len(valid_loader):.4f}',
                'acc': f'{100 * correct / total:.2f}%'
            })
    
    epoch_loss = running_loss / len(valid_loader)
    epoch_acc = 100 * correct / total
    
    return epoch_loss, epoch_acc


def train(
    data_dir: Path,
    num_epochs: int = 30,
    batch_size: int = 32,
    learning_rate: float = 0.001,
    device: str = "cpu",
    save_dir: Path = None,
    freeze_backbone_epochs: int = 5,
    resume_from: Path = None
):
    """
    Main training function
    
    Args:
        data_dir: Directory containing train/valid/test folders
        num_epochs: Number of training epochs
        batch_size: Batch size
        learning_rate: Initial learning rate
        device: Device to use ('cpu' or 'cuda')
        save_dir: Directory to save model
        freeze_backbone_epochs: Number of epochs to freeze backbone
    """
    # Setup device
    device = torch.device(device if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    
    # Create data loaders
    print("\nLoading datasets...")
    train_loader, valid_loader, test_loader, class_to_idx = create_data_loaders(
        data_dir=data_dir,
        batch_size=batch_size,
        num_workers=2,  # Reduce if you have memory issues
        image_size=224
    )
    
    num_classes = len(class_to_idx)
    print(f"\nNumber of classes: {num_classes}")
    
    # Build model
    print("\nBuilding model...")
    model = build_model(
        num_classes=num_classes,
        pretrained=True,
        freeze_backbone=True  # Start with frozen backbone
    )
    model = model.to(device)
    
    params = count_parameters(model)
    print(f"Trainable parameters: {params['trainable']:,}")
    
    # Loss and optimizer
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate, weight_decay=1e-4)
    scheduler = ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=3)
    
    # Training history
    history = {
        'train_loss': [],
        'train_acc': [],
        'valid_loss': [],
        'valid_acc': []
    }
    
    best_valid_acc = 0.0
    best_model_path = None
    start_epoch = 0
    
    if save_dir is None:
        save_dir = Path("models")
    save_dir.mkdir(exist_ok=True)
    
    # Resume from checkpoint if provided
    if resume_from is not None and resume_from.exists():
        print(f"\nResuming from checkpoint: {resume_from}")
        checkpoint = torch.load(resume_from, map_location=device)
        
        # Load model state
        model.load_state_dict(checkpoint['model_state_dict'])
        
        # Load optimizer state
        optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
        
        # Load training state
        # Checkpoint saves epoch as 1-indexed (epoch + 1), convert to 0-indexed for loop
        saved_epoch = checkpoint['epoch']  # 1-indexed (e.g., 7 means completed 7 epochs)
        start_epoch = saved_epoch  # Start from next epoch (0-indexed, e.g., 7 means "Epoch 8/30")
        best_valid_acc = checkpoint.get('best_valid_acc', checkpoint.get('valid_acc', 0.0))
        history = checkpoint.get('history', history)
        
        print(f"Resuming from epoch {saved_epoch}, best accuracy: {best_valid_acc:.2f}%")
        print(f"Training history: {len(history['train_loss'])} epochs completed")
        print(f"Continuing from epoch {saved_epoch + 1}...")
    else:
        if resume_from is not None:
            print(f"\n⚠️  Warning: Checkpoint file not found: {resume_from}")
            print("Starting training from scratch...")
    
    print(f"\nStarting training for {num_epochs} epochs...")
    if start_epoch > 0:
        print(f"Continuing from epoch {start_epoch + 1}/{num_epochs} (completed {start_epoch} epochs so far)")
    print("=" * 60)
    
    start_time = time.time()
    
    # Unfreeze backbone if we're resuming past the freeze epoch
    if start_epoch >= freeze_backbone_epochs:
        print("Backbone already unfrozen (resuming past freeze epoch)...")
        for param in model.features.parameters():
            param.requires_grad = True
    
    # Function to save checkpoint on interrupt
    def save_checkpoint_on_interrupt():
        """Save checkpoint when interrupted"""
        # Use the last completed epoch (start_epoch is updated after each epoch completes)
        last_completed_epoch = start_epoch if start_epoch > 0 else (len(history['train_loss']) if history['train_loss'] else 0)
        
        if last_completed_epoch > 0:  # Only save if we've completed at least one epoch
            checkpoint_path = save_dir / "checkpoint.pth"
            print(f"\n\n⚠️  Training interrupted! Saving checkpoint...")
            torch.save({
                'epoch': last_completed_epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'valid_acc': history['valid_acc'][-1] if history['valid_acc'] else 0.0,
                'class_to_idx': class_to_idx,
                'num_classes': num_classes,
                'history': history,
                'best_valid_acc': best_valid_acc
            }, checkpoint_path)
            print(f"✓ Checkpoint saved: {checkpoint_path}")
            print(f"✓ Best model: {best_model_path if best_model_path else 'Not saved yet'}")
            print(f"✓ Completed {last_completed_epoch} epochs")
            print(f"\nTo resume, run:")
            print(f"  python scripts/train.py --resume {checkpoint_path} --epochs {num_epochs}")
        else:
            print(f"\n\n⚠️  Training interrupted before completing any epoch.")
            print(f"No checkpoint to save. Best model: {best_model_path if best_model_path else 'Not saved yet'}")
    
    # Set up signal handler for graceful shutdown
    def signal_handler(sig, frame):
        save_checkpoint_on_interrupt()
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        for epoch in range(start_epoch, num_epochs):
            print(f"\nEpoch {epoch + 1}/{num_epochs}")
            print("-" * 60)
            
            # Unfreeze backbone after freeze_backbone_epochs
            if epoch == freeze_backbone_epochs:
                print("Unfreezing backbone for fine-tuning...")
                for param in model.features.parameters():
                    param.requires_grad = True
                # Use lower learning rate for fine-tuning
                optimizer = optim.Adam(model.parameters(), lr=learning_rate * 0.1, weight_decay=1e-4)
                scheduler = ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=3)
            
            # Train
            train_loss, train_acc = train_epoch(model, train_loader, criterion, optimizer, device)
            
            # Validate
            valid_loss, valid_acc = validate(model, valid_loader, criterion, device)
            
            # Update learning rate
            scheduler.step(valid_loss)
            
            # Save history
            history['train_loss'].append(train_loss)
            history['train_acc'].append(train_acc)
            history['valid_loss'].append(valid_loss)
            history['valid_acc'].append(valid_acc)
            
            # Save best model
            if valid_acc > best_valid_acc:
                best_valid_acc = valid_acc
                best_model_path = save_dir / "wheat_disease_model.pth"
                torch.save({
                    'epoch': epoch + 1,
                    'model_state_dict': model.state_dict(),
                    'optimizer_state_dict': optimizer.state_dict(),
                    'valid_acc': valid_acc,
                    'class_to_idx': class_to_idx,
                    'num_classes': num_classes,
                    'history': history
                }, best_model_path)
                print(f"\n✓ Best model saved! (Valid Acc: {valid_acc:.2f}%)")
            
            # Save checkpoint after each epoch (for resuming)
            checkpoint_path = save_dir / "checkpoint.pth"
            torch.save({
                'epoch': epoch + 1,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'valid_acc': valid_acc,
                'class_to_idx': class_to_idx,
                'num_classes': num_classes,
                'history': history,
                'best_valid_acc': best_valid_acc
            }, checkpoint_path)
            
            print(f"\nTrain Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%")
            print(f"Valid Loss: {valid_loss:.4f}, Valid Acc: {valid_acc:.2f}%")
            
            # Update start_epoch for checkpoint saving
            start_epoch = epoch + 1
    
    except KeyboardInterrupt:
        save_checkpoint_on_interrupt()
        sys.exit(0)
    
    elapsed_time = time.time() - start_time
    print("\n" + "=" * 60)
    print(f"Training completed in {elapsed_time / 60:.2f} minutes")
    print(f"Best validation accuracy: {best_valid_acc:.2f}%")
    
    # Save training history
    history_path = save_dir / "training_history.json"
    with open(history_path, 'w') as f:
        json.dump(history, f, indent=2)
    print(f"Training history saved to: {history_path}")
    
    # Save final model
    final_model_path = save_dir / "wheat_disease_model_final.pth"
    torch.save({
        'epoch': num_epochs,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict(),
        'valid_acc': valid_acc,
        'class_to_idx': class_to_idx,
        'num_classes': num_classes
    }, final_model_path)
    print(f"Final model saved to: {final_model_path}")
    
    return model, history


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train wheat disease detection model")
    parser.add_argument("--data-dir", type=str, default="data", help="Data directory")
    parser.add_argument("--epochs", type=int, default=30, help="Number of epochs")
    parser.add_argument("--batch-size", type=int, default=32, help="Batch size")
    parser.add_argument("--lr", type=float, default=0.001, help="Learning rate")
    parser.add_argument("--device", type=str, default="cpu", help="Device (cpu/cuda)")
    parser.add_argument("--save-dir", type=str, default="models", help="Model save directory")
    parser.add_argument("--freeze-epochs", type=int, default=5, help="Epochs to freeze backbone")
    parser.add_argument("--resume", type=str, default=None, help="Resume from checkpoint file")
    
    args = parser.parse_args()
    
    resume_path = Path(args.resume) if args.resume else None
    
    train(
        data_dir=Path(args.data_dir),
        num_epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.lr,
        device=args.device,
        save_dir=Path(args.save_dir),
        freeze_backbone_epochs=args.freeze_epochs,
        resume_from=resume_path
    )

