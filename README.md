# 🛡️ PhishGuard AI

### AI-Powered Phishing URL Detection & Prevention System

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3-green?logo=flask)](https://flask.palletsprojects.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.15-ee4c2c?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Transformers](https://img.shields.io/badge/Transformers-5.27-ffd21e?logo=huggingface&logoColor=white)](https://huggingface.co/docs/transformers/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.10-f7931e?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A university B.Tech mini-project: an explainable phishing URL detection platform combining a fine-tuned **BERT** classifier, a **RandomForest** ML baseline, deterministic URL forensics, and optional threat-intelligence lookups — fused into a transparent threat score inside a dark cybersecurity dashboard.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Objectives](#-objectives)
- [URL-Only Scope](#-url-only-scope)
- [Key Features](#-key-features)
- [AI/ML Methodology](#-aiml-methodology)
- [Dataset Details](#-dataset-details)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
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

PhishGuard AI analyzes submitted URLs for phishing indicators using a modular pipeline. Every engine emits structured evidence (`ModuleResult`), and a unified `ThreatScorer` fuses those signals into a verdict — `safe`, `suspicious`, or `malicious` — with **separate risk and confidence scores**, contributing factors, limitations, and plain-language recommendations.

The application includes user authentication, per-user scan history, analytics dashboards, PDF/CSV/JSON report export, and an admin panel — all backed by a local SQLite database.

## ⚠️ Problem Statement

Phishing attacks increasingly rely on lookalike domains, URL shorteners, brand impersonation, and social-engineering keywords. Blacklists lag behind newly registered domains, while purely rule-based filters miss novel lures. A system combining semantic URL understanding (deep learning) with interpretable lexical features and threat intelligence — producing explainable verdicts — is needed for effective phishing awareness and prevention.

## 🎯 Objectives

- Detect phishing URLs using deep learning **and** interpretable hand-crafted features
- Provide explainable verdicts (indicators + recommendations), not just a score
- Keep all processing local-first with graceful degradation — no fabricated signals
- Deliver a professional, responsive web dashboard suitable for demonstration

## 🔗 URL-Only Scope

This version of PhishGuard AI is **exclusively a URL phishing detection system**. It accepts only `http://`/`https://` URLs (bare domains are normalized to `https://`) and performs **no fetching** of submitted URLs — analysis is purely lexical, model-based, and reputation-based. Multimedia scanning (QR codes, images, screenshots, logos, video) is out of scope and has been removed.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔗 URL Scanner | BERT + RandomForest baseline + 20+ lexical features + threat intel + local reputation |
| 🧠 Explainable Scoring | Weighted fusion → risk score, confidence score, verdict, contributing factors |
| 🌐 URL Validation | Scheme/host checks, credential rejection, SSRF protection (private/reserved IPs blocked) |
| 🛡️ Threat Intelligence | Optional Google Safe Browsing / URLScan / PhishTank providers + local reputation fallback |
| 👤 Auth & History | Registration, login, per-user scan history |
| 📊 Analytics | Verdict distribution charts from real database records |
| 📄 Reports | PDF, CSV, and JSON export per scan |
| 🛡️ Admin Panel | Users, scans, classification stats, audit log |
| 🔒 Security | Rate limiting, security headers + CSP, hashed passwords, session hardening |

## 🤖 AI/ML Methodology

| Component | Role | Details |
|---|---|---|
| **BERT URL classifier** | Primary phishing detection | `bert-base-uncased` fine-tuned on the enhanced dataset (2 epochs, CPU) |
| **RandomForest baseline** | Comparison/ensemble signal | sklearn model on engineered URL features |
| **URL Feature Extractor** | Explainable indicators | Length, entropy, IP host, subdomains, keywords, brand impersonation, TLS, suspicious TLDs, shorteners |
| **Threat Intelligence** | External reputation | Optional API providers; deterministic local blocklist fallback |
| **Local Reputation** | Heuristic signals | Domain/keyword heuristics independent of external services |
| **ThreatScorer** | Unified verdict | Weighted fusion, confidence coverage, thresholds, explainable output |

**Scoring methodology:** each engine emits a `ModuleResult` (risk score, confidence, indicators, availability). `ThreatScorer` applies per-signal weights, renormalizes over available signals, produces a 0–100 **risk score**, a separate **confidence score** (evidence coverage), and a verdict with contributing factors, limitations, and recommendations. Unavailable modules reduce confidence rather than fabricate signals.

**Measured results (enhanced test split, n = 1,495, domain-grouped):**

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| BERT (fine-tuned) | 0.9050 | 0.9055 | 0.9050 | 0.9049 |
| RandomForest baseline | 0.7980 | 0.7663 | 0.8268 | 0.7954 |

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
- Validation tooling: `python training/validate_dataset.py` (duplicates, domain overlap, class balance, URL validity)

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
    F --> I[ScanPipeline]
    I --> J[URLFeatureExtractor]
    I --> K[BERTDetector]
    I --> L[BaselineDetector]
    I --> M[ThreatScorer]
    F --> N[(SQLite<br/>phishguard.db)]
    C --> O[Jinja2 Templates]
    D --> P[app/static JS/CSS]
```

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web UI
    participant A as API
    participant P as Pipeline
    participant D as DB
    U->>W: Submit URL
    W->>A: POST /api/v1/scan/url
    A->>A: Validate URL (scheme, host, SSRF rules)
    A->>P: analyze_url(url)
    P->>P: BERT + features + intel + reputation → ModuleResults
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
| Classical ML | scikit-learn 1.10 (RandomForest), joblib, NumPy, pandas |
| Security | Password hashing (Werkzeug), session cookies (HttpOnly/SameSite), rate limiting, SSRF rules, security headers + CSP |
| Reports | ReportLab (PDF), CSV, JSON |
| Frontend | HTML5, CSS3 (custom dark theme), vanilla JS |
| Testing | pytest, pytest-flask |

## 💻 Installation (Windows)

### Prerequisites

- Windows 10/11, **Python 3.9+** (developed on 3.14), Git
- ~2 GB free disk for dependencies + model weights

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

- **Threat-intel APIs** — set keys in `.env` (see `.env.example`): Google Safe Browsing, URLScan, PhishTank. Without keys, a local reputation fallback is always used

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

Main settings live in `config.yaml` (model paths, thresholds, scoring weights, rate limits). If `PHISHGUARD_SECRET_KEY` is unset or left as the placeholder, the app generates an **ephemeral random secret** at startup (sessions reset on restart) — set a real key for persistent sessions.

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
3. **Scan page** — enter a URL and click **Scan URL**
4. **Result page** — verdict badge, risk score vs. confidence score, detected indicators table, module breakdown, explanation, recommendations, PDF/CSV buttons
5. **History** — every scan persisted with timestamp, verdict, and scores
6. **Analytics** — Safe/Suspicious/Malicious distributions
7. **Reports** — per-scan PDF/CSV/JSON downloads
8. **Admin** — log in as `admin` to view all users, scans, and statistics

Safe demo URLs are in `demo/sample_urls.txt`. The app **never visits submitted URLs**.

## 📁 Project Structure

```
PhishGuard-AI/
├── app/
│   ├── __init__.py          # Flask app factory, config, security headers
│   ├── auth.py              # login_required / admin_required decorators
│   ├── db.py + db/schema.sql# SQLite layer + schema (auto-migrated)
│   ├── security.py          # URL validation, hashing, rate limit, SSRF rules
│   ├── repositories/        # data access
│   ├── engines/             # contracts, BERT/baseline detectors,
│   │                        #   URL features, threat scorer, pipeline
│   ├── services/            # scan orchestration, threat intel, reports
│   ├── routes/              # pages.py + api.py (/api/v1)
│   ├── templates/           # dark cybersecurity UI (Jinja2)
│   └── static/              # CSS + JS
├── models/
│   ├── bert/                # fine-tuned BERT checkpoint (weights gitignored)
│   └── baseline/            # sklearn RandomForest + metrics JSON
├── data/
│   ├── datasets/urls/       # raw + processed + enhanced URL datasets
│   └── reports/             # generated reports (gitignored)
├── training/                # dataset enhancement, BERT & baseline training, validation
├── tests/                   # unit + backend integration tests
├── scripts/                 # dataset download helpers
├── demo/                    # safe sample URLs for demonstration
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

Tests cover: URL feature extraction, threat scoring, auth flows, scan APIs, report downloads, admin authorization, IDOR protection, URL validation (empty/malformed/SSRF/private-IP/alternate-notation rejection), and project structure/config sanity.

## 🔒 Security Measures

- **Authentication:** Werkzeug password hashing, signed session cookies (HttpOnly, SameSite=Lax, 8h expiry), login rate limiting
- **Authorization:** role-based admin access; per-user scan scoping (IDOR tested → 403)
- **URL validation:** http/https only, no embedded credentials, localhost/private/reserved IPs rejected (including decimal/hex/octal notations); submitted URLs are **never fetched**
- **Web hardening:** CSP, `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy`, `Permissions-Policy`, request size cap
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
- Live threat-intel providers need API keys; local heuristics are used otherwise
- Detection is lexical/model-based — it does not fetch or render target pages, so it cannot detect content-level phishing (e.g., fake login forms served on a clean domain)
- Rate limiting is per-process (single-instance demo scope)
- This is **in-application** detection and warning — not system-wide browser protection

## 🚀 Future Enhancements

- GPU deployment / ONNX-optimized inference for faster scans
- URL shortener expansion and redirect-chain analysis (with safe fetching policy)
- Domain reputation caching and scheduled threat-intel feed ingestion
- Browser extension integration for real-time URL warnings
- PostgreSQL backend + async task queue for production scale

## 🎓 University Mini-Project Info

- **Project:** PhishGuard AI — AI-Powered Phishing URL Detection & Prevention System
- **Course:** B.Tech Information Technology — Cybersecurity Mini-Project
- **Dataset:** 10,088 URLs (domain-grouped splits, leakage-controlled)
- **Models:** fine-tuned BERT (test F1 0.9049) + RandomForest baseline (test F1 0.7954)
- **Scope:** URL-only detection; no file/media uploads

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
