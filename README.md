# PhishGuard AI 🛡️
**AI-Powered Phishing URL and Multimedia Threat Detection & Prevention System**

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Project Status](https://img.shields.io/badge/status-In%20Development-yellow.svg)]()

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [AI Models](#ai-models)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Security](#security)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

---

## 🎯 Overview

**PhishGuard AI** is an intelligent cybersecurity application designed to detect and prevent phishing attacks through multi-modal AI analysis. The system combines Natural Language Processing (BERT), Computer Vision (CLIP), Optical Character Recognition (OCR), and QR code detection to analyze URLs, images, logos, and videos for potential phishing threats.

This project is developed as a third-year B.Tech Information Technology cybersecurity capstone project, demonstrating the application of cutting-edge AI/ML technologies in cybersecurity.

### Problem Statement

Phishing attacks continue to evolve, exploiting URLs, fake brand logos, QR codes, and multimedia content. Traditional rule-based detection systems struggle with sophisticated attacks. PhishGuard AI provides an AI-powered solution capable of analyzing multiple threat vectors simultaneously.

### Solution

PhishGuard AI provides:
- **BERT-based URL analysis** for text-pattern phishing detection
- **CLIP-based logo analysis** for brand impersonation detection
- **QR code extraction and analysis** for embedded URL threats
- **Video frame analysis** for multimedia phishing content
- **Unified threat scoring** combining multiple AI signals
- **Professional web dashboard** for security monitoring and reporting

---

## ✨ Features

### Core Detection Capabilities

- ✅ **URL Phishing Detection** - BERT-powered text analysis of suspicious URLs
- ✅ **Logo Authenticity Analysis** - CLIP-based brand impersonation detection
- ✅ **QR Code Scanning** - Extract and analyze URLs embedded in QR codes
- ✅ **Image Analysis** - OCR text extraction and visual threat detection
- ✅ **Video Analysis** - Frame-by-frame multimedia threat scanning
- ✅ **Unified Threat Scoring** - Weighted multi-signal threat assessment
- ✅ **Real-time Warnings** - Immediate security alerts and recommendations

### Web Application Features

- 📊 **Interactive Dashboard** - Real-time statistics and threat visualization
- 🔍 **Multiple Scanner Interfaces** - URL, Image, QR Code, and Video scanners
- 📜 **Scan History** - Complete audit trail of all security scans
- 📄 **Detailed Reports** - Downloadable JSON/PDF threat reports
- 🎨 **Cybersecurity-themed UI** - Professional dark theme interface
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile

---

## 🛠️ Technology Stack

### Backend
- **Language:** Python 3.9+
- **Framework:** Flask 3.0
- **Database:** SQLite 3
- **API:** RESTful architecture

### AI/ML Stack
- **NLP:** BERT (Hugging Face Transformers)
- **Vision:** OpenAI CLIP
- **Framework:** PyTorch 2.1+
- **ML Tools:** Scikit-learn, NumPy, Pandas

### Computer Vision
- **Image Processing:** OpenCV 4.9+
- **OCR:** Tesseract OCR + pytesseract
- **Image Utils:** Pillow (PIL)

### Frontend
- **HTML5** with Jinja2 templates
- **CSS3** (Custom cybersecurity theme)
- **JavaScript** (Vanilla JS + Chart.js)

### Development Tools
- **IDE:** Kiro IDE
- **Version Control:** Git + GitHub
- **Environment:** Python venv
- **Testing:** pytest

---

## 📁 Project Structure

```
PhishGuard-AI/
│
├── app/                          # Main application package
│   ├── __init__.py               # Flask app factory
│   ├── config.py                 # Configuration management
│   ├── routes/                   # Route handlers
│   ├── api/                      # REST API endpoints
│   ├── engines/                  # AI detection engines
│   │   ├── bert_detector.py      # BERT URL detection
│   │   ├── clip_analyzer.py      # CLIP image analysis
│   │   ├── ocr_extractor.py      # OCR text extraction
│   │   ├── qr_detector.py        # QR code detection
│   │   ├── video_analyzer.py     # Video frame analysis
│   │   ├── threat_scorer.py      # Unified threat scoring
│   │   └── prevention_engine.py  # Alert and prevention
│   ├── services/                 # Business logic
│   ├── repositories/             # Data access layer
│   ├── models/                   # Database models
│   ├── utils/                    # Utility functions
│   ├── templates/                # HTML templates
│   └── static/                   # CSS, JS, images
│
├── models/                       # Trained AI models
│   ├── bert/                     # Fine-tuned BERT model
│   └── clip/                     # CLIP model cache
│
├── data/                         # Data directory
│   ├── datasets/                 # Training datasets
│   ├── uploads/                  # Temporary uploads
│   └── reports/                  # Generated reports
│
├── training/                     # Model training scripts
│   ├── train_bert.py             # BERT training
│   ├── prepare_dataset.py        # Dataset preprocessing
│   └── evaluate_model.py         # Model evaluation
│
├── tests/                        # Unit and integration tests
├── scripts/                      # Utility scripts
├── docs/                         # Documentation
├── logs/                         # Application logs
│
├── requirements.txt              # Production dependencies
├── requirements-dev.txt          # Development dependencies
├── config.yaml                   # Application configuration
├── run.py                        # Application entry point
├── .gitignore                    # Git ignore rules
├── PROJECT_SPECIFICATION.md      # Complete project specification
└── README.md                     # This file
```

---

## 🚀 Installation

### Prerequisites

Before installing PhishGuard AI, ensure you have:

- **Python 3.9+** (Python 3.14 recommended)
- **Git** for version control
- **Tesseract OCR** (see installation below)
- **8GB+ RAM** for model inference
- **Windows 10/11, Linux, or macOS**

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/PhishGuard-AI.git
cd PhishGuard-AI
```

### Step 2: Create Virtual Environment

**Windows:**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Python Dependencies

```bash
# Install production dependencies
pip install -r requirements.txt

# Install development dependencies (optional)
pip install -r requirements-dev.txt
```

### Step 4: Install Tesseract OCR

**Windows:**
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer and note installation path (e.g., `C:\Program Files\Tesseract-OCR`)
3. Add Tesseract to system PATH

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

Verify installation:
```bash
tesseract --version
```

### Step 5: Download AI Models

```bash
# Run model download script (to be created in Phase 3)
python scripts/download_models.py
```

### Step 6: Initialize Database

```bash
# Create database and tables
python scripts/setup_db.py
```

### Step 7: Configure Application

Copy the example configuration:
```bash
cp config.example.yaml config.yaml
```

Edit `config.yaml` with your settings.

---

## ⚙️ Configuration

Create a `config.yaml` file in the root directory:

```yaml
app:
  secret_key: "your-secret-key-here-change-in-production"
  debug: false
  host: "127.0.0.1"
  port: 5000

database:
  path: "phishguard.db"

models:
  bert:
    model_path: "models/bert/"
    max_length: 128
    device: "cpu"
  
  clip:
    model_name: "ViT-B/32"
    device: "cpu"

security:
  max_upload_size: 104857600  # 100 MB
  rate_limit: "10 per minute"
  allowed_image_extensions: [".png", ".jpg", ".jpeg", ".gif", ".webp"]
  allowed_video_extensions: [".mp4", ".avi", ".mov", ".mkv"]

threat_scoring:
  weights:
    bert_prediction: 0.40
    clip_suspicion: 0.25
    url_features: 0.20
    ocr_keywords: 0.10
    qr_url: 0.05
  thresholds:
    safe: 30
    suspicious: 70

logging:
  level: "INFO"
  file: "logs/phishguard.log"
```

---

## 🎮 Usage

### Starting the Application

```bash
# Activate virtual environment (if not already activated)
# Windows:
venv\Scripts\Activate.ps1

# Linux/macOS:
source venv/bin/activate

# Run the application
python run.py
```

The application will start at: `http://localhost:5000`

### Web Interface

1. **Dashboard** - View statistics and recent scans
2. **URL Scanner** - Submit URLs for phishing analysis
3. **Image Scanner** - Upload images for logo/visual analysis
4. **QR Scanner** - Upload QR code images for analysis
5. **Video Scanner** - Upload videos for frame-by-frame analysis
6. **History** - View past scan results
7. **Reports** - Generate and download detailed reports

### API Usage

#### Scan a URL

```bash
curl -X POST http://localhost:5000/api/scan/url \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/login"}'
```

#### Upload Image for Analysis

```bash
curl -X POST http://localhost:5000/api/scan/image \
  -F "image=@screenshot.png"
```

#### Get Scan History

```bash
curl http://localhost:5000/api/history?limit=10
```

See [API Documentation](docs/API.md) for complete API reference.

---

## 🤖 AI Models

### BERT URL Detection Model

- **Base Model:** `bert-base-uncased`
- **Task:** 3-class classification (safe, suspicious, malicious)
- **Training Dataset:** 40,000+ phishing and benign URLs
- **Input:** URL text (max 128 tokens)
- **Output:** Classification + confidence score
- **Performance Target:** >90% F1-score

### CLIP Image Analysis

- **Model:** OpenAI CLIP ViT-B/32
- **Task:** Zero-shot image-text similarity
- **Use Case:** Logo authenticity, phishing page detection
- **Input:** 224x224 RGB images
- **Output:** Similarity scores to predefined prompts

### OCR (Tesseract)

- **Engine:** Tesseract 5.x
- **Language:** English (eng)
- **Use Case:** Extract text from images, detect URLs

### QR Code Detection

- **Library:** OpenCV QRCodeDetector
- **Use Case:** Detect and decode QR codes, extract URLs

---

## 📚 API Documentation

Complete API documentation is available in [docs/API.md](docs/API.md).

### Key Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/scan/url` | POST | Scan a URL for phishing |
| `/api/scan/image` | POST | Analyze an image |
| `/api/scan/qr` | POST | Scan QR code image |
| `/api/scan/video` | POST | Analyze video |
| `/api/history` | GET | Get scan history |
| `/api/reports/{id}` | GET | Download scan report |
| `/api/statistics` | GET | Get system statistics |

---

## 🧪 Testing

### Run All Tests

```bash
# Activate virtual environment
pytest tests/ -v
```

### Run with Coverage

```bash
pytest tests/ --cov=app --cov-report=html
```

### Run Specific Test Suite

```bash
# Unit tests only
pytest tests/test_bert_detector.py

# API tests only
pytest tests/test_api.py
```

---

## 🔒 Security

PhishGuard AI implements multiple security layers:

- ✅ **Input Validation** - All user inputs sanitized
- ✅ **File Upload Security** - Type, size, and content validation
- ✅ **SSRF Protection** - Blocks internal IP addresses
- ✅ **Rate Limiting** - Prevents abuse (10 requests/minute)
- ✅ **Secure Headers** - CSP, X-Frame-Options, X-Content-Type-Options
- ✅ **No Auto-Execution** - Uploaded files never executed
- ✅ **Temporary File Cleanup** - Secure file handling
- ✅ **Error Sanitization** - No sensitive data in error messages

### Security Best Practices

1. Never run with `debug=True` in production
2. Change default secret key in `config.yaml`
3. Use HTTPS in production deployment
4. Regularly update dependencies
5. Monitor logs for suspicious activity
6. Keep Tesseract OCR updated

---

## 🤝 Contributing

This is an academic project developed for educational purposes. Contributions are welcome!

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Install development dependencies (`pip install -r requirements-dev.txt`)
4. Make your changes
5. Run tests (`pytest`)
6. Run linting (`black . && flake8`)
7. Commit changes (`git commit -m 'Add amazing feature'`)
8. Push to branch (`git push origin feature/amazing-feature`)
9. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for all functions
- Maintain test coverage >70%

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Hugging Face** - For the Transformers library and pre-trained BERT models
- **OpenAI** - For the CLIP model
- **Tesseract OCR** - For optical character recognition
- **Flask Team** - For the excellent web framework
- **PhishTank, OpenPhish** - For phishing URL datasets
- **Academic Advisors** - For guidance and support

---

## 📞 Contact

**Project Maintainer:** [Your Name]  
**Email:** [your.email@example.com]  
**GitHub:** [@yourusername](https://github.com/yourusername)  
**Project Link:** [https://github.com/yourusername/PhishGuard-AI](https://github.com/yourusername/PhishGuard-AI)

---

## 📊 Project Status

**Current Phase:** Phase 1 - Project Setup ✅  
**Next Phase:** Phase 2 - Data Preparation

**Progress:** 
- [x] Project specification complete
- [x] Repository structure created
- [x] Dependencies defined
- [x] Documentation initialized
- [ ] Dataset collection
- [ ] Model training
- [ ] API implementation
- [ ] Frontend development
- [ ] Testing and deployment

---

## 📖 Additional Documentation

- [Project Specification](PROJECT_SPECIFICATION.md) - Complete technical specification
- [API Documentation](docs/API.md) - REST API reference
- [Model Training Guide](docs/MODEL_TRAINING.md) - How to train models
- [Deployment Guide](docs/DEPLOYMENT.md) - Production deployment
- [Contributing Guidelines](docs/CONTRIBUTING.md) - How to contribute

---

<div align="center">

**Built with ❤️ for Cybersecurity**

⭐ Star this repository if you find it helpful!

</div>
