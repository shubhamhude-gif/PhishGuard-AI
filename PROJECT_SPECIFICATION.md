# PhishGuard AI - Complete Project Specification
**AI-Powered Phishing URL and Multimedia Threat Detection & Prevention System**

**Version:** 1.0  
**Date:** December 2024  
**Project Type:** Third-Year B.Tech Information Technology Cybersecurity Project  
**Document Status:** Final Specification

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Project Overview](#2-project-overview)
3. [Functional Requirements](#3-functional-requirements)
4. [Non-Functional Requirements](#4-non-functional-requirements)
5. [System Architecture](#5-system-architecture)
6. [Module Specifications](#6-module-specifications)
7. [Database Design](#7-database-design)
8. [API Design](#8-api-design)
9. [Dataset Strategy](#9-dataset-strategy)
10. [Model Training Strategy](#10-model-training-strategy)
11. [Security Considerations](#11-security-considerations)
12. [Testing Strategy](#12-testing-strategy)
13. [Development Tasks](#13-development-tasks)
14. [Acceptance Criteria](#14-acceptance-criteria)
15. [Project Timeline](#15-project-timeline)
16. [Risk Assessment](#16-risk-assessment)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Project Purpose

PhishGuard AI is an intelligent cybersecurity application designed to detect and prevent phishing attacks through multi-modal AI analysis. The system combines Natural Language Processing (BERT), Computer Vision (CLIP), OCR, and QR code detection to analyze URLs, images, logos, and videos for potential phishing threats.

### 1.2 Problem Statement

Phishing attacks continue to evolve, exploiting URLs, fake brand logos, QR codes, and multimedia content. Traditional rule-based detection systems struggle with sophisticated attacks. An AI-powered system capable of analyzing multiple threat vectors simultaneously is needed.

### 1.3 Solution Overview

PhishGuard AI provides:
- **BERT-based URL analysis** for text-pattern phishing detection
- **CLIP-based logo analysis** for brand impersonation detection
- **QR code extraction and analysis** for embedded URL threats
- **Video frame analysis** for multimedia phishing content
- **Unified threat scoring** combining multiple AI signals
- **Professional web dashboard** for security monitoring and reporting

### 1.4 Target Users

- Cybersecurity professionals
- IT administrators
- Security-conscious organizations
- Educational institutions
- Individual users seeking URL verification

### 1.5 Key Success Metrics

- Accurate phishing URL detection (target: >90% F1-score on test set)
- Real-time analysis response (<5 seconds per scan)
- Low false positive rate (<5% on benign samples)
- Comprehensive threat reporting
- Maintainable and extensible codebase

---

## 2. PROJECT OVERVIEW

### 2.1 Technology Stack

#### Backend
- **Language:** Python 3.9+
- **Framework:** Flask 3.0+
- **Database:** SQLite 3
- **API Architecture:** RESTful API

#### AI/ML Stack
- **NLP Framework:** Hugging Face Transformers
- **Model - Text:** BERT (bert-base-uncased or domain-specific variant)
- **Model - Vision:** OpenAI CLIP (ViT-B/32 or ViT-L/14)
- **Deep Learning:** PyTorch 2.0+
- **ML Utilities:** Scikit-learn, NumPy, Pandas

#### Computer Vision
- **Image Processing:** OpenCV 4.8+
- **OCR Engine:** Tesseract OCR + pytesseract
- **Image Utilities:** Pillow (PIL)
- **QR Detection:** OpenCV QRCodeDetector

#### Frontend
- **Markup:** HTML5
- **Styling:** CSS3 (custom cybersecurity theme)
- **Scripting:** Vanilla JavaScript
- **Charts:** Chart.js or D3.js
- **Responsive Design:** CSS Grid/Flexbox

#### Development Tools
- **IDE:** Kiro IDE
- **Version Control:** Git + GitHub
- **Environment:** Python virtual environment (venv)
- **Package Management:** pip
- **Testing:** pytest, unittest
- **Code Quality:** pylint, black (formatter)

### 2.2 Project Scope

#### In Scope
- URL phishing detection using BERT
- Logo/image analysis using CLIP
- QR code detection and URL extraction
- Video frame-based analysis
- Threat scoring and classification engine
- Web dashboard with scan history
- SQLite database for persistence
- Security warnings and recommendations
- Downloadable scan reports
- Local deployment

#### Out of Scope
- Real-time browser extension
- Mobile applications
- Enterprise SSO integration
- Cloud deployment infrastructure
- Real-time URL blocking at network level
- Automated takedown requests
- Large-scale distributed scanning
- Multi-tenancy support

### 2.3 Assumptions

1. Users will manually submit URLs, images, or videos for analysis
2. Uploaded content will not exceed reasonable size limits (images <10MB, videos <100MB)
3. Models will run on CPU (GPU acceleration optional)
4. Internet connectivity available for initial model downloads
5. Tesseract OCR will be installed separately on deployment systems
6. Users understand AI model limitations and uncertainty

### 2.4 Dependencies

- Pre-trained BERT and CLIP models from Hugging Face/OpenAI
- Labeled phishing URL dataset (e.g., PhishTank, OpenPhish, UCI Phishing URLs)
- Logo dataset for brand impersonation detection
- Tesseract OCR installation
- Python dependencies via requirements.txt

---

## 3. FUNCTIONAL REQUIREMENTS

### 3.1 Core Detection Modules

#### FR-1: BERT-Based URL Detection Module

**FR-1.1:** System shall accept URL input from user via web form  
**FR-1.2:** System shall validate URL format before processing  
**FR-1.3:** System shall preprocess URL text (lowercase, tokenization, padding)  
**FR-1.4:** System shall tokenize URL using BERT tokenizer (max length: 128 tokens)  
**FR-1.5:** System shall process URL through fine-tuned BERT classification model  
**FR-1.6:** System shall output classification: Safe, Suspicious, or Malicious  
**FR-1.7:** System shall generate confidence score (0-100%)  
**FR-1.8:** System shall extract URL features:
- URL length
- Number of special characters (-, _, @, ?, &, =)
- Presence of IP address instead of domain
- Subdomain count
- Presence of phishing-related keywords (login, verify, secure, account, update, confirm, banking)
- HTTPS vs HTTP
- Port number presence
- URL shortener detection

**FR-1.9:** System shall explain detected indicators in natural language  
**FR-1.10:** System shall store scan results in database

#### FR-2: CLIP-Based Logo Detection Module

**FR-2.1:** System shall accept image uploads (PNG, JPG, JPEG, GIF, WEBP)  
**FR-2.2:** System shall validate file type and size (<10MB)  
**FR-2.3:** System shall preprocess images (resize, normalize)  
**FR-2.4:** System shall extract image embeddings using CLIP vision encoder  
**FR-2.5:** System shall extract text embeddings for brand-related prompts:
- "a legitimate [brand] logo"
- "a fake logo"
- "a phishing website screenshot"
- "a suspicious login page"

**FR-2.6:** System shall compute cosine similarity between image and text embeddings  
**FR-2.7:** System shall generate suspicion score based on similarity patterns  
**FR-2.8:** System shall detect potential brand impersonation indicators  
**FR-2.9:** System shall display analysis results with confidence intervals  
**FR-2.10:** System shall acknowledge uncertainty when confidence is low (<60%)

#### FR-3: OCR Text Extraction Module

**FR-3.1:** System shall extract text from uploaded images using Tesseract OCR  
**FR-3.2:** System shall preprocess images for OCR (grayscale, thresholding, denoising)  
**FR-3.3:** System shall detect URLs within extracted text  
**FR-3.4:** System shall detect phishing-related keywords in extracted text  
**FR-3.5:** System shall pass extracted URLs to BERT detection module  
**FR-3.6:** System shall display extracted text alongside image analysis

#### FR-4: QR Code Detection Module

**FR-4.1:** System shall detect QR codes in uploaded images using OpenCV  
**FR-4.2:** System shall decode QR code content  
**FR-4.3:** System shall extract URLs from QR code data  
**FR-4.4:** System shall pass extracted URLs to BERT detection module  
**FR-4.5:** System shall display QR code location and decoded content  
**FR-4.6:** System shall handle multiple QR codes in single image  
**FR-4.7:** System shall report if QR code is unreadable or corrupted

#### FR-5: Video Analysis Module

**FR-5.1:** System shall accept video uploads (MP4, AVI, MOV, MKV)  
**FR-5.2:** System shall validate video file format and size (<100MB)  
**FR-5.3:** System shall extract frames at configurable intervals (default: 1 frame/second)  
**FR-5.4:** System shall analyze each frame for:
- Logos (CLIP analysis)
- QR codes
- Text (OCR)
- URLs in extracted text

**FR-5.5:** System shall aggregate frame-level detections into video-level report  
**FR-5.6:** System shall timestamp each detection  
**FR-5.7:** System shall generate video analysis summary with highest-risk findings  
**FR-5.8:** System shall acknowledge that only sampled frames are analyzed

#### FR-6: Unified Threat Scoring Engine

**FR-6.1:** System shall combine signals from all active detection modules  
**FR-6.2:** System shall compute weighted threat score (0-100):
- BERT URL prediction: 40% weight
- CLIP logo suspicion: 25% weight
- URL structural features: 20% weight
- OCR keyword detection: 10% weight
- QR code embedded URL: 5% weight

**FR-6.3:** System shall classify final threat level:
- Safe: 0-30
- Suspicious: 31-70
- Malicious: 71-100

**FR-6.4:** System shall provide separate confidence score for overall assessment  
**FR-6.5:** System shall list all contributing indicators with individual weights  
**FR-6.6:** System shall avoid double-counting correlated indicators  
**FR-6.7:** System shall handle missing module data gracefully (not treat as safe signal)  
**FR-6.8:** System shall allow configurable thresholds via configuration file

#### FR-7: Prevention and Alert Module

**FR-7.1:** System shall display warning banner for Suspicious classification  
**FR-7.2:** System shall display critical alert for Malicious classification  
**FR-7.3:** System shall provide security recommendations based on threat type:
- Do not enter credentials
- Verify sender identity
- Contact official support channels
- Report suspicious content

**FR-7.4:** System shall not automatically visit or execute suspicious URLs  
**FR-7.5:** System shall allow users to report false positives  
**FR-7.6:** System shall maintain scan history for user review  
**FR-7.7:** System shall generate downloadable PDF/JSON reports

### 3.2 Web Application Features

#### FR-8: Dashboard

**FR-8.1:** System shall display statistics:
- Total scans performed
- URLs scanned (Safe/Suspicious/Malicious counts)
- Images analyzed
- Videos analyzed
- QR codes detected

**FR-8.2:** System shall display threat distribution chart  
**FR-8.3:** System shall show recent scan activity (last 10 scans)  
**FR-8.4:** System shall display timeline chart of scans over time  
**FR-8.5:** System shall provide quick-access scan buttons

#### FR-9: URL Scanner Page

**FR-9.1:** System shall provide URL input text field  
**FR-9.2:** System shall provide "Scan URL" button  
**FR-9.3:** System shall display loading indicator during analysis  
**FR-9.4:** System shall display scan results:
- Threat classification (color-coded badge)
- Overall threat score (0-100)
- Confidence score (0-100%)
- BERT prediction
- URL features analysis
- Detected indicators list
- Security recommendations

**FR-9.5:** System shall provide "Scan Another URL" option  
**FR-9.6:** System shall allow copying of report

#### FR-10: Image/Logo Scanner Page

**FR-10.1:** System shall provide image upload interface (drag-drop + file picker)  
**FR-10.2:** System shall display image preview before analysis  
**FR-10.3:** System shall show analysis progress  
**FR-10.4:** System shall display results:
- CLIP similarity scores
- OCR extracted text
- Detected URLs in image
- Logo suspicion score
- Overall threat assessment

**FR-10.5:** System shall display detected QR codes (if present)

#### FR-11: QR Code Scanner Page

**FR-11.1:** System shall provide dedicated QR code upload interface  
**FR-11.2:** System shall display detected QR codes with bounding boxes  
**FR-11.3:** System shall display decoded QR content  
**FR-11.4:** System shall analyze embedded URLs  
**FR-11.5:** System shall display URL threat assessment

#### FR-12: Video Scanner Page

**FR-12.1:** System shall provide video upload interface  
**FR-12.2:** System shall display upload progress  
**FR-12.3:** System shall show frame extraction progress  
**FR-12.4:** System shall display analysis progress (frames analyzed)  
**FR-12.5:** System shall display results:
- Total frames analyzed
- Detections per frame (timeline)
- Highest-risk frames (thumbnails)
- Aggregated threat score
- Detailed findings list

**FR-12.6:** System shall allow downloading video analysis report

#### FR-13: Scan History Page

**FR-13.1:** System shall display table of past scans:
- Scan ID
- Timestamp
- Scan type (URL/Image/Video/QR)
- Input summary (truncated URL or filename)
- Threat classification
- Threat score
- Actions (view details, download report)

**FR-13.2:** System shall provide search/filter functionality  
**FR-13.3:** System shall provide sorting by date, score, type  
**FR-13.4:** System shall provide pagination (20 results per page)  
**FR-13.5:** System shall allow bulk delete of old scans

#### FR-14: Reports Page

**FR-14.1:** System shall display detailed scan report when selected from history  
**FR-14.2:** System shall show all detection module outputs  
**FR-14.3:** System shall provide export options:
- PDF report
- JSON data export
- CSV summary

**FR-14.4:** System shall include timestamp, scan ID, and system version in reports

### 3.3 Database Operations

#### FR-15: Data Persistence

**FR-15.1:** System shall store scan metadata in SQLite database  
**FR-15.2:** System shall store scan results permanently until manually deleted  
**FR-15.3:** System shall not store uploaded file content (only metadata and analysis results)  
**FR-15.4:** System shall store timestamps in UTC  
**FR-15.5:** System shall maintain referential integrity between tables  
**FR-15.6:** System shall provide database migration mechanism for schema updates

---

## 4. NON-FUNCTIONAL REQUIREMENTS

### 4.1 Performance Requirements

**NFR-1:** System shall complete URL scan in <2 seconds (95th percentile)  
**NFR-2:** System shall complete image scan in <5 seconds (95th percentile)  
**NFR-3:** System shall complete video scan in <30 seconds for 30-second video at 1 FPS sampling  
**NFR-4:** System shall support concurrent requests (minimum 5 simultaneous scans)  
**NFR-5:** System shall load dashboard in <1 second  
**NFR-6:** Models shall fit in 8GB RAM for CPU inference  
**NFR-7:** System shall handle 1000 scans/day without performance degradation

### 4.2 Security Requirements

**NFR-8:** System shall validate all file uploads (type, size, content)  
**NFR-9:** System shall sanitize all user inputs to prevent injection attacks  
**NFR-10:** System shall implement CSRF protection on all forms  
**NFR-11:** System shall use secure file handling (temporary files cleaned after use)  
**NFR-12:** System shall not execute uploaded files  
**NFR-13:** System shall implement rate limiting (10 requests/minute per IP)  
**NFR-14:** System shall validate URLs to prevent SSRF attacks (block internal IPs, localhost)  
**NFR-15:** System shall not automatically visit suspicious URLs  
**NFR-16:** System shall store no sensitive user data (no passwords, no PII)  
**NFR-17:** System shall implement secure headers (CSP, X-Frame-Options, X-Content-Type-Options)  
**NFR-18:** System shall sanitize error messages (no stack traces in production)

### 4.3 Usability Requirements

**NFR-19:** System shall provide intuitive navigation with clear labels  
**NFR-20:** System shall display loading indicators for all long-running operations  
**NFR-21:** System shall provide helpful error messages with recovery suggestions  
**NFR-22:** System shall use color-coding for threat levels (green/yellow/red)  
**NFR-23:** System shall be responsive (desktop, tablet, mobile)  
**NFR-24:** System shall display confidence scores to indicate uncertainty  
**NFR-25:** System shall provide help text and tooltips for technical terms

### 4.4 Reliability Requirements

**NFR-26:** System shall handle model loading failures gracefully  
**NFR-27:** System shall provide fallback when individual modules fail  
**NFR-28:** System shall log errors for debugging  
**NFR-29:** System shall recover from database connection issues  
**NFR-30:** System shall validate data integrity before saving to database

### 4.5 Maintainability Requirements

**NFR-31:** Code shall follow PEP 8 style guidelines  
**NFR-32:** System shall use modular architecture with clear separation of concerns  
**NFR-33:** System shall include inline documentation and docstrings  
**NFR-34:** System shall provide configuration file for adjustable parameters  
**NFR-35:** System shall include logging at appropriate levels (DEBUG, INFO, WARNING, ERROR)  
**NFR-36:** System shall maintain test coverage >70%

### 4.6 Portability Requirements

**NFR-37:** System shall run on Windows, Linux, and macOS  
**NFR-38:** System shall use Python virtual environment for dependency isolation  
**NFR-39:** System shall document all external dependencies (Tesseract OCR)  
**NFR-40:** System shall provide setup instructions for different platforms

### 4.7 Scalability Requirements

**NFR-41:** System architecture shall support migration to PostgreSQL  
**NFR-42:** System shall allow model swapping without code changes  
**NFR-43:** System shall support asynchronous task processing (future: Celery)  
**NFR-44:** Database schema shall support partitioning for large datasets

---

## 5. SYSTEM ARCHITECTURE

### 5.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     WEB BROWSER (CLIENT)                     │
│                     HTML5 + CSS3 + JS                        │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP/HTTPS
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                   FLASK WEB APPLICATION                      │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │            PRESENTATION LAYER (Routes)             │    │
│  │  - Dashboard Route                                  │    │
│  │  - URL Scanner Route                                │    │
│  │  - Image Scanner Route                              │    │
│  │  - QR Scanner Route                                 │    │
│  │  - Video Scanner Route                              │    │
│  │  - History Route                                    │    │
│  │  - Reports Route                                    │    │
│  └────────────────────┬───────────────────────────────┘    │
│                       │                                      │
│  ┌────────────────────▼───────────────────────────────┐    │
│  │            REST API LAYER (Controllers)            │    │
│  │  - /api/scan/url                                    │    │
│  │  - /api/scan/image                                  │    │
│  │  - /api/scan/qr                                     │    │
│  │  - /api/scan/video                                  │    │
│  │  - /api/history                                     │    │
│  │  - /api/reports/<id>                                │    │
│  └────────────────────┬───────────────────────────────┘    │
│                       │                                      │
│  ┌────────────────────▼───────────────────────────────┐    │
│  │          BUSINESS LOGIC LAYER (Services)           │    │
│  │                                                      │    │
│  │  ┌──────────────────────────────────────────────┐  │    │
│  │  │      AI DETECTION ENGINE (Core Logic)        │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  BERT URL Detection Module          │   │  │    │
│  │  │  │  - URL preprocessing                │   │  │    │
│  │  │  │  - BERT tokenization                │   │  │    │
│  │  │  │  - Model inference                  │   │  │    │
│  │  │  │  - Feature extraction               │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  CLIP Image Analysis Module         │   │  │    │
│  │  │  │  - Image preprocessing              │   │  │    │
│  │  │  │  - CLIP embedding extraction        │   │  │    │
│  │  │  │  - Similarity computation           │   │  │    │
│  │  │  │  - Logo suspicion scoring           │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  OCR Text Extraction Module         │   │  │    │
│  │  │  │  - Image preprocessing for OCR      │   │  │    │
│  │  │  │  - Tesseract OCR execution          │   │  │    │
│  │  │  │  - Text parsing and URL extraction  │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  QR Code Detection Module           │   │  │    │
│  │  │  │  - QR detection (OpenCV)            │   │  │    │
│  │  │  │  - QR decoding                      │   │  │    │
│  │  │  │  - URL extraction                   │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  Video Analysis Module              │   │  │    │
│  │  │  │  - Frame extraction                 │   │  │    │
│  │  │  │  - Frame analysis (CLIP + OCR + QR) │   │  │    │
│  │  │  │  - Results aggregation              │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  Unified Threat Scoring Engine      │   │  │    │
│  │  │  │  - Signal aggregation               │   │  │    │
│  │  │  │  - Weighted score calculation       │   │  │    │
│  │  │  │  - Threat classification            │   │  │    │
│  │  │  │  - Confidence computation           │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  │  ┌─────────────────────────────────────┐   │  │    │
│  │  │  │  Prevention & Alert Engine          │   │  │    │
│  │  │  │  - Warning generation               │   │  │    │
│  │  │  │  - Recommendation system            │   │  │    │
│  │  │  │  - Report generation                │   │  │    │
│  │  │  └─────────────────────────────────────┘   │  │    │
│  │  │                                              │  │    │
│  │  └──────────────────────────────────────────────┘  │    │
│  │                                                      │    │
│  │  ┌──────────────────────────────────────────────┐  │    │
│  │  │         UTILITY SERVICES                     │  │    │
│  │  │  - File upload handler                       │  │    │
│  │  │  - Validation service                        │  │    │
│  │  │  - Configuration manager                     │  │    │
│  │  │  - Logging service                           │  │    │
│  │  └──────────────────────────────────────────────┘  │    │
│  │                                                      │    │
│  └──────────────────────┬───────────────────────────────┘    │
│                         │                                    │
│  ┌──────────────────────▼───────────────────────────────┐    │
│  │          DATA ACCESS LAYER (Repositories)            │    │
│  │  - ScanRepository                                     │    │
│  │  - ResultRepository                                   │    │
│  │  - ReportRepository                                   │    │
│  └──────────────────────┬───────────────────────────────┘    │
│                         │                                    │
└─────────────────────────┼────────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────┐
│                   SQLITE DATABASE                        │
│                                                          │
│  Tables:                                                 │
│  - scan_history                                          │
│  - url_scan_results                                      │
│  - image_scan_results                                    │
│  - video_scan_results                                    │
│  - qr_scan_results                                       │
│  - threat_reports                                        │
│  - detection_indicators                                  │
└──────────────────────────────────────────────────────────┘

EXTERNAL DEPENDENCIES:
┌─────────────────────────┐  ┌──────────────────────────┐
│  Hugging Face Models    │  │   OpenAI CLIP Model      │
│  - BERT Tokenizer       │  │   - Vision Encoder       │
│  - BERT Model           │  │   - Text Encoder         │
└─────────────────────────┘  └──────────────────────────┘

┌─────────────────────────┐
│   Tesseract OCR Engine  │
│   (External Binary)     │
└─────────────────────────┘
```

### 5.2 Component Architecture

#### 5.2.1 Presentation Layer
- **Responsibility:** Handle HTTP requests, render templates, serve static files
- **Technologies:** Flask routes, Jinja2 templates, HTML/CSS/JS
- **Key Components:**
  - Route handlers (`app.py` or `routes/`)
  - Template files (`templates/`)
  - Static assets (`static/css/`, `static/js/`, `static/images/`)

#### 5.2.2 API Layer
- **Responsibility:** Expose RESTful endpoints, request validation, response formatting
- **Technologies:** Flask blueprints, JSON
- **Key Components:**
  - API blueprints (`api/`)
  - Request validators
  - Response serializers

#### 5.2.3 Business Logic Layer
- **Responsibility:** Core application logic, AI model orchestration, threat analysis
- **Technologies:** Python modules, PyTorch, Transformers
- **Key Components:**
  - Detection engines (`engines/`)
  - Service classes (`services/`)
  - Scoring algorithms

#### 5.2.4 Data Access Layer
- **Responsibility:** Database operations, query execution, ORM
- **Technologies:** SQLAlchemy (optional) or raw SQL
- **Key Components:**
  - Repository classes (`repositories/`)
  - Database models (`models/`)
  - Migration scripts

#### 5.2.5 Data Layer
- **Responsibility:** Persistent data storage
- **Technologies:** SQLite
- **Key Components:**
  - Database file (`phishguard.db`)
  - Schema definitions

### 5.3 Directory Structure

```
PhishGuard-AI/
│
├── app/                          # Main application package
│   ├── __init__.py               # Flask app factory
│   ├── config.py                 # Configuration management
│   │
│   ├── routes/                   # Route handlers (blueprints)
│   │   ├── __init__.py
│   │   ├── dashboard.py          # Dashboard routes
│   │   ├── scanner.py            # Scanner page routes
│   │   ├── history.py            # History routes
│   │   └── reports.py            # Report routes
│   │
│   ├── api/                      # REST API endpoints
│   │   ├── __init__.py
│   │   ├── url_api.py            # URL scan API
│   │   ├── image_api.py          # Image scan API
│   │   ├── qr_api.py             # QR scan API
│   │   ├── video_api.py          # Video scan API
│   │   └── history_api.py        # History API
│   │
│   ├── engines/                  # AI detection engines
│   │   ├── __init__.py
│   │   ├── bert_detector.py      # BERT URL detection
│   │   ├── clip_analyzer.py      # CLIP image analysis
│   │   ├── ocr_extractor.py      # OCR text extraction
│   │   ├── qr_detector.py        # QR code detection
│   │   ├── video_analyzer.py     # Video frame analysis
│   │   ├── threat_scorer.py      # Unified threat scoring
│   │   └── prevention_engine.py  # Alert and prevention
│   │
│   ├── services/                 # Business logic services
│   │   ├── __init__.py
│   │   ├── url_service.py        # URL scanning orchestration
│   │   ├── image_service.py      # Image scanning orchestration
│   │   ├── video_service.py      # Video scanning orchestration
│   │   ├── report_service.py     # Report generation
│   │   └── validation_service.py # Input validation
│   │
│   ├── repositories/             # Data access layer
│   │   ├── __init__.py
│   │   ├── scan_repository.py    # Scan CRUD operations
│   │   ├── result_repository.py  # Result storage
│   │   └── report_repository.py  # Report persistence
│   │
│   ├── models/                   # Database models
│   │   ├── __init__.py
│   │   ├── scan.py               # Scan model
│   │   ├── result.py             # Result models
│   │   └── report.py             # Report model
│   │
│   ├── utils/                    # Utility functions
│   │   ├── __init__.py
│   │   ├── file_handler.py       # File upload/cleanup
│   │   ├── url_parser.py         # URL parsing utilities
│   │   ├── image_processor.py    # Image preprocessing
│   │   └── logger.py             # Logging configuration
│   │
│   ├── templates/                # Jinja2 HTML templates
│   │   ├── base.html             # Base template
│   │   ├── dashboard.html        # Dashboard page
│   │   ├── url_scanner.html      # URL scanner page
│   │   ├── image_scanner.html    # Image scanner page
│   │   ├── qr_scanner.html       # QR scanner page
│   │   ├── video_scanner.html    # Video scanner page
│   │   ├── history.html          # Scan history page
│   │   ├── report.html           # Detailed report page
│   │   └── components/           # Reusable components
│   │       ├── navbar.html
│   │       ├── sidebar.html
│   │       └── threat_badge.html
│   │
│   └── static/                   # Static assets
│       ├── css/
│       │   ├── main.css          # Main stylesheet
│       │   ├── dashboard.css     # Dashboard styles
│       │   └── scanner.css       # Scanner page styles
│       ├── js/
│       │   ├── main.js           # Main JavaScript
│       │   ├── scanner.js        # Scanner functionality
│       │   └── charts.js         # Chart rendering
│       └── images/
│           └── logo.png          # Application logo
│
├── models/                       # Trained AI models
│   ├── bert/                     # BERT model files
│   │   ├── config.json
│   │   ├── pytorch_model.bin
│   │   └── tokenizer/
│   └── clip/                     # CLIP model cache
│       └── (auto-downloaded)
│
├── data/                         # Data directory
│   ├── datasets/                 # Training datasets
│   │   ├── phishing_urls.csv
│   │   └── benign_urls.csv
│   ├── uploads/                  # Temporary upload directory
│   └── reports/                  # Generated reports
│
├── training/                     # Model training scripts
│   ├── __init__.py
│   ├── train_bert.py             # BERT training script
│   ├── prepare_dataset.py        # Dataset preprocessing
│   └── evaluate_model.py         # Model evaluation
│
├── tests/                        # Unit and integration tests
│   ├── __init__.py
│   ├── test_bert_detector.py
│   ├── test_clip_analyzer.py
│   ├── test_threat_scorer.py
│   └── test_api.py
│
├── scripts/                      # Utility scripts
│   ├── setup_db.py               # Database initialization
│   ├── download_models.py        # Download pretrained models
│   └── clean_uploads.py          # Cleanup temporary files
│
├── docs/                         # Documentation
│   ├── API.md                    # API documentation
│   ├── DEPLOYMENT.md             # Deployment guide
│   └── MODEL_TRAINING.md         # Training guide
│
├── .github/                      # GitHub configuration
│   └── workflows/
│       └── ci.yml                # CI/CD pipeline
│
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
├── requirements-dev.txt          # Development dependencies
├── config.yaml                   # Application configuration
├── run.py                        # Application entry point
├── README.md                     # Project README
├── PROJECT_SPECIFICATION.md      # This document
└── LICENSE                       # License file
```

### 5.4 Data Flow

#### 5.4.1 URL Scanning Flow
```
User Input (URL)
    → Flask Route (/scan/url)
    → Input Validation (URL format, length)
    → URL Service
        → BERT Detector
            → Tokenization
            → Model Inference
            → Classification (Safe/Suspicious/Malicious)
            → Confidence Score
        → URL Feature Extractor
            → Length, special chars, keywords, etc.
        → Threat Scorer
            → Combine BERT + Features
            → Calculate threat score (0-100)
            → Classify threat level
        → Prevention Engine
            → Generate warnings if needed
            → Create recommendations
    → Repository (Save to Database)
    → Response (JSON)
    → Frontend Display
```

#### 5.4.2 Image Scanning Flow
```
User Upload (Image)
    → Flask Route (/scan/image)
    → File Validation (type, size)
    → Save to Temp Directory
    → Image Service
        → CLIP Analyzer
            → Preprocess image
            → Extract image embedding
            → Extract text embeddings (brand prompts)
            → Compute similarities
            → Generate suspicion score
        → OCR Extractor
            → Preprocess for OCR
            → Run Tesseract
            → Extract text
            → Find URLs in text
        → QR Detector (if QR present)
            → Detect QR code
            → Decode URL
        → URL Service (for extracted URLs)
            → Run BERT detection
        → Threat Scorer
            → Combine CLIP + OCR + URL signals
            → Calculate threat score
        → Prevention Engine
    → Repository (Save to Database)
    → Cleanup Temp File
    → Response (JSON)
    → Frontend Display
```

#### 5.4.3 Video Scanning Flow
```
User Upload (Video)
    → Flask Route (/scan/video)
    → File Validation
    → Save to Temp Directory
    → Video Service
        → Frame Extractor
            → Extract frames at 1 FPS
        → For Each Frame:
            → CLIP Analyzer
            → OCR Extractor
            → QR Detector
            → URL Service (if URL found)
        → Aggregator
            → Collect all frame results
            → Identify highest-risk frames
            → Calculate video-level threat score
        → Threat Scorer
        → Prevention Engine
    → Repository (Save to Database)
    → Cleanup Temp Files
    → Response (JSON)
    → Frontend Display
```

---

## 6. MODULE SPECIFICATIONS

### 6.1 BERT URL Detection Engine

**Module:** `app/engines/bert_detector.py`

#### 6.1.1 Purpose
Classify URLs as Safe, Suspicious, or Malicious using BERT-based text classification.

#### 6.1.2 Inputs
- `url` (string): The URL to analyze

#### 6.1.3 Outputs
- `prediction` (string): "safe", "suspicious", or "malicious"
- `confidence` (float): 0.0-1.0
- `bert_logits` (array): Raw model output logits
- `processing_time` (float): Inference time in seconds

#### 6.1.4 Algorithm
1. Load pre-trained BERT tokenizer and fine-tuned model
2. Preprocess URL:
   - Convert to lowercase
   - Normalize special characters
   - Truncate if exceeds max length
3. Tokenize URL using BERT tokenizer (max_length=128)
4. Convert to PyTorch tensors
5. Run forward pass through model
6. Apply softmax to get probabilities
7. Get predicted class (argmax)
8. Return prediction and confidence

#### 6.1.5 Model Details
- **Base Model:** `bert-base-uncased` or `distilbert-base-uncased`
- **Fine-tuning Dataset:** Phishing URL dataset (see Section 9)
- **Input Length:** Max 128 tokens
- **Output:** 3 classes (safe, suspicious, malicious)
- **Framework:** PyTorch + Transformers

#### 6.1.6 Configuration
```python
{
    "model_name": "bert-base-uncased",
    "model_path": "models/bert/",
    "max_length": 128,
    "device": "cpu",  # or "cuda" if available
    "batch_size": 1,
    "threshold_suspicious": 0.5,
    "threshold_malicious": 0.75
}
```

#### 6.1.7 Error Handling
- Handle model loading failures (return error flag)
- Handle tokenization errors (log and return low-confidence safe)
- Handle inference errors (log and return error flag)

### 6.2 CLIP Image Analysis Engine

**Module:** `app/engines/clip_analyzer.py`

#### 6.2.1 Purpose
Analyze images for suspicious logos, brand impersonation, and phishing visual indicators using CLIP.

#### 6.2.2 Inputs
- `image_path` (string): Path to uploaded image

#### 6.2.3 Outputs
- `suspicion_score` (float): 0.0-1.0
- `similarity_scores` (dict): Similarity to each text prompt
- `highest_match` (string): Most similar text prompt
- `is_suspicious` (bool): True if suspicion_score > threshold
- `confidence` (float): 0.0-1.0

#### 6.2.4 Algorithm
1. Load CLIP model (ViT-B/32)
2. Preprocess image:
   - Resize to 224x224
   - Normalize pixel values
   - Convert to tensor
3. Define text prompts:
   - "a legitimate company logo"
   - "a fake logo"
   - "a phishing website screenshot"
   - "a suspicious login page"
   - "a secure banking website"
   - "a fraudulent email"
4. Extract image embedding
5. Extract text embeddings for all prompts
6. Compute cosine similarity between image and each text
7. Calculate suspicion score:
   - High similarity to "fake", "phishing", "suspicious" → high suspicion
   - High similarity to "legitimate", "secure" → low suspicion
8. Return analysis results

#### 6.2.5 Model Details
- **Model:** OpenAI CLIP ViT-B/32 or ViT-L/14
- **Input Size:** 224x224 pixels
- **Framework:** PyTorch + Transformers or official CLIP library

#### 6.2.6 Configuration
```python
{
    "model_name": "openai/clip-vit-base-patch32",
    "device": "cpu",
    "suspicion_threshold": 0.65,
    "text_prompts": [
        "a legitimate company logo",
        "a fake logo",
        "a phishing website screenshot",
        "a suspicious login page"
    ]
}
```

#### 6.2.7 Limitations
- CLIP cannot definitively verify logo authenticity
- Similarity scores are indicators, not proof
- Low confidence for unusual or ambiguous images

### 6.3 OCR Text Extraction Engine

**Module:** `app/engines/ocr_extractor.py`

#### 6.3.1 Purpose
Extract text from images using Tesseract OCR and detect URLs or phishing keywords.

#### 6.3.2 Inputs
- `image_path` (string): Path to image

#### 6.3.3 Outputs
- `extracted_text` (string): Full OCR text
- `detected_urls` (list): List of URLs found in text
- `phishing_keywords` (list): Detected phishing-related keywords
- `confidence` (float): OCR confidence (0-100%)

#### 6.3.4 Algorithm
1. Load image with OpenCV
2. Preprocess for OCR:
   - Convert to grayscale
   - Apply thresholding
   - Denoise with morphological operations
3. Run Tesseract OCR
4. Parse extracted text:
   - Use regex to find URLs
   - Search for phishing keywords (login, verify, secure, account, urgent, etc.)
5. Return extracted information

#### 6.3.5 Configuration
```python
{
    "tesseract_path": "/usr/bin/tesseract",  # Platform-specific
    "language": "eng",
    "config": "--psm 6",  # Page segmentation mode
    "phishing_keywords": [
        "verify", "account", "suspended", "urgent",
        "login", "password", "confirm", "security",
        "update", "expire", "click here"
    ]
}
```

### 6.4 QR Code Detection Engine

**Module:** `app/engines/qr_detector.py`

#### 6.4.1 Purpose
Detect and decode QR codes from images, extract embedded URLs.

#### 6.4.2 Inputs
- `image_path` (string): Path to image

#### 6.4.3 Outputs
- `qr_detected` (bool): True if QR code found
- `qr_data` (string): Decoded QR content
- `qr_url` (string): Extracted URL (if present)
- `qr_location` (dict): Bounding box coordinates

#### 6.4.4 Algorithm
1. Load image with OpenCV
2. Initialize QRCodeDetector
3. Detect QR code
4. Decode QR code
5. If decoded:
   - Extract URL from data (if URL present)
   - Return location and content
6. If multiple QR codes, process all

#### 6.4.5 Configuration
```python
{
    "detector": "opencv",  # OpenCV QRCodeDetector
    "enable_multi_qr": True  # Detect multiple QR codes
}
```

### 6.5 Video Analysis Engine

**Module:** `app/engines/video_analyzer.py`

#### 6.5.1 Purpose
Extract frames from video and analyze each frame for threats.

#### 6.5.2 Inputs
- `video_path` (string): Path to video file

#### 6.5.3 Outputs
- `total_frames_analyzed` (int)
- `frame_results` (list): Analysis result per frame
- `highest_risk_frames` (list): Frames with highest threat scores
- `overall_threat_score` (float): 0-100
- `overall_classification` (string): "safe", "suspicious", "malicious"

#### 6.5.4 Algorithm
1. Load video with OpenCV VideoCapture
2. Get video properties (FPS, frame count, duration)
3. Extract frames at specified interval (default: 1 FPS)
4. For each frame:
   - Save as temporary image
   - Run CLIP analysis
   - Run OCR extraction
   - Run QR detection
   - If URL found, run BERT detection
   - Compute frame-level threat score
5. Aggregate results:
   - Identify highest-risk frames
   - Calculate average threat score
   - Classify overall video threat level
6. Cleanup temporary frame images
7. Return video analysis report

#### 6.5.5 Configuration
```python
{
    "frame_extraction_rate": 1.0,  # Frames per second
    "max_frames": 300,  # Limit for very long videos
    "supported_formats": [".mp4", ".avi", ".mov", ".mkv"]
}
```

### 6.6 Unified Threat Scoring Engine

**Module:** `app/engines/threat_scorer.py`

#### 6.6.1 Purpose
Combine signals from all detection modules into a unified threat score and classification.

#### 6.6.2 Inputs
- `bert_result` (dict): BERT detection output (optional)
- `clip_result` (dict): CLIP analysis output (optional)
- `url_features` (dict): URL structural features (optional)
- `ocr_result` (dict): OCR extraction output (optional)
- `qr_result` (dict): QR detection output (optional)

#### 6.6.3 Outputs
- `threat_score` (float): 0-100
- `threat_classification` (string): "safe", "suspicious", "malicious"
- `confidence` (float): 0.0-1.0
- `contributing_indicators` (list): List of detected indicators with weights
- `explanation` (string): Human-readable explanation

#### 6.6.4 Algorithm

**Weighted Scoring:**

```python
# Default weights (configurable)
weights = {
    "bert_prediction": 0.40,
    "clip_suspicion": 0.25,
    "url_features": 0.20,
    "ocr_keywords": 0.10,
    "qr_url": 0.05
}

# Normalize scores to 0-100 range
bert_score = bert_confidence * 100 if bert_prediction == "malicious" else 0
clip_score = clip_suspicion * 100
url_score = url_risk_score  # Pre-calculated from features
ocr_score = (len(phishing_keywords) / max_keywords) * 100
qr_score = qr_url_risk_score if qr_detected else 0

# Calculate weighted threat score
threat_score = (
    bert_score * weights["bert_prediction"] +
    clip_score * weights["clip_suspicion"] +
    url_score * weights["url_features"] +
    ocr_score * weights["ocr_keywords"] +
    qr_score * weights["qr_url"]
)

# Classify threat level
if threat_score < 30:
    classification = "safe"
elif threat_score < 70:
    classification = "suspicious"
else:
    classification = "malicious"
```

**Confidence Calculation:**
```python
# Confidence based on number of active modules and agreement
active_modules = count_non_null_inputs()
max_modules = 5

# Agreement: Do modules point to same conclusion?
predictions = [bert_prediction, clip_classification, url_classification]
agreement_ratio = mode_count / len(predictions)

confidence = (active_modules / max_modules) * agreement_ratio
```

#### 6.6.5 Indicators

The system detects and weighs these indicators:

**URL-Based:**
- Excessive URL length (>75 characters)
- IP address instead of domain
- Suspicious subdomains (>3 subdomains)
- Phishing keywords (login, verify, secure, account)
- HTTP instead of HTTPS
- URL shortener usage
- Excessive special characters

**Image-Based:**
- High similarity to "fake logo" prompt
- High similarity to "phishing page" prompt
- Low similarity to "legitimate" prompt
- Presence of common phishing visual elements

**Text-Based (OCR):**
- Phishing keywords: verify, urgent, suspended, confirm
- Presence of URLs in image text
- Grammatical errors or unusual language

**QR-Based:**
- QR code present with embedded URL
- QR URL classified as suspicious/malicious by BERT

#### 6.6.6 Configuration
```python
{
    "weights": {
        "bert_prediction": 0.40,
        "clip_suspicion": 0.25,
        "url_features": 0.20,
        "ocr_keywords": 0.10,
        "qr_url": 0.05
    },
    "thresholds": {
        "safe": 30,
        "suspicious": 70
    },
    "min_confidence": 0.60
}
```

### 6.7 Prevention & Alert Engine

**Module:** `app/engines/prevention_engine.py`

#### 6.7.1 Purpose
Generate warnings, security recommendations, and alerts based on threat classification.

#### 6.7.2 Inputs
- `threat_score` (float): 0-100
- `threat_classification` (string)
- `indicators` (list): Detected indicators
- `scan_type` (string): "url", "image", "video", "qr"

#### 6.7.3 Outputs
- `warning_level` (string): "none", "caution", "danger"
- `warning_message` (string): Display message
- `recommendations` (list): Security action items
- `should_block` (bool): If automatic blocking recommended

#### 6.7.4 Algorithm
```python
if threat_classification == "safe":
    warning_level = "none"
    warning_message = "No threats detected."
    recommendations = ["Continue monitoring for suspicious activity."]
    
elif threat_classification == "suspicious":
    warning_level = "caution"
    warning_message = "Suspicious content detected. Proceed with caution."
    recommendations = [
        "Do not enter personal information.",
        "Verify the source independently.",
        "Check for official contact information.",
        "Look for security indicators (HTTPS, certificates)."
    ]
    
elif threat_classification == "malicious":
    warning_level = "danger"
    warning_message = "DANGER: Likely phishing attack detected!"
    recommendations = [
        "DO NOT enter any credentials or personal information.",
        "DO NOT click on any links.",
        "Close this page immediately.",
        "Report this URL/content to authorities.",
        "Run antivirus scan if already interacted.",
        "Contact official support through verified channels."
    ]
```

#### 6.7.5 Recommendation Templates

Based on detected indicators:

| Indicator | Recommendation |
|-----------|----------------|
| Suspicious URL | Verify the domain is official before visiting |
| Fake logo detected | Contact the company through official channels |
| Phishing keywords | Do not provide sensitive information |
| QR code with suspicious URL | Do not scan or visit the QR code destination |
| OCR detects "urgent" | Legitimate companies rarely use urgent language |

---

## 7. DATABASE DESIGN

### 7.1 Database Schema

#### 7.1.1 Table: `scan_history`

Primary table storing metadata about all scans.

```sql
CREATE TABLE scan_history (
    scan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_type VARCHAR(20) NOT NULL,  -- 'url', 'image', 'video', 'qr'
    scan_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    input_data TEXT,  -- URL or filename
    threat_score REAL NOT NULL,
    threat_classification VARCHAR(20) NOT NULL,  -- 'safe', 'suspicious', 'malicious'
    confidence REAL,
    processing_time REAL,  -- seconds
    user_ip VARCHAR(45),  -- For rate limiting
    CONSTRAINT chk_threat_score CHECK (threat_score BETWEEN 0 AND 100),
    CONSTRAINT chk_confidence CHECK (confidence BETWEEN 0 AND 1)
);

CREATE INDEX idx_scan_timestamp ON scan_history(scan_timestamp DESC);
CREATE INDEX idx_scan_type ON scan_history(scan_type);
CREATE INDEX idx_threat_classification ON scan_history(threat_classification);
```

#### 7.1.2 Table: `url_scan_results`

Detailed results for URL scans.

```sql
CREATE TABLE url_scan_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    url TEXT NOT NULL,
    bert_prediction VARCHAR(20),
    bert_confidence REAL,
    url_length INTEGER,
    has_ip_address BOOLEAN,
    subdomain_count INTEGER,
    has_suspicious_keywords BOOLEAN,
    is_https BOOLEAN,
    phishing_keywords TEXT,  -- JSON array
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX idx_url_scan_id ON url_scan_results(scan_id);
```

#### 7.1.3 Table: `image_scan_results`

Detailed results for image scans.

```sql
CREATE TABLE image_scan_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    filename VARCHAR(255),
    clip_suspicion_score REAL,
    clip_similarity_scores TEXT,  -- JSON object
    ocr_text TEXT,
    ocr_detected_urls TEXT,  -- JSON array
    ocr_keywords TEXT,  -- JSON array
    has_qr_code BOOLEAN,
    qr_data TEXT,
    qr_url TEXT,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX idx_image_scan_id ON image_scan_results(scan_id);
```

#### 7.1.4 Table: `video_scan_results`

Detailed results for video scans.

```sql
CREATE TABLE video_scan_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    filename VARCHAR(255),
    duration REAL,  -- seconds
    total_frames_analyzed INTEGER,
    frame_extraction_rate REAL,  -- FPS
    highest_risk_frame_number INTEGER,
    highest_risk_score REAL,
    frame_results TEXT,  -- JSON array of frame analyses
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX idx_video_scan_id ON video_scan_results(scan_id);
```

#### 7.1.5 Table: `detection_indicators`

Individual threat indicators detected.

```sql
CREATE TABLE detection_indicators (
    indicator_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    indicator_type VARCHAR(50) NOT NULL,  -- 'url_length', 'phishing_keyword', 'fake_logo', etc.
    indicator_value TEXT,
    severity VARCHAR(20),  -- 'low', 'medium', 'high'
    weight REAL,
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX idx_indicator_scan_id ON detection_indicators(scan_id);
```

#### 7.1.6 Table: `threat_reports`

Generated reports.

```sql
CREATE TABLE threat_reports (
    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    report_timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    report_format VARCHAR(10),  -- 'pdf', 'json', 'html'
    report_data TEXT,  -- JSON or file path
    FOREIGN KEY (scan_id) REFERENCES scan_history(scan_id) ON DELETE CASCADE
);

CREATE INDEX idx_report_scan_id ON threat_reports(scan_id);
```

### 7.2 Entity-Relationship Diagram

```
scan_history (1) ──────< (M) url_scan_results
     │
     ├──────< (M) image_scan_results
     │
     ├──────< (M) video_scan_results
     │
     ├──────< (M) detection_indicators
     │
     └──────< (M) threat_reports
```

### 7.3 Database Operations

#### 7.3.1 Initialization Script

**File:** `scripts/setup_db.py`

```python
import sqlite3
from pathlib import Path

def initialize_database(db_path='phishguard.db'):
    """Create database and tables if they don't exist."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Execute CREATE TABLE statements from schema.sql
    with open('schema.sql', 'r') as f:
        schema = f.read()
        cursor.executescript(schema)
    
    conn.commit()
    conn.close()
    print(f"Database initialized: {db_path}")
```

#### 7.3.2 Repository Pattern

Repositories abstract database operations:

- `ScanRepository`: CRUD for scan_history
- `URLResultRepository`: CRUD for url_scan_results
- `ImageResultRepository`: CRUD for image_scan_results
- `VideoResultRepository`: CRUD for video_scan_results
- `IndicatorRepository`: CRUD for detection_indicators
- `ReportRepository`: CRUD for threat_reports

Example:
```python
class ScanRepository:
    def create_scan(self, scan_type, input_data, threat_score, threat_classification):
        # INSERT INTO scan_history...
        
    def get_scan_by_id(self, scan_id):
        # SELECT * FROM scan_history WHERE scan_id = ?
        
    def get_recent_scans(self, limit=10):
        # SELECT * FROM scan_history ORDER BY scan_timestamp DESC LIMIT ?
        
    def get_scans_by_type(self, scan_type):
        # SELECT * FROM scan_history WHERE scan_type = ?
```

---

## 8. API DESIGN

### 8.1 REST API Endpoints

Base URL: `http://localhost:5000/api`

#### 8.1.1 URL Scan API

**Endpoint:** `POST /api/scan/url`

**Request:**
```json
{
    "url": "https://example.com/login"
}
```

**Response (Success - 200):**
```json
{
    "status": "success",
    "scan_id": 12345,
    "timestamp": "2024-12-11T10:30:00Z",
    "results": {
        "threat_score": 75,
        "threat_classification": "malicious",
        "confidence": 0.92,
        "bert_prediction": "malicious",
        "bert_confidence": 0.95,
        "url_features": {
            "url_length": 45,
            "has_ip_address": false,
            "subdomain_count": 2,
            "has_suspicious_keywords": true,
            "is_https": true,
            "phishing_keywords": ["login", "verify"]
        },
        "indicators": [
            {
                "type": "phishing_keyword",
                "value": "login",
                "severity": "medium",
                "weight": 15
            },
            {
                "type": "bert_classification",
                "value": "malicious",
                "severity": "high",
                "weight": 40
            }
        ],
        "warning": {
            "level": "danger",
            "message": "DANGER: Likely phishing attack detected!",
            "recommendations": [
                "DO NOT enter any credentials or personal information.",
                "Report this URL to authorities."
            ]
        }
    },
    "processing_time": 1.23
}
```

**Response (Error - 400):**
```json
{
    "status": "error",
    "error_code": "INVALID_URL",
    "message": "Invalid URL format"
}
```

#### 8.1.2 Image Scan API

**Endpoint:** `POST /api/scan/image`

**Request:** Multipart form-data
- `image`: Image file (PNG, JPG, JPEG)

**Response (Success - 200):**
```json
{
    "status": "success",
    "scan_id": 12346,
    "timestamp": "2024-12-11T10:35:00Z",
    "results": {
        "threat_score": 55,
        "threat_classification": "suspicious",
        "confidence": 0.78,
        "clip_analysis": {
            "suspicion_score": 0.68,
            "similarity_scores": {
                "legitimate logo": 0.42,
                "fake logo": 0.68,
                "phishing website": 0.59
            },
            "highest_match": "fake logo"
        },
        "ocr_extraction": {
            "extracted_text": "Login to your account...",
            "detected_urls": ["http://suspicious-site.com"],
            "phishing_keywords": ["login", "account"]
        },
        "qr_detection": {
            "detected": false
        },
        "embedded_url_analysis": {
            "url": "http://suspicious-site.com",
            "bert_prediction": "suspicious",
            "bert_confidence": 0.72
        },
        "warning": {
            "level": "caution",
            "message": "Suspicious content detected.",
            "recommendations": [
                "Do not enter personal information.",
                "Verify the source independently."
            ]
        }
    },
    "processing_time": 3.45
}
```

#### 8.1.3 QR Code Scan API

**Endpoint:** `POST /api/scan/qr`

**Request:** Multipart form-data
- `image`: Image file containing QR code

**Response (Success - 200):**
```json
{
    "status": "success",
    "scan_id": 12347,
    "timestamp": "2024-12-11T10:40:00Z",
    "results": {
        "qr_detected": true,
        "qr_data": "https://malicious-url.com/phish",
        "qr_location": {
            "x": 120,
            "y": 80,
            "width": 200,
            "height": 200
        },
        "url_analysis": {
            "url": "https://malicious-url.com/phish",
            "threat_score": 85,
            "threat_classification": "malicious",
            "bert_prediction": "malicious",
            "bert_confidence": 0.91
        },
        "warning": {
            "level": "danger",
            "message": "Malicious QR code detected!",
            "recommendations": [
                "Do not scan or visit this QR code.",
                "Report to security team."
            ]
        }
    },
    "processing_time": 2.10
}
```

#### 8.1.4 Video Scan API

**Endpoint:** `POST /api/scan/video`

**Request:** Multipart form-data
- `video`: Video file (MP4, AVI, MOV)

**Response (Success - 200):**
```json
{
    "status": "success",
    "scan_id": 12348,
    "timestamp": "2024-12-11T10:50:00Z",
    "results": {
        "threat_score": 62,
        "threat_classification": "suspicious",
        "confidence": 0.85,
        "video_metadata": {
            "duration": 30.0,
            "total_frames_analyzed": 30,
            "frame_extraction_rate": 1.0
        },
        "highest_risk_frames": [
            {
                "frame_number": 15,
                "timestamp": 15.0,
                "threat_score": 72,
                "detections": ["fake_logo", "phishing_keyword"]
            },
            {
                "frame_number": 22,
                "timestamp": 22.0,
                "threat_score": 68,
                "detections": ["qr_code", "suspicious_url"]
            }
        ],
        "summary": {
            "frames_with_detections": 8,
            "total_logos_detected": 3,
            "total_qr_codes": 1,
            "total_urls": 2
        },
        "warning": {
            "level": "caution",
            "message": "Suspicious content detected in video.",
            "recommendations": [
                "Review flagged frames manually.",
                "Do not interact with displayed content."
            ]
        }
    },
    "processing_time": 25.67
}
```

#### 8.1.5 Scan History API

**Endpoint:** `GET /api/history`

**Query Parameters:**
- `limit` (int, optional): Number of results (default: 20)
- `offset` (int, optional): Pagination offset (default: 0)
- `scan_type` (string, optional): Filter by type ("url", "image", "video", "qr")
- `classification` (string, optional): Filter by classification ("safe", "suspicious", "malicious")

**Response (Success - 200):**
```json
{
    "status": "success",
    "total_count": 150,
    "returned_count": 20,
    "scans": [
        {
            "scan_id": 12348,
            "scan_type": "video",
            "timestamp": "2024-12-11T10:50:00Z",
            "input_data": "phishing_video.mp4",
            "threat_score": 62,
            "threat_classification": "suspicious",
            "confidence": 0.85,
            "processing_time": 25.67
        },
        {
            "scan_id": 12347,
            "scan_type": "qr",
            "timestamp": "2024-12-11T10:40:00Z",
            "input_data": "qr_image.png",
            "threat_score": 85,
            "threat_classification": "malicious",
            "confidence": 0.91,
            "processing_time": 2.10
        }
        // ... more scans
    ]
}
```

#### 8.1.6 Report Download API

**Endpoint:** `GET /api/reports/{scan_id}`

**Query Parameters:**
- `format` (string, optional): "json", "pdf", "html" (default: "json")

**Response (Success - 200):**
- JSON format: Returns JSON object with full scan details
- PDF format: Returns PDF file (Content-Type: application/pdf)
- HTML format: Returns HTML report (Content-Type: text/html)

#### 8.1.7 Statistics API

**Endpoint:** `GET /api/statistics`

**Response (Success - 200):**
```json
{
    "status": "success",
    "statistics": {
        "total_scans": 1250,
        "scans_by_type": {
            "url": 800,
            "image": 300,
            "video": 100,
            "qr": 50
        },
        "scans_by_classification": {
            "safe": 900,
            "suspicious": 250,
            "malicious": 100
        },
        "average_threat_score": 32.5,
        "scans_last_24h": 45,
        "scans_last_7d": 310
    }
}
```

### 8.2 Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_URL` | 400 | URL format is invalid |
| `INVALID_FILE_TYPE` | 400 | Unsupported file type |
| `FILE_TOO_LARGE` | 400 | File exceeds size limit |
| `MISSING_PARAMETER` | 400 | Required parameter missing |
| `MODEL_ERROR` | 500 | AI model inference failed |
| `DATABASE_ERROR` | 500 | Database operation failed |
| `PROCESSING_ERROR` | 500 | General processing error |
| `NOT_FOUND` | 404 | Resource not found |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |

---

## 9. DATASET STRATEGY

### 9.1 Required Datasets

#### 9.1.1 Phishing URL Dataset

**Purpose:** Train and fine-tune BERT for URL classification

**Sources:**
1. **PhishTank** (https://www.phishtank.com/)
   - Community-submitted phishing URLs
   - Updated daily
   - Free download (requires API key)
   - License: Public use with attribution

2. **OpenPhish** (https://openphish.com/)
   - Phishing URL feed
   - Free tier available
   - License: Varies by tier

3. **UCI Machine Learning Repository - Phishing Websites Dataset**
   - https://archive.ics.uci.edu/ml/datasets/phishing+websites
   - 11,055 instances
   - License: Open (citation required)

4. **APWG eCrime Exchange** (https://apwg.org/)
   - Phishing data from Anti-Phishing Working Group
   - Requires membership

5. **Self-collected:** Web crawling of safe domains
   - Alexa Top 1M domains (benign samples)
   - Government websites (.gov)
   - Educational institutions (.edu)

**Target Dataset Size:**
- Phishing URLs: 20,000+
- Benign URLs: 20,000+
- Total: 40,000+ URLs

**Data Format:**
```csv
url,label
http://phishing-site.com/login,malicious
https://www.google.com,safe
http://suspicious-domain.xyz/verify,suspicious
```

**Labels:**
- `safe`: Legitimate URL
- `suspicious`: Potentially risky (URL shorteners, unverified domains)
- `malicious`: Confirmed phishing

#### 9.1.2 Logo Dataset

**Purpose:** Train/evaluate CLIP for logo authenticity and brand impersonation

**Sources:**
1. **LogoDet-3K** (https://github.com/Wangjing1551/LogoDet-3K)
   - 3,000+ brand logo classes
   - 158,652 images
   - License: Research use

2. **FlickrLogos-32** (http://www.multimedia-computing.de/flickrlogos/)
   - 32 logo classes
   - License: Research use

3. **Self-collected:**
   - Official brand logos from company websites
   - Fake logos from phishing sites (archived)
   - Screenshot of phishing login pages

**Target Dataset Size:**
- Legitimate logos: 5,000+
- Fake/impersonated logos: 2,000+
- Phishing page screenshots: 1,000+

**Data Format:**
```
logos/
├── legitimate/
│   ├── google_logo_001.png
│   ├── amazon_logo_001.png
│   └── ...
├── fake/
│   ├── fake_google_001.png
│   ├── fake_paypal_001.png
│   └── ...
└── phishing_pages/
    ├── phish_page_001.png
    └── ...
```

#### 9.1.3 QR Code Phishing Dataset

**Purpose:** Test QR code detection and URL extraction

**Sources:**
1. Self-generated:
   - Generate QR codes from phishing URLs
   - Generate QR codes from safe URLs
   - Embed in various backgrounds

2. Real-world samples:
   - Collect from reported phishing incidents
   - Legitimate QR codes from marketing materials

**Target Dataset Size:**
- Phishing QR codes: 500+
- Legitimate QR codes: 500+

#### 9.1.4 Phishing Video Dataset

**Purpose:** Test video frame analysis

**Sources:**
1. Self-created:
   - Screen recordings of phishing websites
   - Videos displaying fake logos
   - QR code videos

2. YouTube (public domain / Creative Commons):
   - Cybersecurity awareness videos
   - Phishing demonstration videos

**Target Dataset Size:**
- Phishing-related videos: 100+
- Benign videos: 100+

### 9.2 Data Collection Pipeline

```
Step 1: Source Identification
    └─> Identify reputable datasets and APIs

Step 2: Data Download
    └─> Download from APIs or repositories
    └─> Respect rate limits and terms of service

Step 3: Data Cleaning
    └─> Remove duplicates
    └─> Validate URL formats
    └─> Remove dead links (if applicable)
    └─> Handle missing labels

Step 4: Data Labeling
    └─> Verify existing labels
    └─> Manual review of ambiguous samples
    └─> Add "suspicious" category where needed

Step 5: Data Augmentation (optional)
    └─> For images: rotation, scaling, color jitter
    └─> For URLs: case variations (limited)

Step 6: Data Splitting
    └─> Training: 70%
    └─> Validation: 15%
    └─> Test: 15%
    └─> Ensure no data leakage

Step 7: Data Storage
    └─> Store in organized directory structure
    └─> Create metadata files
    └─> Version control (DVC or similar)
```

### 9.3 Data Preprocessing

#### 9.3.1 URL Preprocessing
```python
def preprocess_url(url):
    # Lowercase
    url = url.lower()
    
    # Remove protocol (optional)
    url = re.sub(r'https?://', '', url)
    
    # Remove trailing slash
    url = url.rstrip('/')
    
    # Limit length
    if len(url) > 128:
        url = url[:128]
    
    return url
```

#### 9.3.2 Image Preprocessing
```python
def preprocess_image(image_path):
    # Load image
    image = Image.open(image_path).convert('RGB')
    
    # Resize
    image = image.resize((224, 224))
    
    # Convert to tensor
    image = transforms.ToTensor()(image)
    
    # Normalize (ImageNet stats for CLIP)
    image = transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )(image)
    
    return image
```

### 9.4 Data Storage

```
data/
├── datasets/
│   ├── urls/
│   │   ├── raw/
│   │   │   ├── phishtank_data.csv
│   │   │   ├── openphish_data.csv
│   │   │   └── benign_urls.csv
│   │   ├── processed/
│   │   │   ├── train.csv
│   │   │   ├── val.csv
│   │   │   └── test.csv
│   │   └── metadata.json
│   │
│   ├── logos/
│   │   ├── raw/
│   │   ├── processed/
│   │   │   ├── train/
│   │   │   ├── val/
│   │   │   └── test/
│   │   └── metadata.json
│   │
│   └── qr_codes/
│       └── ...
│
└── README.md  # Dataset documentation
```

---

## 10. MODEL TRAINING STRATEGY

### 10.1 BERT Fine-Tuning for URL Classification

#### 10.1.1 Training Objective
Fine-tune BERT to classify URLs into 3 classes: safe, suspicious, malicious.

#### 10.1.2 Model Architecture
```
Input: URL text (max 128 tokens)
    ↓
BERT Tokenizer
    ↓
BERT Encoder (bert-base-uncased)
    ↓
[CLS] token embedding (768-dim)
    ↓
Dropout (p=0.1)
    ↓
Linear Layer (768 → 3)
    ↓
Softmax
    ↓
Output: [P(safe), P(suspicious), P(malicious)]
```

#### 10.1.3 Training Configuration

```python
# training/train_bert.py

CONFIG = {
    "model_name": "bert-base-uncased",
    "num_classes": 3,
    "max_length": 128,
    
    # Training hyperparameters
    "batch_size": 32,
    "learning_rate": 2e-5,
    "num_epochs": 5,
    "warmup_steps": 500,
    "weight_decay": 0.01,
    
    # Optimizer
    "optimizer": "AdamW",
    "adam_epsilon": 1e-8,
    
    # Scheduler
    "scheduler": "linear",
    
    # Regularization
    "dropout": 0.1,
    "max_grad_norm": 1.0,
    
    # Device
    "device": "cuda" if torch.cuda.is_available() else "cpu",
    
    # Checkpointing
    "save_strategy": "epoch",
    "output_dir": "models/bert/",
    "logging_steps": 100,
    
    # Early stopping
    "early_stopping_patience": 3,
    "early_stopping_threshold": 0.001
}
```

#### 10.1.4 Training Script Structure

```python
# training/train_bert.py

import torch
from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from datasets import load_dataset

def load_data():
    """Load and preprocess dataset."""
    # Load CSV files
    train_data = load_dataset('csv', data_files='data/datasets/urls/processed/train.csv')
    val_data = load_dataset('csv', data_files='data/datasets/urls/processed/val.csv')
    return train_data, val_data

def tokenize_function(examples):
    """Tokenize URLs."""
    return tokenizer(examples['url'], padding='max_length', truncation=True, max_length=128)

def compute_metrics(eval_pred):
    """Compute evaluation metrics."""
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    
    precision = precision_score(labels, predictions, average='weighted')
    recall = recall_score(labels, predictions, average='weighted')
    f1 = f1_score(labels, predictions, average='weighted')
    accuracy = accuracy_score(labels, predictions)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }

def main():
    # Load tokenizer and model
    tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
    model = BertForSequenceClassification.from_pretrained('bert-base-uncased', num_labels=3)
    
    # Load data
    train_data, val_data = load_data()
    
    # Tokenize
    train_data = train_data.map(tokenize_function, batched=True)
    val_data = val_data.map(tokenize_function, batched=True)
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=CONFIG['output_dir'],
        num_train_epochs=CONFIG['num_epochs'],
        per_device_train_batch_size=CONFIG['batch_size'],
        per_device_eval_batch_size=CONFIG['batch_size'],
        learning_rate=CONFIG['learning_rate'],
        weight_decay=CONFIG['weight_decay'],
        logging_steps=CONFIG['logging_steps'],
        evaluation_strategy="epoch",
        save_strategy=CONFIG['save_strategy'],
        load_best_model_at_end=True,
        metric_for_best_model='f1',
    )
    
    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_data,
        eval_dataset=val_data,
        compute_metrics=compute_metrics,
    )
    
    # Train
    trainer.train()
    
    # Save model
    trainer.save_model(CONFIG['output_dir'])
    tokenizer.save_pretrained(CONFIG['output_dir'])
    
    print("Training complete!")

if __name__ == "__main__":
    main()
```

#### 10.1.5 Evaluation Metrics

After training, evaluate on test set:

```python
# training/evaluate_model.py

def evaluate_model(model_path, test_data_path):
    # Load model
    model = BertForSequenceClassification.from_pretrained(model_path)
    tokenizer = BertTokenizer.from_pretrained(model_path)
    
    # Load test data
    test_data = load_dataset('csv', data_files=test_data_path)
    
    # Predict
    predictions = []
    labels = []
    
    for example in test_data:
        inputs = tokenizer(example['url'], return_tensors='pt', max_length=128, truncation=True, padding=True)
        outputs = model(**inputs)
        pred = torch.argmax(outputs.logits, dim=-1).item()
        predictions.append(pred)
        labels.append(example['label'])
    
    # Compute metrics
    accuracy = accuracy_score(labels, predictions)
    precision = precision_score(labels, predictions, average='weighted')
    recall = recall_score(labels, predictions, average='weighted')
    f1 = f1_score(labels, predictions, average='weighted')
    
    # Confusion matrix
    cm = confusion_matrix(labels, predictions)
    
    # Classification report
    report = classification_report(labels, predictions, target_names=['safe', 'suspicious', 'malicious'])
    
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print("\nConfusion Matrix:")
    print(cm)
    print("\nClassification Report:")
    print(report)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'confusion_matrix': cm,
        'classification_report': report
    }
```

**Target Performance:**
- Accuracy: >90%
- Precision (malicious class): >92%
- Recall (malicious class): >88%
- F1-Score: >90%

### 10.2 CLIP Usage for Image Analysis

#### 10.2.1 Strategy
CLIP will be used **without additional fine-tuning** (zero-shot learning). The pre-trained CLIP model will be used for:
- Computing image-text similarities
- Brand logo analysis
- Phishing page detection

Fine-tuning CLIP is **optional** and only if zero-shot performance is insufficient.

#### 10.2.2 Zero-Shot Evaluation

```python
# training/evaluate_clip.py

import torch
import clip
from PIL import Image

def evaluate_clip_zero_shot(image_dir, labels):
    # Load CLIP model
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model, preprocess = clip.load("ViT-B/32", device=device)
    
    # Text prompts
    text_prompts = [
        "a legitimate company logo",
        "a fake logo",
        "a phishing website screenshot"
    ]
    text_tokens = clip.tokenize(text_prompts).to(device)
    
    # Evaluate on images
    correct = 0
    total = 0
    
    for image_path, true_label in zip(image_dir, labels):
        image = preprocess(Image.open(image_path)).unsqueeze(0).to(device)
        
        with torch.no_grad():
            image_features = model.encode_image(image)
            text_features = model.encode_text(text_tokens)
            
            # Cosine similarity
            similarity = (image_features @ text_features.T).softmax(dim=-1)
            predicted_label = similarity.argmax().item()
        
        if predicted_label == true_label:
            correct += 1
        total += 1
    
    accuracy = correct / total
    print(f"CLIP Zero-Shot Accuracy: {accuracy:.4f}")
    return accuracy
```

**If zero-shot accuracy <70%:** Consider fine-tuning CLIP with logo dataset.

#### 10.2.3 Optional CLIP Fine-Tuning

If needed, fine-tune CLIP vision encoder with frozen text encoder:

```python
# Fine-tune only the vision encoder
for param in model.transformer.parameters():  # Text encoder
    param.requires_grad = False

for param in model.visual.parameters():  # Vision encoder
    param.requires_grad = True

# Train with contrastive loss
```

### 10.3 Training Pipeline

```
Step 1: Data Preparation
    └─> Load and split datasets
    └─> Preprocess URLs and images

Step 2: BERT Training
    └─> Fine-tune BERT on URL dataset
    └─> Monitor validation loss
    └─> Save best checkpoint

Step 3: BERT Evaluation
    └─> Evaluate on test set
    └─> Compute metrics
    └─> Generate classification report
    └─> Analyze errors

Step 4: CLIP Evaluation
    └─> Test zero-shot performance
    └─> Decide if fine-tuning needed
    └─> (Optional) Fine-tune CLIP

Step 5: Integration Testing
    └─> Test models in Flask app
    └─> Measure inference time
    └─> Optimize for production

Step 6: Documentation
    └─> Document model performance
    └─> Document limitations
    └─> Create model cards
```

---

## 11. SECURITY CONSIDERATIONS

### 11.1 Input Validation

#### 11.1.1 URL Validation

```python
# app/utils/validation.py

import re
from urllib.parse import urlparse

def validate_url(url):
    """Validate URL format and security."""
    if not url or len(url) > 2048:
        return False, "URL too long or empty"
    
    try:
        parsed = urlparse(url)
        
        # Block internal/private IPs
        if parsed.hostname:
            ip_pattern = r'^(127\.|10\.|172\.(1[6-9]|2[0-9]|3[0-1])\.|192\.168\.)'
            if re.match(ip_pattern, parsed.hostname):
                return False, "Internal IP addresses not allowed"
        
        # Block localhost
        if parsed.hostname in ['localhost', '0.0.0.0', '::1']:
            return False, "Localhost not allowed"
        
        # Block file:// and other dangerous schemes
        if parsed.scheme not in ['http', 'https']:
            return False, "Only HTTP/HTTPS URLs allowed"
        
        return True, "Valid"
    
    except Exception as e:
        return False, f"Invalid URL: {str(e)}"
```

#### 11.1.2 File Upload Validation

```python
# app/utils/validation.py

ALLOWED_IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}
ALLOWED_VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mov', '.mkv'}
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_VIDEO_SIZE = 100 * 1024 * 1024  # 100 MB

def validate_file_upload(file, file_type='image'):
    """Validate uploaded file."""
    if not file or not file.filename:
        return False, "No file provided"
    
    # Check extension
    ext = Path(file.filename).suffix.lower()
    
    if file_type == 'image':
        if ext not in ALLOWED_IMAGE_EXTENSIONS:
            return False, f"Invalid file type. Allowed: {ALLOWED_IMAGE_EXTENSIONS}"
        max_size = MAX_IMAGE_SIZE
    elif file_type == 'video':
        if ext not in ALLOWED_VIDEO_EXTENSIONS:
            return False, f"Invalid file type. Allowed: {ALLOWED_VIDEO_EXTENSIONS}"
        max_size = MAX_VIDEO_SIZE
    else:
        return False, "Invalid file type"
    
    # Check file size
    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)
    
    if file_size > max_size:
        return False, f"File too large. Max size: {max_size / (1024*1024)}MB"
    
    # Check MIME type
    mime_type = magic.from_buffer(file.read(1024), mime=True)
    file.seek(0)
    
    if file_type == 'image' and not mime_type.startswith('image/'):
        return False, "File is not a valid image"
    
    if file_type == 'video' and not mime_type.startswith('video/'):
        return False, "File is not a valid video"
    
    return True, "Valid"
```

### 11.2 Secure File Handling

```python
# app/utils/file_handler.py

import os
import uuid
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'data/uploads/'

def save_uploaded_file(file, file_type='image'):
    """Securely save uploaded file."""
    # Generate unique filename
    unique_id = str(uuid.uuid4())
    ext = Path(file.filename).suffix.lower()
    secure_name = f"{unique_id}{ext}"
    
    # Create upload directory if not exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # Save file
    file_path = os.path.join(UPLOAD_FOLDER, secure_name)
    file.save(file_path)
    
    return file_path

def cleanup_file(file_path):
    """Delete temporary file."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        print(f"Error cleaning up file {file_path}: {e}")
```

### 11.3 SSRF Protection

```python
# app/utils/validation.py

import socket

def check_ssrf(url):
    """Check if URL targets internal resources (SSRF protection)."""
    try:
        hostname = urlparse(url).hostname
        if not hostname:
            return True, "No hostname"
        
        # Resolve hostname to IP
        ip = socket.gethostbyname(hostname)
        
        # Check if private IP
        from ipaddress import ip_address, ip_network
        
        private_networks = [
            ip_network('10.0.0.0/8'),
            ip_network('172.16.0.0/12'),
            ip_network('192.168.0.0/16'),
            ip_network('127.0.0.0/8'),
            ip_network('169.254.0.0/16'),  # Link-local
            ip_network('::1/128'),  # IPv6 localhost
            ip_network('fc00::/7'),  # IPv6 private
        ]
        
        addr = ip_address(ip)
        for network in private_networks:
            if addr in network:
                return False, f"Private IP detected: {ip}"
        
        return True, "Safe"
    
    except Exception as e:
        return False, f"DNS resolution error: {e}"
```

### 11.4 Rate Limiting

```python
# app/middleware/rate_limit.py

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

# Apply to specific routes
@app.route('/api/scan/url', methods=['POST'])
@limiter.limit("10 per minute")
def scan_url():
    # ...
```

### 11.5 Secure Headers

```python
# app/__init__.py

from flask import Flask
from flask_talisman import Talisman

app = Flask(__name__)

# Enable security headers
Talisman(app, 
    force_https=False,  # Set True in production
    content_security_policy={
        'default-src': "'self'",
        'script-src': ["'self'", "'unsafe-inline'"],
        'style-src': ["'self'", "'unsafe-inline'"],
        'img-src': ["'self'", "data:"],
    }
)

@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response
```

### 11.6 Error Handling

```python
# app/utils/error_handler.py

import logging

logger = logging.getLogger(__name__)

@app.errorhandler(Exception)
def handle_error(e):
    # Log full error
    logger.error(f"Error: {str(e)}", exc_info=True)
    
    # Return sanitized error to user
    if app.debug:
        return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'An internal error occurred'}), 500
```

### 11.7 Security Checklist

- [ ] All user inputs validated and sanitized
- [ ] File uploads validated (type, size, content)
- [ ] SSRF protection implemented
- [ ] Rate limiting enabled
- [ ] Secure headers configured
- [ ] No automatic URL visiting
- [ ] No execution of uploaded files
- [ ] Temporary files cleaned up
- [ ] Error messages sanitized (no stack traces)
- [ ] HTTPS enforced in production
- [ ] CSRF protection enabled
- [ ] SQL injection prevented (parameterized queries)
- [ ] Secrets stored in environment variables (not code)
- [ ] Logging configured (no sensitive data logged)
- [ ] Dependencies regularly updated

---

## 12. TESTING STRATEGY

### 12.1 Testing Levels

#### 12.1.1 Unit Tests

Test individual components in isolation.

```python
# tests/test_bert_detector.py

import pytest
from app.engines.bert_detector import BERTDetector

@pytest.fixture
def detector():
    return BERTDetector(model_path='models/bert/')

def test_detect_safe_url(detector):
    result = detector.predict("https://www.google.com")
    assert result['prediction'] == 'safe'
    assert result['confidence'] > 0.8

def test_detect_malicious_url(detector):
    result = detector.predict("http://phishing-site-login-verify.com")
    assert result['prediction'] in ['suspicious', 'malicious']
    assert result['confidence'] > 0.6

def test_detect_long_url(detector):
    long_url = "http://example.com/" + "a" * 200
    result = detector.predict(long_url)
    # Should handle long URLs gracefully
    assert 'prediction' in result
```

```python
# tests/test_threat_scorer.py

import pytest
from app.engines.threat_scorer import ThreatScorer

def test_safe_classification():
    scorer = ThreatScorer()
    result = scorer.calculate_threat_score(
        bert_result={'prediction': 'safe', 'confidence': 0.95},
        clip_result={'suspicion_score': 0.1}
    )
    assert result['threat_classification'] == 'safe'
    assert result['threat_score'] < 30

def test_malicious_classification():
    scorer = ThreatScorer()
    result = scorer.calculate_threat_score(
        bert_result={'prediction': 'malicious', 'confidence': 0.92},
        clip_result={'suspicion_score': 0.85},
        url_features={'has_suspicious_keywords': True}
    )
    assert result['threat_classification'] == 'malicious'
    assert result['threat_score'] > 70
```

#### 12.1.2 Integration Tests

Test interaction between components.

```python
# tests/test_api.py

import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app('testing')
    with app.test_client() as client:
        yield client

def test_url_scan_api(client):
    response = client.post('/api/scan/url', json={
        'url': 'https://www.google.com'
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'success'
    assert 'threat_score' in data['results']

def test_image_upload_api(client):
    with open('tests/fixtures/test_image.png', 'rb') as img:
        response = client.post('/api/scan/image', data={
            'image': img
        }, content_type='multipart/form-data')
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'clip_analysis' in data['results']
```

#### 12.1.3 End-to-End Tests

Test complete user workflows.

```python
# tests/test_e2e.py

def test_complete_url_scan_workflow(client):
    # 1. Submit URL for scanning
    response = client.post('/api/scan/url', json={
        'url': 'http://suspicious-url.com'
    })
    assert response.status_code == 200
    scan_id = response.get_json()['scan_id']
    
    # 2. Check scan appears in history
    response = client.get('/api/history')
    history = response.get_json()['scans']
    assert any(scan['scan_id'] == scan_id for scan in history)
    
    # 3. Download report
    response = client.get(f'/api/reports/{scan_id}?format=json')
    assert response.status_code == 200
```

### 12.2 Test Coverage Goals

- Unit test coverage: >70%
- Critical paths (detection engines): >90%
- API endpoints: 100%

### 12.3 Testing Tools

```python
# requirements-dev.txt

pytest==7.4.0
pytest-cov==4.1.0
pytest-flask==1.2.0
pytest-mock==3.11.1
hypothesis==6.82.0
faker==19.3.0
```

### 12.4 Continuous Integration

```yaml
# .github/workflows/ci.yml

name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Run tests
      run: |
        pytest tests/ --cov=app --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
```

---

## 13. DEVELOPMENT TASKS

### 13.1 Task Breakdown

#### Phase 1: Project Setup (Week 1)
- [ ] Review and finalize specification
- [ ] Set up Git repository structure
- [ ] Create virtual environment
- [ ] Install base dependencies
- [ ] Set up .gitignore
- [ ] Initialize Flask project structure
- [ ] Configure logging
- [ ] Set up database schema

#### Phase 2: Data Preparation (Week 2)
- [ ] Download phishing URL datasets
- [ ] Download benign URL datasets
- [ ] Clean and preprocess URL data
- [ ] Split data into train/val/test sets
- [ ] Collect logo images
- [ ] Organize image datasets
- [ ] Create dataset documentation

#### Phase 3: BERT Model Training (Week 3)
- [ ] Implement BERT training script
- [ ] Fine-tune BERT on URL dataset
- [ ] Evaluate model performance
- [ ] Generate classification report
- [ ] Save trained model
- [ ] Document model performance and limitations

#### Phase 4: BERT Detection Engine (Week 4)
- [ ] Implement BERTDetector class
- [ ] Load trained model
- [ ] Implement URL preprocessing
- [ ] Implement inference pipeline
- [ ] Add error handling
- [ ] Write unit tests
- [ ] Optimize inference speed

#### Phase 5: CLIP Analysis Engine (Week 5)
- [ ] Implement CLIPAnalyzer class
- [ ] Load CLIP model
- [ ] Implement image preprocessing
- [ ] Implement similarity computation
- [ ] Define text prompts
- [ ] Calculate suspicion scores
- [ ] Write unit tests

#### Phase 6: OCR and QR Detection (Week 6)
- [ ] Install Tesseract OCR
- [ ] Implement OCRExtractor class
- [ ] Implement image preprocessing for OCR
- [ ] Implement text extraction
- [ ] Implement URL detection in text
- [ ] Implement QRDetector class
- [ ] Implement QR code detection
- [ ] Implement QR decoding
- [ ] Write unit tests

#### Phase 7: Video Analysis Engine (Week 7)
- [ ] Implement VideoAnalyzer class
- [ ] Implement frame extraction
- [ ] Integrate CLIP analysis per frame
- [ ] Integrate OCR per frame
- [ ] Integrate QR detection per frame
- [ ] Implement results aggregation
- [ ] Optimize processing speed
- [ ] Write unit tests

#### Phase 8: Threat Scoring Engine (Week 8)
- [ ] Implement ThreatScorer class
- [ ] Define scoring weights
- [ ] Implement weighted score calculation
- [ ] Implement threat classification logic
- [ ] Implement confidence calculation
- [ ] Implement indicator aggregation
- [ ] Make thresholds configurable
- [ ] Write unit tests

#### Phase 9: Prevention Engine (Week 9)
- [ ] Implement PreventionEngine class
- [ ] Define warning levels
- [ ] Generate warning messages
- [ ] Create recommendation templates
- [ ] Implement explanation generation
- [ ] Write unit tests

#### Phase 10: Flask Backend API (Week 10)
- [ ] Implement Flask app factory
- [ ] Create API blueprints
- [ ] Implement URL scan API
- [ ] Implement image scan API
- [ ] Implement QR scan API
- [ ] Implement video scan API
- [ ] Implement history API
- [ ] Implement report API
- [ ] Implement statistics API
- [ ] Add request validation
- [ ] Add error handling
- [ ] Add rate limiting
- [ ] Write API tests

#### Phase 11: Database Integration (Week 11)
- [ ] Implement database models
- [ ] Implement repository classes
- [ ] Implement CRUD operations
- [ ] Integrate with API layer
- [ ] Add database migrations
- [ ] Write database tests

#### Phase 12: Frontend Dashboard (Week 12-13)
- [ ] Design UI mockups
- [ ] Create base template
- [ ] Implement dashboard page
- [ ] Implement URL scanner page
- [ ] Implement image scanner page
- [ ] Implement QR scanner page
- [ ] Implement video scanner page
- [ ] Implement history page
- [ ] Implement report page
- [ ] Add navigation and sidebar
- [ ] Style with cybersecurity theme
- [ ] Add charts and visualizations
- [ ] Make responsive

#### Phase 13: Integration and Testing (Week 14)
- [ ] Integrate all modules
- [ ] Run end-to-end tests
- [ ] Test with real phishing samples
- [ ] Optimize performance
- [ ] Fix bugs
- [ ] Test on different platforms
- [ ] Load testing

#### Phase 14: Security Hardening (Week 15)
- [ ] Implement all security measures
- [ ] Security audit
- [ ] Penetration testing
- [ ] Fix vulnerabilities
- [ ] Code review

#### Phase 15: Documentation (Week 16)
- [ ] Write README.md
- [ ] Write API documentation
- [ ] Write deployment guide
- [ ] Write user guide
- [ ] Create model cards
- [ ] Document limitations
- [ ] Create demo video
- [ ] Prepare academic report

#### Phase 16: Deployment and Presentation (Week 17)
- [ ] Deploy locally
- [ ] (Optional) Deploy to cloud
- [ ] Prepare presentation slides
- [ ] Practice demo
- [ ] Final testing
- [ ] Submit project

---

## 14. ACCEPTANCE CRITERIA

### 14.1 Functional Acceptance Criteria

#### AC-1: URL Scanning
- [ ] User can submit a URL via web form
- [ ] System returns threat classification within 5 seconds
- [ ] System displays threat score (0-100)
- [ ] System displays confidence score
- [ ] System lists detected indicators
- [ ] System provides security recommendations
- [ ] Scan result is saved to database
- [ ] User can view scan in history

#### AC-2: Image Scanning
- [ ] User can upload image (PNG, JPG, JPEG, GIF, WEBP)
- [ ] System rejects files >10MB
- [ ] System performs CLIP analysis
- [ ] System performs OCR extraction
- [ ] System detects QR codes (if present)
- [ ] System analyzes extracted URLs
- [ ] System returns combined threat assessment
- [ ] Temporary files are cleaned up

#### AC-3: QR Code Scanning
- [ ] User can upload image with QR code
- [ ] System detects and decodes QR code
- [ ] System extracts URL from QR data
- [ ] System analyzes extracted URL
- [ ] System displays QR location
- [ ] System handles multiple QR codes

#### AC-4: Video Scanning
- [ ] User can upload video (MP4, AVI, MOV, MKV)
- [ ] System rejects files >100MB
- [ ] System extracts frames at 1 FPS
- [ ] System analyzes each frame
- [ ] System identifies highest-risk frames
- [ ] System provides video-level threat score
- [ ] Processing completes within reasonable time (<60s for 30s video)

#### AC-5: Dashboard
- [ ] Dashboard displays total scans
- [ ] Dashboard shows scan breakdown by type
- [ ] Dashboard shows threat distribution
- [ ] Dashboard displays recent scan activity
- [ ] Dashboard shows statistics charts

#### AC-6: Scan History
- [ ] History page lists all past scans
- [ ] User can filter by scan type
- [ ] User can filter by threat classification
- [ ] User can sort by date or score
- [ ] User can view detailed results
- [ ] User can download reports
- [ ] User can delete old scans

#### AC-7: Reports
- [ ] User can generate detailed report for each scan
- [ ] Reports include all detection module outputs
- [ ] Reports include explanations
- [ ] User can download report as JSON
- [ ] User can download report as PDF (optional)

### 14.2 Non-Functional Acceptance Criteria

#### AC-8: Performance
- [ ] URL scan completes in <2 seconds (95th percentile)
- [ ] Image scan completes in <5 seconds (95th percentile)
- [ ] Dashboard loads in <1 second
- [ ] System handles 5 concurrent scans
- [ ] Database queries complete in <100ms

#### AC-9: Security
- [ ] All file uploads validated
- [ ] SSRF protection active
- [ ] Rate limiting enforced
- [ ] No automatic URL visiting
- [ ] No execution of uploaded files
- [ ] Secure headers configured
- [ ] Input sanitization implemented
- [ ] Error messages sanitized

#### AC-10: Reliability
- [ ] System handles model loading failures gracefully
- [ ] System handles invalid inputs without crashing
- [ ] System logs errors appropriately
- [ ] Database operations use transactions
- [ ] Temporary files always cleaned up

#### AC-11: Usability
- [ ] UI is intuitive and easy to navigate
- [ ] Loading indicators shown for long operations
- [ ] Error messages are clear and helpful
- [ ] Threat levels color-coded (green/yellow/red)
- [ ] UI is responsive (mobile-friendly)
- [ ] Confidence scores displayed to indicate uncertainty

#### AC-12: Code Quality
- [ ] Code follows PEP 8 guidelines
- [ ] All functions have docstrings
- [ ] Test coverage >70%
- [ ] No critical security vulnerabilities
- [ ] Configuration externalized (not hardcoded)

### 14.3 AI Model Acceptance Criteria

#### AC-13: BERT Model Performance
- [ ] Accuracy >90% on test set
- [ ] Precision (malicious class) >92%
- [ ] Recall (malicious class) >88%
- [ ] F1-Score >90%
- [ ] Model limitations documented

#### AC-14: CLIP Analysis
- [ ] Zero-shot accuracy >70% on logo dataset
- [ ] Similarity scores correctly computed
- [ ] Uncertainty acknowledged when confidence <60%
- [ ] No false claims about definitive logo verification

#### AC-15: Threat Scoring
- [ ] Scoring is consistent and reproducible
- [ ] Thresholds are configurable
- [ ] Contributing indicators listed
- [ ] Confidence reflects certainty appropriately

---

## 15. PROJECT TIMELINE

### 15.1 Gantt Chart (17 Weeks)

| Phase | Weeks | Tasks | Dependencies |
|-------|-------|-------|--------------|
| 1. Project Setup | 1 | Repository setup, Flask initialization, database schema | None |
| 2. Data Preparation | 2 | Dataset collection, cleaning, splitting | Phase 1 |
| 3. BERT Training | 3 | Model training, evaluation, documentation | Phase 2 |
| 4. BERT Engine | 4 | Implementation, testing, optimization | Phase 3 |
| 5. CLIP Engine | 5 | Implementation, testing | Phase 4 |
| 6. OCR & QR | 6 | Implementation, testing | Phase 5 |
| 7. Video Analysis | 7 | Implementation, testing | Phase 6 |
| 8. Threat Scoring | 8 | Implementation, testing | Phase 7 |
| 9. Prevention Engine | 9 | Implementation, testing | Phase 8 |
| 10. Flask API | 10 | API development, validation, testing | Phase 9 |
| 11. Database | 11 | Integration, repositories, testing | Phase 10 |
| 12. Frontend | 12-13 | Dashboard, scanner pages, styling | Phase 11 |
| 13. Integration | 14 | End-to-end testing, bug fixes | Phase 12 |
| 14. Security | 15 | Security hardening, audit | Phase 13 |
| 15. Documentation | 16 | README, guides, reports | Phase 14 |
| 16. Deployment | 17 | Deployment, presentation prep | Phase 15 |

**Total Duration:** 17 weeks (approximately 4 months)

### 15.2 Milestones

| Milestone | Week | Deliverable |
|-----------|------|-------------|
| M1: Project Initialized | 1 | Repository set up, structure in place |
| M2: Datasets Ready | 2 | All datasets collected and preprocessed |
| M3: BERT Model Trained | 3 | Fine-tuned BERT model with evaluation report |
| M4: Detection Engines Complete | 9 | All AI engines implemented and tested |
| M5: API Complete | 11 | Full REST API functional |
| M6: Frontend Complete | 13 | Web dashboard fully functional |
| M7: Integration Complete | 14 | All modules integrated, end-to-end tests pass |
| M8: Security Hardened | 15 | Security measures implemented and tested |
| M9: Documentation Complete | 16 | All documentation written |
| M10: Project Delivered | 17 | Final presentation and submission |

---

## 16. RISK ASSESSMENT

### 16.1 Technical Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| BERT model insufficient accuracy | Medium | High | Use larger dataset, try domain-specific BERT (e.g., CyBERT), ensemble methods |
| CLIP zero-shot performance poor | Medium | Medium | Fine-tune CLIP on logo dataset, adjust text prompts |
| Tesseract OCR accuracy issues | High | Low | Implement image preprocessing, use multiple OCR passes |
| Model inference too slow | Low | Medium | Use smaller models (DistilBERT), optimize preprocessing, batch processing |
| Dataset licensing issues | Low | High | Use only open datasets with clear licenses, document sources |
| Model files too large for GitHub | High | Low | Use Git LFS or store models externally (Google Drive, Hugging Face) |

### 16.2 Resource Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Insufficient GPU resources for training | Medium | Medium | Use free colab/kaggle, train on CPU with smaller batch size |
| Dataset collection time-consuming | High | Medium | Use existing datasets, parallelize collection scripts |
| Model training takes too long | Medium | Low | Use pre-trained models, reduce epochs, smaller dataset |

### 16.3 Schedule Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Underestimated complexity | High | High | Prioritize core features, reduce optional features |
| Integration issues | Medium | High | Incremental integration, continuous testing |
| Scope creep | Medium | Medium | Stick to specification, track changes |

### 16.4 Security Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Uploaded files contain malware | Medium | High | No file execution, scan with antivirus (optional), sandbox uploads |
| SSRF attacks | Low | High | Strict input validation, IP blocking, no auto-visiting |
| Denial of service via large files | Medium | Medium | File size limits, rate limiting |
| Model poisoning (adversarial examples) | Low | Medium | Document limitations, no claim of 100% accuracy |

---

## CONCLUSION

This specification provides a complete blueprint for developing **PhishGuard AI**, a production-ready AI-powered phishing detection system. The project combines state-of-the-art NLP (BERT), computer vision (CLIP), OCR, and QR detection technologies into a unified threat assessment platform.

Key highlights:
- **Modular architecture** for maintainability and scalability
- **Multi-modal threat detection** (URLs, images, videos, QR codes)
- **Unified threat scoring** combining multiple AI signals
- **Professional cybersecurity dashboard** for monitoring and reporting
- **Security-first design** with comprehensive input validation and protection
- **Thorough testing strategy** ensuring reliability
- **Clear acceptance criteria** for project evaluation
- **Realistic timeline** with defined milestones

The project is designed to be academically rigorous, technically sophisticated, and practically useful. It demonstrates proficiency in AI/ML, cybersecurity, full-stack development, and software engineering best practices.

---

**Next Steps:**
1. Review and approve this specification
2. Begin Phase 1: Project Setup
3. Follow the development tasks sequentially
4. Track progress against milestones
5. Maintain documentation throughout development

**Important Notes:**
- Do not proceed with implementation until this specification is reviewed and approved
- Do not make claims about model capabilities without empirical validation
- Document all limitations and uncertainties
- Preserve existing repository work
- Commit regularly with meaningful messages
- Test continuously, not just at the end

---

**Document Control:**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2024-12-11 | AI Assistant | Initial specification |

**Approval:**

- [ ] Student Approved
- [ ] Faculty Advisor Approved (if applicable)
- [ ] Ready for Implementation

---

END OF SPECIFICATION DOCUMENT
