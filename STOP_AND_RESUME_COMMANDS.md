# 🛑 Stop & Resume Commands

## **How to Stop Training:**

### **In PowerShell/Terminal:**
```
Press: Ctrl + C
```

That's it! Just press `Ctrl + C` in the terminal where training is running.

---

## **How to Resume Training:**

### **After Stopping, Run This Command:**

```bash
python scripts/train.py --data-dir data --epochs 30 --resume models/checkpoint.pth
```

**Or shorter version:**
```bash
python scripts/train.py --resume models/checkpoint.pth --epochs 30
```

---

## **Step-by-Step:**

### **Step 1: Stop Training**
1. Go to the terminal where training is running
2. Press `Ctrl + C`
3. Training stops
4. ✅ Best model is saved: `models/wheat_disease_model.pth`
5. ✅ Checkpoint is saved: `models/checkpoint.pth`

### **Step 2: Resume Training (Later)**
1. Open terminal in project folder
2. Run:
   ```bash
   python scripts/train.py --resume models/checkpoint.pth --epochs 30
   ```
3. Training continues from where it stopped!

---

## **Full Command Examples:**

### **Resume with All Options:**
```bash
python scripts/train.py \
    --data-dir data \
    --epochs 30 \
    --batch-size 32 \
    --resume models/checkpoint.pth
```

### **Resume (Simple):**
```bash
python scripts/train.py --resume models/checkpoint.pth --epochs 30
```

---

## **What Happens:**

### **When You Stop (Ctrl + C):**
```
Training stops...
✓ Best model saved: models/wheat_disease_model.pth
✓ Checkpoint saved: models/checkpoint.pth
```

### **When You Resume:**
```
Resuming from checkpoint: models/checkpoint.pth
Resuming from epoch 7, best accuracy: 81.67%

Epoch 8/30
...
```

---

## **Quick Reference:**

| Action | Command |
|--------|---------|
| **Stop training** | `Ctrl + C` |
| **Resume training** | `python scripts/train.py --resume models/checkpoint.pth --epochs 30` |
| **Use saved model** | Model already at `models/wheat_disease_model.pth` |

---

## **Important Notes:**

1. ✅ **Best model is saved** - You can use it anytime
2. ✅ **Checkpoint is saved** - Can resume from here
3. ✅ **No data lost** - Everything is preserved

---

## **Example Workflow:**

### **Today:**
```bash
# Start training
python scripts/train.py --data-dir data --epochs 30

# Training runs... (epochs 1-7)
# Press Ctrl + C to stop
```

### **Tomorrow:**
```bash
# Resume from where you stopped
python scripts/train.py --resume models/checkpoint.pth --epochs 30

# Training continues from epoch 8!
```

---

## **Troubleshooting:**

### **If checkpoint not found:**
```bash
# Check if checkpoint exists
dir models\checkpoint.pth

# If not found, you can still use the best model:
# models/wheat_disease_model.pth (already saved!)
```

### **If you want to start fresh:**
```bash
# Don't use --resume flag
python scripts/train.py --data-dir data --epochs 30
```

---

## **Summary:**

**To Stop:**
```
Ctrl + C
```

**To Resume:**
```bash
python scripts/train.py --resume models/checkpoint.pth --epochs 30
```

**That's it!** ✅

