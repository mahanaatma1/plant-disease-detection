# 🚀 Training Guide - Wheat Disease Detection

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Check Dataset

Your dataset is already in place:
- **Train**: 13,104 images across 15 classes
- **Valid**: 300 images (20 per class)
- **Test**: 750 images (50 per class)

### 3. Train the Model

#### Basic Training (CPU):
```bash
python scripts/train.py --data-dir data --epochs 30 --batch-size 32 --device cpu
```

#### With GPU (if available):
```bash
python scripts/train.py --data-dir data --epochs 30 --batch-size 32 --device cuda
```

#### Custom Parameters:
```bash
python scripts/train.py \
    --data-dir data \
    --epochs 30 \
    --batch-size 32 \
    --lr 0.001 \
    --device cpu \
    --freeze-epochs 5
```

### 4. Evaluate the Model

After training, evaluate on test set:

```bash
python scripts/evaluate.py --model-path models/wheat_disease_model.pth --data-dir data
```

---

## Training Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--data-dir` | `data` | Directory containing train/valid/test folders |
| `--epochs` | `30` | Number of training epochs |
| `--batch-size` | `32` | Batch size (reduce to 16 if memory issues) |
| `--lr` | `0.001` | Learning rate |
| `--device` | `cpu` | Device: `cpu` or `cuda` |
| `--freeze-epochs` | `5` | Epochs to freeze backbone (feature extraction) |

---

## Training Strategy

### Stage 1: Feature Extraction (First 5 epochs)
- Freeze EfficientNet backbone
- Train only classifier head
- Learning rate: 0.001

### Stage 2: Fine-tuning (Epochs 6-30)
- Unfreeze all layers
- Lower learning rate: 0.0001
- Learning rate scheduler reduces LR on plateau

---

## Expected Training Time

### On CPU:
- **Per epoch**: ~15-30 minutes
- **Total (30 epochs)**: ~8-15 hours

### On GPU:
- **Per epoch**: ~2-5 minutes
- **Total (30 epochs)**: ~1-2.5 hours

**Tip**: Train overnight or use Google Colab (free GPU)!

---

## Model Outputs

After training, you'll find:

1. **`models/wheat_disease_model.pth`** - Best model (highest validation accuracy)
2. **`models/wheat_disease_model_final.pth`** - Final model (after all epochs)
3. **`models/training_history.json`** - Training metrics

---

## Evaluation Results

After evaluation, you'll get:

1. **Test accuracy** - Overall performance
2. **Per-class accuracy** - Performance for each disease
3. **Confusion matrix** - Shows which diseases are confused
4. **Classification report** - Precision, recall, F1-score

---

## Troubleshooting

### Out of Memory Error:
```bash
# Reduce batch size
python scripts/train.py --batch-size 16
```

### Slow Training:
- Use GPU if available: `--device cuda`
- Reduce number of workers: Edit `train.py`, change `num_workers=2` to `num_workers=0`

### Model Not Improving:
- Increase epochs: `--epochs 50`
- Adjust learning rate: `--lr 0.0005`

---

## Next Steps After Training

1. ✅ Model is saved to `models/wheat_disease_model.pth`
2. ✅ Start API: `python run.py`
3. ✅ Test via Swagger UI: http://localhost:8000/docs
4. ✅ Upload test images and get predictions!

---

## Dataset Classes

Your model will detect these 15 classes:

1. Aphid
2. Black Rust
3. Blast
4. Brown Rust
5. Common Root Rot
6. Fusarium Head Blight
7. Healthy
8. Leaf Blight
9. Mildew
10. Mite
11. Septoria
12. Smut
13. Stem fly
14. Tan spot
15. Yellow Rust

---

## Tips

- ✅ **Monitor training**: Watch validation accuracy
- ✅ **Early stopping**: Model saves best version automatically
- ✅ **Use GPU**: Much faster (if available)
- ✅ **Check results**: Run evaluation after training
- ✅ **Test API**: Make sure predictions work!

**Ready to train!** 🎯

