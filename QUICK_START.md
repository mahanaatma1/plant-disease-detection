# 🚀 Quick Start Guide

## **Your Questions Answered:**

### **Q1: Where will the trained model be stored?**
**A:** `models/wheat_disease_model.pth` (in your project folder)

### **Q2: Do I need to train every time?**
**A: NO!** Train **ONCE**, then use the API anytime!

---

## 📋 **Simple Workflow**

### **Step 1: Train Model (ONE TIME ONLY)**

```bash
python scripts/train.py --data-dir data --epochs 30
```

**What happens:**
- ✅ Model trains on your dataset
- ✅ Saves to: `models/wheat_disease_model.pth`
- ✅ Takes 1-15 hours (depending on CPU/GPU)
- ✅ **Done! Model is saved permanently**

**After this, you NEVER need to train again!** ✅

---

### **Step 2: Use API (ANYTIME, AS MANY TIMES AS YOU WANT)**

```bash
python run.py
```

**What happens:**
- ✅ API starts
- ✅ **Automatically loads** `models/wheat_disease_model.pth`
- ✅ Ready in 2-5 seconds
- ✅ Make predictions via http://localhost:8000/docs

**You can start/stop API anytime - model stays saved!** ✅

---

## 📁 **File Structure**

```
Plant/
├── models/
│   └── wheat_disease_model.pth  ← Model saved here (after training)
│
├── scripts/
│   └── train.py                 ← Run this ONCE to train
│
└── run.py                       ← Run this ANYTIME to use API
```

---

## 🎯 **Visual Flow**

```
┌─────────────────────────────────────┐
│  TRAINING (ONE TIME)                │
│  python scripts/train.py            │
│         ↓                           │
│  Model trains...                    │
│         ↓                           │
│  SAVED: models/wheat_disease_model.pth │
│         ↓                           │
│  ✅ DONE! Model is permanent        │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  USING API (ANYTIME)                 │
│  python run.py                      │
│         ↓                           │
│  API loads: models/wheat_disease_model.pth │
│         ↓                           │
│  ✅ Ready! Make predictions          │
│         ↓                           │
│  Stop API (Ctrl+C)                   │
│         ↓                           │
│  Start again later → Model still there! │
└─────────────────────────────────────┘
```

---

## ✅ **Key Points**

1. **Training = ONE TIME**
   - Run `python scripts/train.py` once
   - Model saves to `models/wheat_disease_model.pth`
   - Takes hours, but only need to do it once

2. **API = ANYTIME**
   - Run `python run.py` whenever you want
   - Automatically loads saved model
   - Takes seconds to start

3. **Model = PERMANENT**
   - File stays on your computer
   - Don't delete `models/wheat_disease_model.pth`
   - Can copy to other computers

---

## 🔄 **Example Timeline**

```
Day 1:
  → Train model (8 hours on CPU)
  → Model saved to models/wheat_disease_model.pth
  → ✅ Done training!

Day 2:
  → Start API: python run.py
  → Model loads automatically
  → Make predictions
  → Stop API

Day 3:
  → Start API again: python run.py
  → Model loads automatically (same model!)
  → Make predictions
  → No training needed!

... (repeat as many times as you want)
```

---

## ❓ **FAQ**

**Q: What if I delete the model file?**  
A: You'll need to train again. Keep it safe!

**Q: Can I train again with new data?**  
A: Yes! Just run training again - it will overwrite the old model.

**Q: Does API train automatically?**  
A: NO! API only loads the saved model. Training is separate.

**Q: How do I know if model exists?**  
A: Check: `models/wheat_disease_model.pth` file exists

---

## 🎯 **Summary**

| Action | When | Command |
|--------|------|---------|
| **Train** | **ONCE** | `python scripts/train.py` |
| **Use API** | **ANYTIME** | `python run.py` |
| **Model Location** | **PERMANENT** | `models/wheat_disease_model.pth` |

**Train once → Use forever!** ✅

