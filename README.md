# Wheat Leaf Disease Detection API

A production-ready FastAPI application for detecting diseases in wheat leaf images using deep learning.

## 🏗️ Project Structure

```
Plant/
├── app/                      # Main application package
│   ├── __init__.py
│   ├── main.py              # FastAPI app initialization
│   ├── config.py            # Application settings
│   │
│   ├── api/                 # API layer
│   │   ├── __init__.py
│   │   └── routes/          # API endpoints
│   │       ├── __init__.py
│   │       ├── health.py    # Health check endpoints
│   │       └── detection.py # Disease detection endpoints
│   │
│   ├── core/                # Core components
│   │   ├── __init__.py
│   │   └── exceptions.py   # Custom exceptions
│   │
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   └── detection_service.py
│   │
│   ├── schemas/             # Pydantic models
│   │   ├── __init__.py
│   │   └── detection.py
│   │
│   ├── models/              # ML model handling
│   │   ├── __init__.py
│   │   └── model_loader.py
│   │
│   └── utils/               # Utilities
│       ├── __init__.py
│       └── image_processor.py
│
├── tests/                   # Test suite
│   ├── __init__.py
│   └── test_api.py
│
├── models/                  # Saved model files (gitignored)
│
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── .gitignore
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python run.py
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Access API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

### `GET /`
Root endpoint with API information

### `GET /health`
Health check endpoint

### `GET /diseases`
Get list of detectable wheat diseases

### `POST /detect`
Upload a wheat leaf image for disease detection

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: image file (JPEG, PNG, BMP)

**Response:**
```json
{
  "success": true,
  "disease": "Leaf Rust",
  "confidence": 0.9234,
  "description": "Detected: Leaf Rust",
  "image_info": {
    "format": "JPEG",
    "size": "512x512",
    "mode": "RGB"
  },
  "top_predictions": [
    {
      "name": "Leaf Rust",
      "confidence": 0.9234
    }
  ]
}
```

## 🧪 Testing

Run the test suite:
```bash
python tests/test_api.py
```

## ⚙️ Configuration

Configuration is managed in `app/config.py` using the `Settings` class. You can override settings using environment variables:

- `API_HOST`: API host (default: 0.0.0.0)
- `API_PORT`: API port (default: 8000)
- `API_RELOAD`: Enable auto-reload (default: true)
- `MODEL_DEVICE`: Device for model inference (default: cpu)

## 🔧 Architecture

### Separation of Concerns

- **API Layer** (`app/api/`): Handles HTTP requests/responses
- **Services** (`app/services/`): Business logic and orchestration
- **Models** (`app/models/`): ML model loading and inference
- **Schemas** (`app/schemas/`): Request/response validation
- **Core** (`app/core/`): Shared components (exceptions, etc.)
- **Utils** (`app/utils/`): Helper functions

### Key Features

- ✅ Clean, maintainable code structure
- ✅ Type hints throughout
- ✅ Proper error handling
- ✅ Request/response validation with Pydantic
- ✅ Configuration management
- ✅ Ready for model integration

## 📋 Next Steps

1. ✅ Professional project structure created
2. ⏳ Download and prepare dataset
3. ⏳ Train ML model (CNN, ResNet, EfficientNet, etc.)
4. ⏳ Save model to `models/` directory
5. ⏳ Update `app/models/model_loader.py` with actual model loading
6. ⏳ Update `app/config.py` with actual disease classes from dataset
7. ⏳ Test with real images

## 📦 Dependencies

- `fastapi`: Web framework
- `uvicorn`: ASGI server
- `torch`: PyTorch for deep learning
- `torchvision`: Computer vision utilities
- `Pillow`: Image processing
- `numpy`: Numerical operations
- `pydantic`: Data validation

## 📝 License

MIT
