# 🛡️ PhishGuard AI

### AI-Powered Phishing URL, Website, and Multimedia Threat Detection & Prevention System

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3-green?logo=flask)](https://flask.palletsprojects.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.15-ee4c2c?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Transformers](https://img.shields.io/badge/Transformers-5.27-ffd21e?logo=huggingface&logoColor=white)](https://huggingface.co/docs/transformers/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.10-f7931e?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-5.1-5c3ee8?logo=opencv&logoColor=white)](https://opencv.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A university B.Tech mini-project: a multi-modal, explainable phishing detection platform combining a fine-tuned **BERT** URL classifier, a **RandomForest** ML baseline, deterministic URL forensics, OCR, QR decoding, logo similarity, and video frame analysis — all fused into a transparent threat score inside a dark cybersecurity dashboard.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Objectives](#-objectives)
- [Key Features](#-key-features)
- [AI/ML Models & Methodology](#-aiml-models--methodology)
- [Multimedia Threat Detection](#-multimedia-threat-detection)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Dataset Details](#-dataset-details)
- [Installation (Windows)](#-installation-windows)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [User Guide](#-user-guide)
- [Project Structure](#-project-structure)
- [Testing](#-testing)
- [Security Measures](#-security-measures)
- [Screenshots](#-screenshots)
- [Known Limitations](#-known-limitations)
- [Future Enhancements](#-future-enhancements)
- [University Mini-Project Info](#-university-mini-project-info)
- [Author](#-author)
- [License](#-license)

---

## 🎯 Overview

PhishGuard AI detects phishing across **five input modalities** — URLs, QR codes, images/screenshots, logos, and videos — using a modular pipeline where every engine emits structured evidence. A unified threat scorer fuses those signals into a verdict (`safe` / `suspicious` / `malicious`) with **separate risk and confidence scores** and a plain-language explanation, so every detection is auditable and explainable.

The application ships with user authentication, per-user scan history, analytics dashboards, PDF/CSV/JSON report export, and an admin panel — all backed by a local SQLite database.

## ⚠️ Problem Statement

Phishing attacks increasingly abuse URLs, QR codes, fake login screenshots, brand impersonation, and multimedia lures. Traditional rule-based filters miss novel lures, while blacklists lag behind newly registered domains. A system that combines semantic URL understanding, classical ML, and media forensics — with explainable output — is needed for modern threat awareness and education.

## 🎯 Objectives

- Detect phishing URLs using deep learning **and** interpretable features
- Extract and analyze embedded threats from QR codes, images, logos, and videos
- Provide explainable verdicts (indicators + recommendations), not just a score
- Keep all processing local-first with graceful degradation (no fabricated signals)
- Deliver a professional, responsive web dashboard suitable for demonstration

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔗 URL Scanner | BERT + RandomForest + 20+ lexical features + threat intel + local reputation |
| 📷 QR Scanner | Decodes QR payloads and analyzes embedded URLs without visiting them |
| 🖼️ Image/Screenshot Scanner | OCR text extraction (Tesseract), phishing keyword analysis |
| 🏷️ Logo Similarity | Perceptual-hash/reference comparison (optional CLIP support) |
| 🎬 Video Scanner | OpenCV frame sampling with aggregated per-frame analysis |
| 🧠 Unified Threat Scoring | Weighted, explainable verdict with separate risk & confidence |
| 👤 Auth & History | Registration, login, per-user scan history |
| 📊 Analytics | Verdict/type distributions from real database records |
| 📄 Reports | PDF, CSV, and JSON export per scan |
| 🛡️ Admin Panel | Users, scans, classification stats, audit log |
| 🔒 Security | Upload validation, SSRF protection, rate limiting, security headers |

## 🤖 AI/ML Models & Methodology

| Component | Role | Details |
|---|---|---|
| **BERT URL classifier** | Primary URL phishing detection | `bert-base-uncased` fine-tuned on the enhanced dataset (2 epochs, CPU) |
| **RandomForest baseline** | Comparison/ensemble signal | sklearn model on 20 engineered URL features |
| **URL Feature Extractor** | Explainable indicators | Length, entropy, IP host, keywords, brand impersonation, TLS, etc. |
| **OCR (Tesseract)** | Text/URL extraction from images | Optional external binary; degrades gracefully if absent |
| **QR decoder** | Embedded URL extraction | pyzbar / OpenCV |
| **Logo similarity** | Impersonation signal | Perceptual hash vs. reference image; optional OpenAI CLIP |
| **Video analyzer** | Frame-level media analysis | OpenCV sampling → per-frame OCR/QR/URL aggregation |

**Scoring methodology:** each engine emits a `ModuleResult` (score, indicators, availability). `ThreatScorer` applies per-scan-type weights, produces a 0–100 **risk score**, a separate **confidence score** (evidence coverage), and a verdict with contributing factors, limitations, and recommendations. Unavailable modules reduce confidence rather than fabricate signals.

**Measured results (enhanced test split, n = 1,495, domain-grouped):**

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| BERT (fine-tuned) | 0.9050 | 0.9055 | 0.9050 | 0.9049 |
| RandomForest baseline | 0.7980 | 0.7663 | 0.8268 | 0.7954 |

## 🖼️ Multimedia Threat Detection

- **QR codes** — payload decoded locally; embedded URL fed through the same URL analysis pipeline
- **Images/screenshots** — Tesseract OCR extracts text; phishing keywords and embedded URLs contribute to the score
- **Logos** — similarity against a user-supplied reference image flags impersonation attempts
- **Video** — sampled frames are analyzed for text, QR codes, and URLs; the highest-risk frame is reported

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Browser - Dark Dashboard] -->|HTML / JSON| B[Flask App]
    B --> C[Pages Blueprint]
    B --> D[API Blueprint /api/v1]
    B --> E[Security Layer<br/>validation · hashing · rate limit · headers]
    B --> F[ScanService]
    B --> G[ThreatIntel<br/>optional APIs + local fallback]
    B --> H[ReportService<br/>PDF / CSV / JSON]
    F --> I[DetectionPipeline]
    I --> J[URLFeatureExtractor]
    I --> K[BERTDetector]
    I --> L[BaselineDetector]
    I --> M[MediaAnalyzer<br/>OCR · QR · Logo · Video]
    I --> N[ThreatScorer]
    F --> O[(SQLite<br/>phishguard.db)]
    C --> P[Jinja2 Templates]
    D --> Q[app/static JS/CSS]
```

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web UI
    participant A as API
    participant P as Pipeline
    participant D as DB
    U->>W: Submit URL / upload file
    W->>A: POST /api/v1/scan/*
    A->>A: Validate input (scheme, host, upload sniffing)
    A->>P: analyze_url / analyze_image / analyze_video
    P->>P: Run available engines → ModuleResults
    P->>P: ThreatScorer → verdict + risk + confidence
    A->>D: Persist scan, indicators, module results
    A-->>W: JSON result → redirect to /result/<id>
    U->>W: View explanation, indicators, reports
```

## 🧰 Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python 3.9+, Flask 2.3, Werkzeug, Jinja2 |
| Database | SQLite3 (parameterized queries, indexed) |
| Deep Learning | PyTorch 2.15, HuggingFace Transformers 5.27, BERT |
| Classical ML | scikit-learn 1.10 (RandomForest, LogisticRegression), joblib, NumPy, pandas |
| Computer Vision | OpenCV 5.1, Pillow, pytesseract, pyzbar, qrcode, reportlab |
| Security | Password hashing (Werkzeug), session cookies (HttpOnly/SameSite), rate limiting, SSRF rules, security headers + CSP |
| Frontend | HTML5, CSS3 (custom dark theme), vanilla JS |
| Testing | pytest, pytest-flask, pytest-cov |

## 📊 Dataset Details

**Enhanced URL dataset** — `data/datasets/urls/processed_enhanced/` (rebuild via `python training/enhance_url_dataset.py`):

| Split | URLs | Phishing | Benign |
|---|---|---|---|
| Train | 7,066 | 3,448 | 3,618 |
| Validation | 1,527 | 717 | 810 |
| Test | 1,495 | 685 | 810 |
| **Total** | **10,088** | **4,850** | **5,238** |

- **Leakage control:** domain-grouped splits — no registered domain appears in more than one split; conflicting domains removed
- **Sources:** Tranco top-sites (benign), OpenPhish feed, Phishing Army public blocklist, PhishTank-style sources, prior processed PhishGuard data
- Dataset files are gitignored (size); the builder script regenerates them deterministically

## 💻 Installation (Windows)

### Prerequisites

- Windows 10/11, **Python 3.9+** (developed on 3.14), Git
- ~2 GB free disk for dependencies + model weights
- *(Optional)* Tesseract-OCR for image text extraction — install from https://github.com/UB-Mannheim/tesseract/wiki or `winget install UB-Mannheim.TesseractOCR`

### Setup

```powershell
git clone https://github.com/shubhamhude-gif/PhishGuard-AI.git
cd PhishGuard-AI

# Recommended: virtual environment
python -m venv venv
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### Optional components

- **Tesseract OCR** — required only for OCR text extraction in image scans; the engine reports itself unavailable otherwise
- **Threat-intel APIs** — set keys in `.env` (see `.env.example`): Google Safe Browsing, URLScan, PhishTank. Without keys, a local reputation fallback is always used
- **CLIP logo analysis** — install the `clip` package to enable neural logo similarity; perceptual-hash fallback works regardless

## ⚙️ Configuration

Copy `.env.example` → `.env` for local overrides (never commit real secrets):

```env
PHISHGUARD_SECRET_KEY=change-me-to-a-long-random-string
PHISHGUARD_DEBUG=false
PHISHGUARD_HOST=127.0.0.1
PHISHGUARD_PORT=5000
PHISHGUARD_DATABASE=phishguard.db
# GOOGLE_SAFE_BROWSING_API_KEY=
# URLSCAN_API_KEY=
# PHISHTANK_API_KEY=
```

Main settings live in `config.yaml` (model paths, thresholds, upload limits, scoring weights, rate limits). If `PHISHGUARD_SECRET_KEY` is unset or left as the placeholder, the app generates an **ephemeral random secret** at startup (sessions reset on restart) — set a real key for persistent sessions.

The SQLite database (`phishguard.db`) is **created and migrated automatically** on first launch via `app/db/schema.sql` — no manual setup needed.

## 🚀 Running the Application

```bash
python run.py
```

Open **http://127.0.0.1:5000** → register an account → start scanning.

> ⚠️ URL scans invoke BERT on CPU and can take ~30–60 s per scan — this is expected on CPU-only hardware.

## 🧭 User Guide

1. **Register/Login** — create an account; scans and history are private per user
2. **Dashboard** — live statistics from your real scan records
3. **Scan page** — five tabs: URL, QR image, Image/screenshot, Logo similarity, Video
4. **Result page** — verdict badge, risk score vs. confidence score, detected indicators table, module breakdown, explanation, recommendations, PDF/CSV buttons
5. **History** — every scan persisted with timestamp, verdict, and scores
6. **Analytics** — Safe/Suspicious/Malicious distributions and scan-type charts
7. **Reports** — per-scan PDF/CSV/JSON downloads
8. **Admin** — log in as `admin` to view all users, scans, and statistics

Safe demo inputs are in `demo/` (`sample_urls.txt`, `qr_phish.png`, `qr_safe.png`, `screenshot.png`, `sample.mp4`). The app **never visits submitted URLs and never executes uploaded files**.

## 📁 Project Structure

```
PhishGuard-AI/
├── app/
│   ├── __init__.py          # Flask app factory, config, security headers
│   ├── auth.py              # login_required / admin_required decorators
│   ├── db.py + db/schema.sql# SQLite layer + schema (auto-migrated)
│   ├── security.py          # validation, hashing, rate limit, SSRF rules
│   ├── repositories/        # data access
│   ├── engines/             # contracts, BERT/baseline detectors,
│   │                        #   URL features, media analyzers, scorer, pipeline
│   ├── services/            # scan orchestration, threat intel, reports
│   ├── routes/              # pages.py + api.py (/api/v1)
│   ├── templates/           # dark cybersecurity UI (Jinja2)
│   └── static/              # CSS + JS
├── models/
│   ├── bert/                # fine-tuned BERT checkpoint (weights gitignored)
│   └── baseline/            # sklearn RandomForest + metrics JSON
├── data/
│   ├── datasets/urls/       # raw + processed + enhanced URL datasets
│   ├── uploads/             # temporary uploads (gitignored)
│   └── reports/             # generated reports (gitignored)
├── training/                # dataset enhancement, BERT & baseline training
├── tests/                   # unit + backend integration tests
├── demo/                    # safe sample URLs/files for demonstration
├── results/                 # model evaluation artifacts (JSON)
├── config.yaml              # application configuration
├── requirements.txt         # pinned dependencies
├── .env.example             # environment variable template
├── run.py                   # application entry point
└── LICENSE                  # MIT
```

## 🧪 Testing

```bash
python -m pytest -q
```

**Latest verified result: 33 passed, 0 failed, 0 skipped** (~62% coverage).

Coverage includes: URL feature extraction, threat scoring, auth flows, scan APIs (URL/image/QR/logo/video), report downloads, admin authorization, IDOR protection, upload validation (empty/oversized/fake/traversal), SSRF rejection (localhost, private IPs, decimal/hex/octal IP notations), and project structure/config sanity.

## 🔒 Security Measures

- **Authentication:** Werkzeug password hashing, signed session cookies (HttpOnly, SameSite=Lax, 8h expiry), login rate limiting
- **Authorization:** role-based admin access; per-user scan scoping (IDOR tested → 403)
- **Upload security:** extension whitelist + size caps + magic-byte verification; files never executed
- **SSRF hygiene:** http/https only, no embedded credentials, localhost/private/reserved IPs rejected (including alternate notations); submitted URLs are **never fetched**
- **Web hardening:** CSP, `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy`, `Permissions-Policy`
- **Secrets:** no credentials committed; placeholder secret auto-replaced with ephemeral key; `.env.example` provided
- **Audit trail:** register/login/scan events logged to `admin_audit_log`

## 📸 Screenshots

> _Screenshot section — capture the running app and add images here later._
>
> Suggested shots: **Dashboard** (`/`), **Scan Result** (`/result/<id>`), **Analytics** (`/analytics`), **Admin panel** (`/admin`).
>
> Example once added:
> `![Dashboard](docs/screenshots/dashboard.png)`

## ⚠️ Known Limitations

- BERT inference is CPU-bound (~30–60 s per URL scan)
- OCR requires the external Tesseract binary (installed locally during development; engine degrades gracefully without it)
- Logo similarity uses a perceptual-hash fallback; full CLIP analysis is optional
- Live threat-intel providers need API keys; local heuristics are used otherwise
- Multimedia analysis is heuristic (OCR keywords, QR payloads, frame aggregation), not deep-trained classifiers
- Rate limiting is per-process (single-instance demo scope)
- This is **in-application** detection and warning — not system-wide browser protection

## 🚀 Future Enhancements

- GPU deployment / ONNX-optimized inference for faster scans
- Fine-tuned CLIP logo classifier trained on a branded logo dataset
- URL shortener expansion and redirect-chain analysis (with safe fetching policy)
- Browser extension integration for real-time URL warnings
- PostgreSQL backend + async task queue for production scale
- Scheduled threat-intel feed ingestion and domain reputation caching

## 🎓 University Mini-Project Info

- **Project:** PhishGuard AI — AI-Powered Phishing URL, Website, and Multimedia Threat Detection & Prevention System
- **Course:** B.Tech Information Technology — Cybersecurity Mini-Project
- **Institution:** University mini-project submission
- **Dataset:** 10,088 URLs (domain-grouped splits, leakage-controlled)
- **Models:** fine-tuned BERT (test F1 0.9049) + RandomForest baseline (test F1 0.7954)
- **Tests:** 33 automated tests passing

## 👤 Author

**Shubham Hude** — [@shubhamhude-gif](https://github.com/shubhamhude-gif)

## 🔗 Repository

📦 https://github.com/shubhamhude-gif/PhishGuard-AI

## 📄 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with ❤️ for Cybersecurity Education**

⭐ Star this repository if you find it helpful!

</div>
