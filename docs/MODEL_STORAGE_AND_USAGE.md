# 📦 Model Storage & Usage Guide

## ✅ **Simple Answer:**

1. **Model is saved to**: `models/wheat_disease_model.pth`
2. **Training is ONE-TIME**: Train once, use forever!
3. **API loads automatically**: No need to retrain every time

---

## 📍 **Where Model is Stored**

### **Location:**
```
Plant/
└── models/
    ├── wheat_disease_model.pth        ← Main model (best one)
    ├── wheat_disease_model_final.pth   ← Final model (after all epochs)
    └── training_history.json          ← Training metrics
```

### **Path Details:**
- **Full path**: `D:\Project\Plant\models\wheat_disease_model.pth`
- **Size**: ~30-50 MB (small file!)
- **Format**: PyTorch checkpoint (.pth file)

---

## 🔄 **How It Works**

### **Training (ONE TIME):**

```bash
# Step 1: Train the model (ONCE)
python scripts/train.py --data-dir data --epochs 30

# This creates:
# models/wheat_disease_model.pth  ← Model saved here!
```

**What happens:**
1. Model trains on your dataset
2. Best model is automatically saved to `models/wheat_disease_model.pth`
3. Training takes 1-15 hours (depending on CPU/GPU)
4. **Done!** Model is saved permanently

---

### **Using the API (EVERY TIME):**

```bash
# Step 2: Start API (anytime, as many times as you want)
python run.py
```

**What happens:**
1. API starts
2. **Automatically loads** `models/wheat_disease_model.pth`
3. Model loads in 1-3 seconds (one-time per API start)
4. Ready to make predictions!

**You DON'T need to train again!** ✅

---

## 🎯 **Complete Workflow**

### **First Time Setup:**

```
1. Train model (ONCE)
   ↓
   python scripts/train.py
   ↓
   Model saved to: models/wheat_disease_model.pth
   ↓
   Training complete! (1-15 hours)
```

### **Every Time You Use API:**

```
1. Start API
   ↓
   python run.py
   ↓
   API loads model from: models/wheat_disease_model.pth
   ↓
   Ready in 2-5 seconds!
   ↓
   Make predictions via API
```

---

## 📋 **Detailed Explanation**

### **1. Training Process:**

When you run:
```bash
python scripts/train.py
```

**What happens:**
- Model trains on your dataset
- After each epoch, checks validation accuracy
- **Saves best model** to `models/wheat_disease_model.pth`
- Training completes
- **Model file is permanent** - stays on your computer

### **2. API Loading Process:**

When you run:
```bash
python run.py
```

**What happens:**
1. API starts
2. `ModelLoader` class checks: `models/wheat_disease_model.pth`
3. If file exists → Loads model (1-3 seconds)
4. Model stays in memory while API runs
5. Ready for predictions!

**Code location:**
- `app/models/model_loader.py` - Handles loading
- `app/config.py` - Defines model path: `MODEL_PATH = models/wheat_disease_model.pth`

---

## ❓ **Common Questions**

### **Q: Do I need to train every time I start the API?**
**A: NO!** Training is ONE-TIME. Once model is saved, API loads it automatically.

### **Q: Where is the model file?**
**A:** `models/wheat_disease_model.pth` in your project folder.

### **Q: What if I delete the model file?**
**A:** You'll need to train again. Keep the `.pth` file safe!

### **Q: Can I use the same model on different computers?**
**A: YES!** Copy the `models/wheat_disease_model.pth` file to another computer.

### **Q: How do I update the model?**
**A:** Train again with new data, and it will overwrite the old model.

### **Q: Does training run automatically when I start API?**
**A: NO!** Training and API are separate:
- Training: `python scripts/train.py` (one-time)
- API: `python run.py` (loads saved model)

---

## 🔍 **Check if Model Exists**

### **Windows:**
```powershell
# Check if model file exists
Test-Path models\wheat_disease_model.pth

# List model files
Get-ChildItem models\
```

### **Linux/Mac:**
```bash
# Check if model file exists
ls -lh models/wheat_disease_model.pth

# List model files
ls -lh models/
```

---

## 📊 **File Sizes**

| File | Size | Description |
|------|------|-------------|
| `wheat_disease_model.pth` | ~30-50 MB | Trained model (main file) |
| `wheat_disease_model_final.pth` | ~30-50 MB | Final epoch model |
| `training_history.json` | ~10-50 KB | Training metrics |

**Total**: ~60-100 MB (very small!)

---

## 🚀 **Quick Reference**

### **Train Model (ONE TIME):**
```bash
python scripts/train.py --data-dir data --epochs 30
```
**Result**: Model saved to `models/wheat_disease_model.pth`

### **Start API (ANYTIME):**
```bash
python run.py
```
**Result**: API loads model automatically, ready for predictions!

### **Check Model:**
```bash
# Windows
dir models\

# Linux/Mac
ls models/
```

---

## ✅ **Summary**

| Question | Answer |
|----------|--------|
| **Where is model stored?** | `models/wheat_disease_model.pth` |
| **Do I train every time?** | **NO!** Train once, use forever |
| **Does API auto-load?** | **YES!** Automatically loads saved model |
| **How long to load?** | 1-3 seconds (one-time per API start) |
| **Can I reuse model?** | **YES!** File is permanent |

---

## 🎯 **Bottom Line**

1. ✅ **Train ONCE**: `python scripts/train.py`
2. ✅ **Model saved**: `models/wheat_disease_model.pth`
3. ✅ **Use API ANYTIME**: `python run.py` (loads model automatically)
4. ✅ **No retraining needed**: Model stays saved!

**Training = ONE TIME**  
**Using API = ANYTIME**  
**Model = PERMANENT** ✅

