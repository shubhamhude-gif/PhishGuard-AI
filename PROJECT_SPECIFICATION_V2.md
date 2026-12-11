# PhishGuard AI — Comprehensive Project Specification v2.3

**Project Title:** PhishGuard AI: An AI-Powered, Explainable Phishing URL and Multimedia Threat Detection & Prevention System

**Version:** 2.3 - University B.Tech Mini-Project Edition (Phase 4 Status Update)  
**Date:** December 12, 2026  
**Project Type:** Third-Year B.Tech IT Cybersecurity Mini-Project  
**Repository:** PhishGuard-AI (Existing repository; preserve all completed work)  
**Target Audience:** University Faculty, Industry Reviewers, Technical Viva Panel

---

## TABLE OF CONTENTS

1. [Project Status Overview](#1-project-status-overview)
2. [Revised Project Objective](#2-revised-project-objective)
3. [Completed Work Summary](#3-completed-work-summary)
4. [Comprehensive Feature Set](#4-comprehensive-feature-set)
5. [System Architecture](#5-system-architecture)
6. [Technical Stack](#6-technical-stack)
7. [Database Design](#7-database-design)
8. [User Authentication and Authorization](#8-user-authentication-and-authorization)
9. [Professional Dashboard and User Experience](#9-professional-dashboard-and-user-experience)
10. [Detailed Scan Result and Explainability](#10-detailed-scan-result-and-explainability)
11. [Admin Dashboard](#11-admin-dashboard)
12. [Threat Intelligence Integration](#12-threat-intelligence-integration)
13. [Module Specifications](#13-module-specifications)
14. [Report Generation](#14-report-generation)
15. [Security Requirements](#15-security-requirements)
16. [Testing and Quality Assurance](#16-testing-and-quality-assurance)
17. [Development Phases](#17-development-phases)
18. [Quality Requirements](#18-quality-requirements)
19. [Known Limitations](#19-known-limitations)
20. [University Demonstration Guide](#20-university-demonstration-guide)
21. [Next Steps](#21-next-steps)
22. [Appendix](#22-appendix)

---

## 1. PROJECT STATUS OVERVIEW

### 1.1 Current State

**Repository:** `C:\Users\shubh\OneDrive\Documents\PhishURL\PhishGuard-AI`

**Completed phases:**

- Phase 1: Project setup — COMPLETE
- Phase 2: Dataset acquisition and preparation — COMPLETE with documented limitations
- Phase 3: BERT URL model training and evaluation — COMPLETE
- Phase 4: Feature extraction and unified threat scoring — COMPLETE

**Current implementation state:**

- Trained BERT model exists under `models/bert/`
- URL dataset exists under `data/datasets/urls/processed/`
- Phase 4 engine contracts, URL feature extractor, and threat scorer exist under `app/engines/`
- Phase 4 scoring configuration exists in `config.yaml`
- OCR/QR/image/logo/video engines, threat-intelligence providers, API routes, templates, authentication, database tables, and dashboard pages are not yet implemented
- Phase 4 completion is recorded in `PHASE_4_COMPLETE.md`; scoring methodology is documented in `docs/SCORING.md`

**Current gate:** Phase 5 — Dataset Enhancement and Training Preparation is required and may run in parallel with Phase 6 detection-pipeline work. Phase 7 backend work can proceed against the completed Phase 4 scoring contracts.

### 1.2 Actual Completed Metrics

The following metrics are taken from the completed Phase 3 training report and must not be altered or exaggerated:

| Metric | Reported Value | Interpretation |
|---|---:|---|
| Test accuracy | 97.70% | Measured on 87 test URLs |
| Test precision | 97.79% | Measured on 87 test URLs |
| Test recall | 97.70% | Measured on 87 test URLs |
| Test F1 score | 97.70% | Measured on 87 test URLs |
| Phishing recall | 100.00% | No phishing URLs missed in the test split |
| Benign recall | 95.00% | Two benign URLs were false positives |
| Dataset size | 580 URLs | 406 train, 87 validation, 87 test |

These results apply only to the current BERT URL classifier and current dataset. They do not represent live-world detection accuracy, multimedia detection accuracy, threat-intelligence accuracy, or the future unified scoring engine.

### 1.3 Project Evolution

**Original scope:**

- BERT-based URL phishing detection
- CLIP-based logo analysis
- Basic Flask dashboard

**Current scope:**

- BERT-based URL detection — COMPLETE
- URL feature extraction and explainable threat scoring — COMPLETE (engine layer; backend integration pending)
- Dataset enhancement and training preparation — REQUIRED FUTURE PHASE
- OCR, QR, image, screenshot, logo/reference, and video analysis pipeline — PARTIALLY PREPARED (shared contracts/scoring only; media modules pending)
- Threat-intelligence provider integration with local fallback — PLANNED
- User authentication, scan ownership, and per-user history — PLANNED
- Professional cybersecurity dashboard — PLANNED
- Admin dashboard — PLANNED
- Security analytics — PLANNED
- PDF and CSV reporting — PLANNED
- Database persistence, security controls, testing, and documentation — PLANNED

---

## 2. REVISED PROJECT OBJECTIVE

### 2.1 Primary Goal

Develop a substantial, modular, full-stack cybersecurity mini-project suitable for a university B.Tech IT demonstration. The system must provide explainable AI-assisted phishing threat analysis across URL, QR, image, screenshot, logo/reference, and video inputs, while maintaining honest reporting, security controls, user authentication, and professional presentation quality.

### 2.2 Scope Definition

**This is not:**

- A single-model URL classifier with a basic form
- A toy dashboard with hard-coded statistics
- A system that fabricates detection results or model accuracy
- A browser extension or enterprise security product
- A real-time network firewall or browser-level blocking system

**This is:**

- A multi-module threat-analysis platform
- An explainable cybersecurity dashboard backed by a real database
- A university project with documented limitations and reproducible testing
- A professional full-stack application suitable for viva demonstration
- A modular architecture that can be extended after submission

### 2.3 Success Criteria

**Technical success:**

- Preserve all completed Phase 1–3 artifacts
- Implement URL feature extraction and unified threat scoring without changing completed model files
- Provide structured explanations for every detection
- Store scan results in a relational database
- Provide user login, registration, logout, roles, and per-user history
- Provide admin views for users, scans, statistics, and system health
- Generate PDF and CSV reports from real scan records
- Support safe external threat-intelligence checks with deterministic local fallback
- Implement input validation, CSRF protection, rate limiting, secure file handling, and safe error handling
- Achieve responsive, accessible, premium-looking frontend pages
- Pass unit, integration, security, and manual demonstration checks

**Academic success:**

- Clear viva explanation of model outputs, threat scores, confidence, and limitations
- Honest disclosure of dataset size and model performance
- No fabricated metrics, detections, or external intelligence results
- Complete documentation and reproducible setup instructions
- Dataset enhancement and training preparation are not skipped

**Professional success:**

- Modular, maintainable code
- Separation of engines, services, repositories, routes, and templates
- Consistent API contracts and error responses
- Security-first handling of URLs, uploads, credentials, and external APIs
- Polished UI suitable for final project demonstration

---

## 3. COMPLETED WORK SUMMARY

### 3.1 Phase 1 — Project Setup

**Status:** COMPLETE

Completed artifacts include:

- Full application directory structure under `app/`
- Dataset, model, training, test, docs, and data directories
- `requirements.txt`
- `config.yaml`
- Package initialization files
- Git repository and ignore rules
- Initial documentation files

### 3.2 Phase 2 — Data Preparation

**Status:** COMPLETE with documented limitations

Completed artifacts include:

- URL dataset preparation scripts
- Dataset validation scripts
- Processed train/validation/test CSV files
- Dataset documentation
- Automated download support for supported sources

Prepared dataset:

| Split | Total | Benign | Phishing |
|---|---:|---:|---:|
| Train | 406 | 205 | 201 |
| Validation | 87 | 45 | 42 |
| Test | 87 | 40 | 47 |
| Total | 580 | 290 | 290 |

Validation properties:

- No duplicate URLs across splits
- Domain-level separation to reduce leakage
- Balanced class distribution
- Valid URL format checks

Known limitations:

- Dataset is small relative to the original 40,000 URL target
- Only two URL sources were successfully acquired
- Logo dataset was unavailable
- Multimedia datasets were not fully acquired

### 3.3 Phase 3 — BERT Training

**Status:** COMPLETE

Completed artifacts include:

- `training/train_bert.py`
- `training/evaluate_bert.py`
- `models/bert/` trained model files
- `results/bert/` evaluation output
- `PHASE_3_TRAINING_REPORT.md`

Important reporting rule:

- All dashboard statistics, reports, and documentation must distinguish completed-model metrics from planned-system capabilities.
- The system must not display the BERT test accuracy as if it were live detection accuracy.
- Any future retrained model must be evaluated separately before its metrics replace the current reported metrics.

---

## 4. COMPREHENSIVE FEATURE SET

### 4.1 Detection and Analysis Modules

#### 4.1.1 URL Phishing Detection — COMPLETE

**Technology:** Fine-tuned `bert-base-uncased` classifier

**Current capability:**

- URL preprocessing
- BERT inference
- Benign/phishing probability output
- Confidence score
- Saved trained model under `models/bert/`

**Planned integration:**

- URL validation before inference
- Feature extraction
- Threat-intelligence enrichment
- Unified scoring
- Structured explanation
- Database persistence
- PDF/CSV report generation

#### 4.1.2 URL Feature Extraction — COMPLETE

**Status:** Implemented in Phase 4  
**Location:** `app/engines/url_feature_extractor.py`  
**Purpose:** Extract deterministic URL characteristics that can be explained independently of the neural model.

**Required features:**

- URL length
- Domain length
- Subdomain count
- IP-address usage
- HTTPS usage
- Non-standard port usage
- Special-character count
- Digit ratio
- URL shortener detection
- Suspicious keyword detection
- Suspicious TLD detection
- Domain entropy
- Punycode or homoglyph indicators where safely detectable
- URL encoding anomalies

**Rules:**

- Features must be deterministic and testable
- Every feature must have a plain-language explanation
- Features must not execute or visit the submitted URL
- Feature contribution must be capped so lexical signals cannot dominate model and intelligence evidence without explanation

#### 4.1.3 OCR Text Extraction — PLANNED

**Purpose:** Extract visible text from uploaded images, screenshots, and video frames.

**Technology:** Tesseract OCR through `pytesseract`, with preprocessing where needed.

**Outputs:**

- Extracted text
- Detected URLs
- Suspicious keywords
- Confidence or quality indicators where available
- Source location metadata where practical

#### 4.1.4 QR Code Detection — PLANNED

**Purpose:** Detect and decode QR codes in images and video frames.

**Technology:** OpenCV QR detection/decoding.

**Outputs:**

- Number of QR codes detected
- Decoded payload
- Extracted URLs
- Non-URL payload classification
- Per-URL analysis results

#### 4.1.5 Image and Screenshot Analysis — PLANNED

**Purpose:** Analyze uploaded images or screenshots as a threat surface.

**Capabilities:**

- OCR text extraction
- URL extraction from text
- QR detection where present
- Suspicious keyword detection
- Optional visual/logo signal when a legitimate implementation is available
- Aggregated result linked to the parent scan

**Constraints:**

- No automatic execution of embedded content
- File type, size, and content validation
- Temporary-file cleanup
- Clear explanation that image analysis is best-effort OCR/vision analysis, not proof of maliciousness

#### 4.1.6 Logo and Brand Impersonation Analysis — CONDITIONAL

**Status:** Dataset acquisition was blocked during Phase 2. This module remains conditional rather than guaranteed.

**Possible approaches:**

1. Reference-image comparison supplied by an authorized user or administrator
2. A newly acquired legitimate logo dataset in the dataset-enhancement phase
3. Visual similarity only if a suitable model and evaluation data are available
4. Defer the module if no legitimate dataset or reference strategy is available

**Rules:**

- Do not claim brand-impersonation detection without dataset-backed evaluation
- Do not use scraped logos or unlicensed bulk datasets
- Clearly label reference-image matching as similarity analysis, not identity verification

#### 4.1.7 Video Threat Analysis — PLANNED

**Purpose:** Analyze uploaded video files frame-by-frame for visible URLs, QR codes, and suspicious text.

**Capabilities:**

- Configurable frame extraction rate
- Frame-count and duration limits
- OCR and QR analysis per selected frame
- URL analysis for detected links
- Timeline of findings
- Highest-risk frame references
- Aggregated video-level result

**Constraints:**

- CPU-only processing must be assumed unless GPU support is verified
- Large files require strict limits and progress reporting
- Analysis must not execute embedded media or links

#### 4.1.8 Modular AI Pipeline — PARTIALLY PREPARED

**Status:** Shared contracts and scoring are implemented; media modules remain planned  
**Completed:** `app/engines/contracts.py`, `app/engines/threat_scorer.py`  
**Pending:** OCR, QR, image/screenshot, logo/reference, and video module implementations

All detection modules must share a common pipeline contract:

```text
Input
  -> validation
  -> normalization
  -> module-specific extraction
  -> signal normalization
  -> unified threat scoring
  -> explanation generation
  -> persistence
  -> report generation
```

Each module must return a standardized result object containing raw findings, normalized signals, explanations, errors, and metadata. Modules must fail independently where possible so one unavailable provider or extractor does not invalidate the entire scan.

### 4.2 User-Facing Features

#### 4.2.1 User Authentication

- User registration
- Login and logout
- Password hashing
- Session management
- Role-based access for regular users and administrators
- Per-user scan history
- Password reset deferred unless required; document as limitation if not implemented

#### 4.2.2 Professional Cybersecurity Dashboard

- Real database-backed KPI cards
- Live-looking periodic refresh using actual database queries
- Threat distribution charts for Safe, Suspicious, and Malicious records
- Scan activity over time
- Recent scans table
- Quick links to scanner pages
- System/module status indicators
- Empty-state messaging when no scans exist

Important: dashboard values must be calculated from database records only. The UI may refresh periodically, but it must not display simulated, hard-coded, or fabricated statistics.

#### 4.2.3 Scanner Pages

- URL scanner
- Image/screenshot scanner
- QR scanner
- Video scanner
- Optional logo/reference scanner if module is implemented

Each scanner must provide:

- Input validation
- Upload progress where applicable
- Loading and error states
- Result summary
- Link to detailed scan-result page
- Report download actions where authorized

#### 4.2.4 Detailed Scan Result Page

Every completed scan must have a detailed result page showing:

- Scan identifier and timestamp
- Input summary
- Scan type
- Verdict: Safe, Suspicious, or Malicious
- Risk score
- Confidence score
- Model/module contributions
- Detected indicators
- Threat-intelligence findings where available
- Explanation for each contributing factor
- Security recommendations
- Data-quality and limitation notes
- PDF and CSV download actions where authorized

#### 4.2.5 User Scan History

- Paginated history for the authenticated user
- Search by input or scan type
- Filter by verdict and date range
- Sort by timestamp, score, or type
- View detailed result
- Download report
- Delete only the user's own scan where permitted

#### 4.2.6 Security Analytics Page

- Charts for Safe, Suspicious, and Malicious detections
- Scan counts by type
- Scan counts over time
- Average and distribution of risk/confidence scores
- Module availability and failure rates where recorded
- User feedback/false-positive counts where collected
- Admin-only aggregate views where appropriate

#### 4.2.7 Report Generation

- Per-scan PDF report
- Per-scan CSV export
- User history CSV export
- Admin aggregate CSV export where authorized
- Reports must contain only persisted scan data and clearly state limitations

#### 4.2.8 Settings and Information Pages

- Configurable scoring thresholds where safe to expose
- Upload limits display
- Model/dataset information page
- Security and privacy notes
- About/limitations page
- Admin-only system settings where applicable

### 4.3 Administration Features

- Admin dashboard
- User list and account status management
- Scan overview across users
- Aggregate statistics
- Threat-intelligence provider health
- Audit log for administrative actions
- Data retention and cleanup controls
- No exposure of password hashes, secrets, or raw sensitive uploads

---

## 5. SYSTEM ARCHITECTURE

### 5.1 High-Level Architecture

```text
Browser / Client
    |
    | HTTPS
    v
Flask Web Application
    |
    +-- Presentation Layer
    |     - Jinja2 templates
    |     - Responsive dashboard UI
    |     - Scanner forms
    |     - Result, history, analytics, admin pages
    |
    +-- Authentication Layer
    |     - Registration/login/logout
    |     - Session management
    |     - Role checks
    |
    +-- API / Route Layer
    |     - Web routes
    |     - REST-style JSON endpoints
    |     - CSRF and rate limiting
    |
    +-- Service Layer
    |     - Scan orchestration
    |     - Threat scoring
    |     - Threat intelligence
    |     - Report generation
    |     - Audit logging
    |
    +-- AI Detection Layer
    |     - BERT URL detector
    |     - URL feature extractor
    |     - OCR extractor
    |     - QR detector
    |     - Image/screenshot analyzer
    |     - Optional logo/reference analyzer
    |     - Video analyzer
    |
    +-- Data Access Layer
    |     - User repository
    |     - Scan repository
    |     - Result repositories
    |     - Report repository
    |     - Audit repository
    |
    v
SQLite Database

External / Optional Services
    - Legitimate threat-intelligence APIs
    - Tesseract OCR binary
    - OpenCV for QR/image/video processing
```

### 5.2 Architectural Principles

- Engines perform analysis only; they do not own persistence or HTTP concerns
- Services coordinate engines, scoring, threat intelligence, and explanations
- Repositories own all database access
- Routes handle HTTP validation, authentication, authorization, and response formatting
- Templates render server-side pages; JavaScript enhances interactivity
- External threat-intelligence providers are optional and never required for a scan to complete
- Every module reports status, evidence, confidence, and limitations
- No suspicious URL is automatically visited or executed

### 5.3 Data Flow

#### URL scan

```text
User submits URL
  -> URL validation and normalization
  -> BERT inference
  -> URL feature extraction
  -> Threat-intelligence lookup
  -> Unified scoring
  -> Explanation generation
  -> Persist scan/result/indicators
  -> Render result page / return JSON
  -> Optional PDF/CSV generation
```

#### Image, QR, and video scans

```text
User uploads file
  -> File validation and temporary storage
  -> Module extraction
      - OCR text
      - QR payloads
      - Selected video frames
      - Optional logo/reference signal
  -> Extracted URL validation
  -> URL analysis for discovered links
  -> Unified scoring
  -> Explanation generation
  -> Persist scan/result/indicators
  -> Render result page / return JSON
  -> Cleanup temporary files
```

---

## 6. TECHNICAL STACK

### 6.1 Backend

- Python 3.9+
- Flask 3.x
- SQLite 3
- Jinja2 templates
- Flask session-based authentication
- Werkzeug password hashing utilities
- Flask-Limiter for rate limiting
- Flask-Talisman or equivalent security headers where compatible
- CSRF protection for state-changing forms
- Parameterized SQL queries or a carefully selected ORM
- Structured logging

### 6.2 AI and Analysis

- PyTorch and Hugging Face Transformers for BERT inference
- OpenCV for QR, image, and video processing
- pytesseract plus Tesseract binary for OCR
- Pillow for image handling
- NumPy, pandas, and scikit-learn where needed
- Optional CLIP only if a legitimate dataset/evaluation path exists

### 6.3 Threat Intelligence

- Provider abstraction layer
- Optional legitimate APIs such as VirusTotal, URLhaus, PhishTank, or Google Safe Browsing where credentials/rate limits permit
- Local deterministic heuristics as mandatory fallback
- Request timeout, retry limit, cache, and graceful degradation

### 6.4 Reporting

- CSV generation using Python standard library
- PDF generation using ReportLab or an approved equivalent
- JSON export for API consumers where appropriate

### 6.5 Frontend

- HTML5
- Jinja2 server-rendered templates
- Custom cybersecurity design system
- Bootstrap 5 may be used for responsive primitives if vendored/self-hosted, but final styling must be custom-themed and premium
- Vanilla JavaScript for progressive enhancement
- Chart.js for analytics and dashboard charts
- Responsive breakpoints for desktop, tablet, and mobile
- Accessibility considerations: labels, keyboard navigation, contrast, focus states, and meaningful status text

### 6.6 Development and Testing

- Git
- pytest for unit/integration tests
- Flask test client for route/API tests
- Manual demonstration checklist
- Documentation in Markdown

---

## 7. DATABASE DESIGN

### 7.1 Design Rules

- Use foreign keys and cascading deletes where appropriate
- Store JSON only for structured variable-length details, not as a replacement for required relational fields
- Store passwords only as secure hashes
- Store scan ownership through `user_id`
- Store provider provenance for threat-intelligence results
- Store explanations and indicator evidence for auditability
- Avoid storing raw uploaded files in the database; store metadata and controlled report artifacts only
- Include schema versioning or migration strategy before production use

### 7.2 Core Tables

#### `users`

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'user',  -- 'user' or 'admin'
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_login_at DATETIME
);
```

#### `scans`

```sql
CREATE TABLE scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    scan_type TEXT NOT NULL,          -- 'url', 'image', 'qr', 'video', 'logo'
    input_summary TEXT NOT NULL,
    input_hash TEXT,
    threat_level TEXT NOT NULL,       -- 'safe', 'suspicious', 'malicious', 'unknown'
    risk_score REAL,
    confidence_score REAL,
    status TEXT NOT NULL DEFAULT 'completed', -- 'pending','completed','failed','partial'
    error_message TEXT,
    source TEXT DEFAULT 'web',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);
```

#### `url_results`

```sql
CREATE TABLE url_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL UNIQUE,
    url TEXT NOT NULL,
    normalized_url TEXT,
    bert_prediction INTEGER,
    bert_confidence REAL,
    feature_summary TEXT,       -- JSON
    threat_intel_summary TEXT,  -- JSON
    explanation TEXT,           -- JSON or structured text reference
    recommendations TEXT,       -- JSON array
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
```

#### `image_results`

```sql
CREATE TABLE image_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL UNIQUE,
    filename TEXT,
    file_size INTEGER,
    mime_type TEXT,
    ocr_text TEXT,
    extracted_urls TEXT,        -- JSON array
    qr_codes_found INTEGER DEFAULT 0,
    qr_decoded_data TEXT,       -- JSON array
    analysis_notes TEXT,
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
```

#### `qr_results`

```sql
CREATE TABLE qr_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL UNIQUE,
    qr_count INTEGER DEFAULT 0,
    qr_data TEXT,               -- JSON array
    extracted_urls TEXT,        -- JSON array
    url_analysis TEXT,          -- JSON array
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
```

#### `video_results`

```sql
CREATE TABLE video_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL UNIQUE,
    filename TEXT,
    file_size INTEGER,
    mime_type TEXT,
    duration_seconds REAL,
    frames_analyzed INTEGER,
    frame_interval_seconds REAL,
    detections_per_frame TEXT,  -- JSON object
    highest_risk_frames TEXT,   -- JSON array
    analysis_notes TEXT,
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
```

#### `logo_results` — conditional

```sql
CREATE TABLE logo_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL UNIQUE,
    reference_label TEXT,
    similarity_score REAL,
    analysis_method TEXT,
    explanation TEXT,
    limitations TEXT,
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
```

#### `threat_indicators`

```sql
CREATE TABLE threat_indicators (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    indicator_type TEXT NOT NULL,   -- 'url_feature','bert','ocr','qr','intel','logo','video'
    indicator_name TEXT NOT NULL,
    indicator_value TEXT,
    weight REAL,
    contribution REAL,
    explanation TEXT,
    source TEXT,                    -- 'local','bert','threat_intel','ocr','qr','video'
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
```

#### `threat_intel_results`

```sql
CREATE TABLE threat_intel_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER,
    url_or_domain TEXT NOT NULL,
    provider TEXT NOT NULL,          -- 'local','virustotal','urlhaus', etc.
    status TEXT NOT NULL,            -- 'clean','suspicious','malicious','unknown','error','unavailable'
    reputation_score REAL,
    checked_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    response_summary TEXT,           -- sanitized JSON
    error_message TEXT,
    cache_expires_at DATETIME,
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE SET NULL
);
```

#### `reports`

```sql
CREATE TABLE reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    user_id INTEGER,
    report_type TEXT NOT NULL,       -- 'pdf','csv'
    file_path TEXT,
    generated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (scan_id) REFERENCES scans(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);
```

#### `audit_logs`

```sql
CREATE TABLE audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    actor_user_id INTEGER,
    action TEXT NOT NULL,
    target_type TEXT,
    target_id INTEGER,
    details TEXT,
    ip_address TEXT,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (actor_user_id) REFERENCES users(id) ON DELETE SET NULL
);
```

### 7.3 Required Query Patterns

- Count scans by `threat_level`
- Count scans by `scan_type`
- Count scans grouped by date
- Retrieve paginated scans for a user
- Retrieve all scans for admin with filters
- Retrieve latest scans for dashboard
- Aggregate average risk and confidence by scan type
- Count failed/partial scans by module/provider
- Retrieve scan detail with related result and indicator rows
- Retrieve report metadata for authorized downloads

---

## 8. USER AUTHENTICATION AND AUTHORIZATION

### 8.1 Authentication Requirements

The application must provide:

- Registration page
- Login page
- Logout action
- Password confirmation during registration
- Server-side password hashing using Werkzeug or an approved password-hashing library
- Session cookies with secure attributes where deployment supports HTTPS
- Session expiry or inactivity timeout
- Login rate limiting
- Clear authentication error messages without revealing whether an account exists where practical

### 8.2 Authorization Requirements

- Regular users can view only their own scans and reports
- Admin users can view aggregate users, scans, analytics, and audit data
- Admin actions must be logged
- Scan ownership must be checked server-side for every detail/report/delete operation
- Direct URL/API access must not bypass authorization
- Uploaded files and reports must not be publicly accessible without authorization

### 8.3 Admin Bootstrap

The first administrator account must not be created through an unauthenticated public registration shortcut.

Preferred approach:

- A command-line setup script creates the initial admin
- Or an environment variable/configuration value defines a one-time bootstrap credential
- The bootstrap process must require an explicit command and must not log secrets

### 8.4 Password Policy

Minimum requirements:

- At least 8 characters
- Mixed character classes recommended
- Server-side validation
- Hashed storage only
- No password logging
- No plaintext password storage in database, reports, logs, or audit details

### 8.5 Session Security

- Rotate or regenerate session identifiers after login where framework permits
- Use `HttpOnly` cookies
- Use `Secure` cookies in HTTPS deployment
- Use `SameSite` protection
- Invalidate session on logout
- Deactivate accounts must lose access on next request

---

## 9. PROFESSIONAL DASHBOARD AND USER EXPERIENCE

### 9.1 Design Direction

The frontend must look like a professional cybersecurity product rather than a classroom project.

Required design qualities:

- Dark cybersecurity theme
- Premium card-based layout
- Clear visual hierarchy
- Consistent spacing and typography
- Color-coded Safe/Suspicious/Malicious states
- Responsive navigation
- Skeleton/loading states for asynchronous operations
- Empty states with useful next actions
- Error states with recovery guidance
- Accessible contrast and keyboard navigation

Suggested palette:

```css
--bg-primary: #0a192f;
--bg-secondary: #111c33;
--bg-card: #16233d;
--border-subtle: #24344f;
--accent-primary: #00d9ff;
--accent-secondary: #0ea5e9;
--text-primary: #e6f1ff;
--text-secondary: #9fb0c8;
--safe: #22c55e;
--suspicious: #f59e0b;
--malicious: #ef4444;
--unknown: #94a3b8;
```

### 9.2 Dashboard Data Requirements

The main dashboard must display statistics derived only from database records:

- Total scans
- Safe scans
- Suspicious scans
- Malicious scans
- Unknown/partial/failed scans where relevant
- Scans by type
- Recent scan activity
- Scan timeline
- Registered user count for admins only
- Module/provider health where recorded

The dashboard may auto-refresh every 10–30 seconds using a safe polling endpoint or server-side refresh. It must label the data as database-backed and must not simulate real-time network monitoring.

### 9.3 Navigation

Regular user navigation:

- Dashboard
- Scanners
  - URL
  - Image/Screenshot
  - QR Code
  - Video
  - Logo/Reference if implemented
- My Scan History
- Analytics
- Reports
- Account/Settings
- About/Limitations

Admin navigation adds:

- Admin Dashboard
- Users
- All Scans
- System/Provider Health
- Audit Logs

### 9.4 Page Requirements

#### Dashboard

- KPI cards
- Threat distribution chart
- Scan timeline chart
- Scan-type breakdown
- Recent scans table
- Quick scan buttons
- Module status panel

#### Scanner pages

- Clear input/upload controls
- Client-side and server-side validation
- Progress indicators
- Result preview or redirect to detailed result page
- Error recovery

#### History page

- Paginated table
- Search and filters
- Sort controls
- Detail/report/delete actions
- CSV export for authorized scope

#### Analytics page

- Safe/Suspicious/Malicious charts
- Scan-type charts
- Time-series charts
- Score distribution charts
- Failure/provider-health charts where data exists

#### Result page

- Full evidence and explanation display
- Report download actions
- User feedback control where implemented

#### Admin pages

- User management table
- Aggregate scan statistics
- Provider health
- Audit log viewer
- Account activation/deactivation

---

## 10. DETAILED SCAN RESULT AND EXPLAINABILITY

### 10.1 Required Result Fields

Every scan result page and API response must include, where applicable:

- `scan_id`
- `scan_type`
- `created_at`
- `input_summary`
- `threat_level`
- `risk_score`
- `confidence_score`
- `status`
- `summary`
- `detected_indicators`
- `module_results`
- `threat_intelligence`
- `explanation`
- `recommendations`
- `limitations`
- `report_urls` where generated

### 10.2 Verdict Definitions

- **Safe:** No significant malicious indicators were detected within the limits of the implemented modules.
- **Suspicious:** One or more indicators suggest risk, but evidence is incomplete or conflicting.
- **Malicious:** Strong evidence indicates phishing or malicious intent.
- **Unknown/Partial:** Analysis could not complete reliably; the UI must not silently convert this into Safe.

### 10.3 Risk Score vs Confidence Score

The UI and documentation must clearly distinguish:

- **Risk score:** normalized assessment of suspicious evidence
- **Confidence score:** certainty of the scoring/model output given available evidence
- **Threat level:** category derived from risk and policy thresholds

A high risk score with low confidence must be displayed differently from a high risk score with high confidence.

### 10.4 Explanation Requirements

Every detected indicator must include:

- Indicator name
- Observed value or evidence summary
- Source module/provider
- Weight or contribution where applicable
- Plain-language explanation
- Whether it increased, decreased, or was neutral to risk
- Limitation or caveat where relevant

Example structure:

```json
{
  "indicator_name": "phishing_keyword_login",
  "source": "url_feature_extractor",
  "observed_value": "login",
  "contribution": 4.0,
  "explanation": "The URL contains the keyword 'login', which is commonly associated with credential phishing pages.",
  "direction": "increase_risk",
  "caveat": "Keyword presence alone is not proof of phishing."
}
```

### 10.5 Anti-Misleading Requirements

The scoring and explanation system must:

- Avoid presenting heuristic signals as certainties
- Avoid calling a URL malicious solely because it is long or contains a keyword
- Mark missing modules/providers as unavailable rather than clean
- Reduce or qualify confidence when evidence is incomplete
- Show `unknown` or `partial` when required analysis fails
- Include a disclaimer that results are advisory and not a guarantee
- Preserve provenance for every score contribution

### 10.6 Recommendations

Recommendations must be evidence-based and generic enough to avoid unsafe advice. Examples:

- Do not enter credentials or payment details
- Verify the destination through an independent trusted channel
- Contact the organization through official contact information
- Report the scan internally if policy requires it
- Do not open QR codes or download files from untrusted sources

---

## 11. ADMIN DASHBOARD

### 11.1 Purpose

Provide administrators with operational visibility into users, scans, reports, providers, and system health.

### 11.2 Required Views

#### Admin overview

- Total users
- Active users
- Total scans
- Scans by verdict
- Scans by type
- Recent administrative actions
- Failed/partial scan count
- Threat-intelligence provider status

#### User management

- Username
- Role
- Account status
- Created date
- Last login
- Scan count
- Actions: activate/deactivate where permitted

#### Scan oversight

- Filterable scan table across users
- Scan type and verdict filters
- Failed scan visibility
- Link to detailed result where authorized
- No unnecessary exposure of raw uploads or secrets

#### Provider health

- Local fallback status
- External API configured/unconfigured status
- Last successful check
- Recent error count
- Timeout/rate-limit events where recorded

#### Audit log

- Admin login-sensitive actions
- User activation/deactivation
- Role changes
- Data cleanup actions
- Report generation where logging is required

### 11.3 Security Rules

- All admin routes require server-side role verification
- Admin actions must be logged
- Admin cannot accidentally expose password hashes or API secrets
- Bulk operations require confirmation and clear scope
- Destructive actions must be explicit and auditable

---

## 12. THREAT INTELLIGENCE INTEGRATION

### 12.1 Purpose

Enrich URL/domain analysis with reputation data from legitimate external sources while retaining a deterministic local fallback.

### 12.2 Provider Model

Threat intelligence must be implemented behind a provider interface:

```python
class ThreatIntelProvider:
    name: str

    def check(self, url: str) -> dict:
        # Returns normalized provider result
```

Normalized result fields:

- provider name
- checked URL/domain
- status
- reputation score where available
- category labels where available
- checked timestamp
- sanitized response summary
- error/status details

### 12.3 Candidate Providers

Possible legitimate providers include:

- VirusTotal API
- URLhaus / abuse.ch
- PhishTank or similar legitimate phishing-feed services
- Google Safe Browsing where API credentials and policy allow
- Custom allowlisted public reputation endpoints

Provider selection must be configurable and documented. API keys must come from environment variables or secure configuration, never committed to the repository.

### 12.4 Safety Rules

- Do not visit or fetch the suspicious target URL directly
- Send only the URL/domain metadata required by the provider API
- Use HTTPS endpoints only
- Enforce timeouts and retry limits
- Cache results with expiration
- Sanitize provider responses before display/storage
- Never expose API keys in frontend responses, logs, reports, or errors
- Rate-limit provider calls
- Fail closed to `unknown` or local fallback rather than treating provider failure as safe

### 12.5 Local Fallback

If external providers are unavailable, unconfigured, rate-limited, or return errors, the system must still complete the scan using:

- BERT prediction
- URL feature extraction
- Local reputation heuristics
- Domain/shortener/TLD/keyword indicators
- Explicit `threat_intelligence_status: unavailable`

The UI must distinguish:

- Provider says malicious
- Provider says clean
- Provider unavailable
- Provider returned unknown
- Local fallback only

### 12.6 Scoring Integration

External reputation may influence the unified score only when:

- The provider result is fresh enough
- The provider status is valid
- The contribution weight is documented
- The result is shown in the explanation section
- Provider failure does not silently count as a clean bill of health

---

## 13. MODULE SPECIFICATIONS

### 13.1 BERT URL Detection Module — COMPLETE

**Location:** `app/engines/bert_detector.py`  
**Status:** Implemented during earlier work; integration pending

Responsibilities:

- Load saved model and tokenizer
- Preprocess URL text
- Return benign/phishing probabilities and confidence
- Handle model loading/inference errors safely

Integration requirements:

- Do not modify trained artifacts unless retraining is explicitly approved
- Wrap inference errors into standardized module results
- Record model/version metadata in scan results where practical

### 13.2 URL Feature Extraction Module — COMPLETE

**Location:** `app/engines/url_feature_extractor.py`  
**Status:** Implemented in Phase 4; returns `ModuleResult` with features, indicators, capped risk score, confidence, explanations, and limitations

Required output example:

```python
{
    "url_length": 87,
    "domain_length": 15,
    "subdomain_count": 2,
    "has_ip": False,
    "has_https": True,
    "has_port": False,
    "special_char_count": 4,
    "digit_ratio": 0.12,
    "has_shortener": False,
    "phishing_keywords": ["verify", "login"],
    "suspicious_tld": False,
    "domain_entropy": 3.42,
    "explanations": []
}
```

Every nonzero feature must map to an explanation entry.

### 13.3 OCR Text Extraction Module — PLANNED

**Location:** `app/engines/ocr_extractor.py`

Required capabilities:

- Preprocess image for OCR where useful
- Extract text using Tesseract
- Extract URLs from text
- Detect configured suspicious keywords
- Return confidence/quality metadata where available
- Handle missing Tesseract binary gracefully

### 13.4 QR Code Detection Module — PLANNED

**Location:** `app/engines/qr_detector.py`

Required capabilities:

- Detect QR codes in image/frame input
- Decode payloads
- Extract URLs from payloads
- Return non-URL payload summary safely
- Support multiple QR codes where possible

### 13.5 Image and Screenshot Analyzer — PLANNED

**Location:** `app/engines/image_analyzer.py`

Required capabilities:

- Coordinate OCR and QR modules
- Extract candidate URLs
- Analyze extracted URLs through the URL pipeline
- Aggregate image-level findings
- Return module status and limitations

### 13.6 Logo and Reference Analyzer — CONDITIONAL

**Location:** `app/engines/logo_analyzer.py`

Required only if a legitimate dataset/reference strategy is available.

Possible capabilities:

- Compare uploaded image to authorized reference images
- Return similarity score and matched reference label
- Explain that similarity is not proof of impersonation
- Store limitations and method metadata

### 13.7 Video Analyzer — PLANNED

**Location:** `app/engines/video_analyzer.py`

Required capabilities:

- Open video safely
- Extract frames at configured interval
- Enforce frame/time limits
- Run OCR/QR per frame
- Analyze extracted URLs
- Aggregate timeline and highest-risk findings
- Clean temporary frames

### 13.8 Threat Intelligence Provider Layer — PLANNED

**Location:** `app/services/threat_intel/` or equivalent

Required capabilities:

- Provider interface
- Configuration-driven provider selection
- Timeout/error handling
- Response normalization
- Cache support
- Local fallback
- Audit-friendly provenance

### 13.9 Unified Threat Scoring Engine — COMPLETE

**Location:** `app/engines/threat_scorer.py`  
**Status:** Implemented in Phase 4; returns `ThreatAnalysisResult` with risk/confidence, verdict, status, module breakdown, missing/unavailable signals, explanation, recommendations, and limitations

Required capabilities:

- Accept normalized signals from all modules
- Normalize each signal to a common evidence scale
- Apply documented weights
- Account for missing/unavailable modules
- Produce risk score, confidence score, threat level, and explanation
- Avoid treating absent evidence as positive evidence
- Support configurable thresholds
- Produce deterministic results for identical inputs where possible

Recommended output:

```python
{
    "risk_score": 64.0,
    "confidence_score": 78.0,
    "threat_level": "suspicious",
    "contributing_factors": [],
    "missing_signals": ["threat_intelligence"],
    "explanation": "...",
    "limitations": ["External threat intelligence was unavailable."]
}
```

Scoring rules:

- Risk score range: 0–100
- Confidence score range: 0–100
- Thresholds configurable, not hard-coded in templates
- Unknown/partial scans must be representable
- Every contribution must be traceable to a stored indicator

### 13.10 Report Service — PLANNED

**Location:** `app/services/report_service.py` or equivalent

Required capabilities:

- Generate PDF for a scan
- Generate CSV for a scan/history/export
- Sanitize user-controlled text in reports
- Store generated report metadata
- Enforce authorization before download
- Avoid embedding secrets or raw credentials

---

## 14. REPORT GENERATION

### 14.1 PDF Report

Each scan PDF must include:

- PhishGuard AI header and report timestamp
- Scan ID, type, input summary, verdict
- Risk score and confidence score
- Summary explanation
- Detected indicators table
- Module/provider results
- Threat-intelligence status and findings where available
- Recommendations
- Limitations and disclaimer
- Generated-by metadata

### 14.2 CSV Export

CSV exports must include consistent columns such as:

- scan_id
- created_at
- user
- scan_type
- input_summary
- threat_level
- risk_score
- confidence_score
- status
- primary_indicator_summary

User exports must be scoped to authorized records. Admin exports must still avoid secrets and unnecessary sensitive data.

### 14.3 Storage and Security

- Store reports under `data/reports/` or configured report directory
- Use randomized or non-guessable filenames where practical
- Do not serve reports through static public paths without authorization checks
- Clean orphaned reports according to retention policy
- Sanitize filenames and user-controlled content
- Record report metadata in the `reports` table

---

## 15. SECURITY REQUIREMENTS

### 15.1 Input Validation

All inputs must be validated server-side:

- URL syntax and scheme
- File extension, MIME type, and actual content where practical
- File size limits
- Username/email/password rules
- Pagination, sorting, and filter parameters
- JSON payload shape and size

### 15.2 URL Safety

- Allow only `http` and `https` where appropriate
- Block `file`, `javascript`, `data`, and other unsafe schemes
- Block localhost and private/internal network targets where SSRF risk exists
- Do not fetch suspicious URLs automatically
- Do not render user-supplied HTML/JavaScript
- Normalize URLs carefully and log only safe summaries where needed

### 15.3 File Upload Security

- Validate extension and content type
- Enforce maximum sizes
- Store uploads outside public static paths
- Use randomized temporary filenames
- Scan/parse files without executing them
- Delete temporary files after processing
- Limit archive-like or malformed files where applicable
- Do not trust client-provided filenames

### 15.4 Authentication and Session Security

- Hash passwords
- Protect login/registration with rate limits
- Use CSRF tokens for state-changing requests
- Enforce authorization on every protected route/API
- Use secure cookie attributes in production
- Log authentication/security events without secrets

### 15.5 API and Threat Intelligence Security

- Require authentication for scan/report/history APIs
- Rate-limit scans and provider calls
- Validate provider endpoints from configuration, not user input
- Do not expose API keys
- Sanitize external API responses
- Treat provider output as untrusted data
- Apply timeouts and bounded retries

### 15.6 Web Security Headers

Where compatible, include:

- `Content-Security-Policy`
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options` or CSP frame protection
- `Referrer-Policy`
- HSTS in HTTPS production deployments

### 15.7 Database Security

- Parameterized queries or ORM-safe queries
- No string-concatenated SQL
- Authorization checks before queries return user data
- No password hashes in logs, reports, or API responses
- Audit destructive/admin actions

### 15.8 Error Handling

- Catch expected exceptions at service boundaries
- Return safe user-facing error messages
- Log detailed errors server-side without secrets
- Never expose stack traces in production
- Preserve partial results where a scan can still produce useful evidence
- Mark failed modules clearly instead of silently omitting them

### 15.9 Dependency and Configuration Security

- Pin dependencies where practical
- Keep secrets out of repository
- Use environment variables or secure local config for API keys
- Document required environment variables
- Avoid committing `.env`, database files, uploads, reports, or model artifacts not intended for version control

---

## 16. TESTING AND QUALITY ASSURANCE

### 16.1 Test Types

#### Unit tests

- URL validation
- URL feature extraction
- Threat-score normalization
- Threat classification thresholds
- Explanation generation
- Password validation/hashing integration
- Threat-intelligence response normalization
- Report filename sanitization
- Provider fallback behavior

#### Integration tests

- BERT inference wrapper
- Feature extractor plus scorer
- Threat-intelligence provider plus fallback
- Scan service persistence
- Auth registration/login/logout
- User ownership enforcement
- Admin authorization
- PDF/CSV generation
- Dashboard statistics queries

#### Route/API tests

- Login/register/logout flows
- Scan endpoints for each supported type
- Unauthorized access denied
- Cross-user access denied
- Pagination/filter validation
- Report download authorization
- Rate-limit behavior where practical

#### Security tests

- SQL injection attempts through filters/search
- XSS attempts through stored input summaries
- CSRF token enforcement
- SSRF/private-IP URL rejection
- Oversized/malformed uploads
- Path traversal in report/download handling
- Secret leakage checks

#### Manual demonstration tests

- URL scan end-to-end
- QR scan end-to-end
- Image/screenshot scan end-to-end
- Video scan with small sample
- Login/admin flows
- PDF/CSV downloads
- Dashboard and analytics correctness against known test records

### 16.2 Test Data Rules

- Use clearly labeled test fixtures
- Do not fabricate production metrics
- Do not present fixture scans as real-world detections
- Any demo data used in a live database must be identifiable as test/demo data or created through real scans during rehearsal

### 16.3 Coverage Target

Target at least 70% coverage for new application logic, with higher emphasis on:

- Authentication/authorization
- Scoring/explanation logic
- Input validation
- Report generation
- Provider fallback

### 16.4 Documentation Tests

- Setup instructions must be followed on a clean environment where practical
- API documentation must match implemented endpoints
- Configuration examples must not contain real secrets

---

## 17. DEVELOPMENT PHASES

### Phase 1 — Project Setup — COMPLETE

**Deliverables:** directory structure, dependencies file, configuration, initial docs.

### Phase 2 — Data Preparation — COMPLETE WITH LIMITATIONS

**Deliverables:** URL dataset, validation scripts, dataset documentation.

### Phase 3 — BERT Training — COMPLETE

**Deliverables:** trained model, training/evaluation scripts, training report.

### Phase 4 — Feature Extraction and Threat Scoring — COMPLETE

**Status:** COMPLETE  
**Duration:** Completed after specification approval  
**Dependencies:** Phase 3 model/config; approved specification v2.2

**Completed tasks:**

1. Implemented `app/engines/contracts.py` for standardized indicators, module results, and threat-analysis results
2. Implemented `app/engines/url_feature_extractor.py`
3. Implemented `app/engines/threat_scorer.py`
4. Integrated BERT-compatible outputs, URL features, and local signal contracts
5. Implemented configurable weights, thresholds, expected signals, and confidence handling
6. Added unit tests for features, scoring, explanations, missing signals, unavailable signals, and edge cases
7. Documented methodology in `docs/SCORING.md` and completion in `PHASE_4_COMPLETE.md`

**Deliverables:**

- `app/engines/contracts.py`
- `app/engines/url_feature_extractor.py`
- `app/engines/threat_scorer.py`
- `tests/test_url_feature_extractor.py`
- `tests/test_threat_scorer.py`
- `docs/SCORING.md`
- `PHASE_4_COMPLETE.md`

**Exit criteria:**

- Deterministic scoring for identical inputs — satisfied
- No fabricated evidence — satisfied
- Unknown/partial states supported — satisfied
- Tests pass — satisfied (`24 passed, 4 skipped` in full suite at completion time)

### Phase 5 — Dataset Enhancement and Training Preparation — REQUIRED

**Status:** NEXT REQUIRED; may run in parallel with Phases 6–9 but must complete before final model/integration claims  
**Duration:** 3–5 days depending on source availability  
**Dependencies:** Legitimate data sources; Phase 2 dataset conventions

**Tasks:**

1. Inventory current URL dataset limitations
2. Acquire or prepare additional legitimate URL/phishing data where available
3. Acquire or prepare QR/image/logo/video datasets from legitimate sources
4. Validate new data for duplicates, leakage, balance, and licensing
5. Update dataset documentation and split strategy
6. Define retraining/evaluation plan for BERT or future models
7. Prepare training configuration without claiming improved accuracy until evaluation is complete
8. Document whether logo/reference analysis is feasible

**Deliverables:**

- Dataset enhancement report
- Updated dataset inventory
- Validation results
- Training preparation plan
- Optional retrained model only if data quality and evaluation justify it

**Rules:**

- Do not skip this phase
- Do not use scraped, unlicensed, or fabricated data
- Do not claim new accuracy before retraining and evaluation
- Preserve existing Phase 2–3 artifacts

### Phase 6 — Detection Pipeline Expansion — READY

**Status:** READY for OCR/QR/image/video work; logo/reference subtask waits for Phase 5 feasibility decision  
**Duration:** 5–7 days  
**Dependencies:** Completed Phase 4 scoring contracts; Phase 5 determines only whether the logo/reference subtask is feasible. OCR, QR, image/screenshot, and video work may proceed while Phase 5 runs in parallel.

**Tasks:**

1. Install/configure Tesseract OCR
2. Implement OCR extractor
3. Implement QR detector
4. Implement image/screenshot analyzer
5. Implement conditional logo/reference analyzer if feasible
6. Implement video analyzer
7. Standardize module outputs and failure states
8. Write unit/integration tests with sample fixtures

**Deliverables:**

- OCR module
- QR module
- Image/screenshot module
- Conditional logo/reference module
- Video module
- Pipeline orchestrator
- Tests and fixtures

### Phase 7 — Backend, Authentication, Database, and Core APIs — PLANNED

**Status:** Planned  
**Duration:** 4–5 days  
**Dependencies:** Completed Phase 4 scoring contract; can proceed alongside Phase 6 using fixtures/mocks where needed

**Tasks:**

1. Implement Flask application factory
2. Implement configuration loading and environment secrets
3. Implement database schema and migrations/init strategy
4. Implement repositories for users, scans, results, indicators, reports, intel, audit logs
5. Implement authentication and authorization
6. Implement scan service orchestration
7. Implement core scan/history/result APIs
8. Add CSRF, rate limits, validation, security headers, and error handling
9. Write route/API tests

**Deliverables:**

- Flask app
- Database schema
- Auth system
- Core APIs
- Security controls
- Backend tests

### Phase 8 — Threat Intelligence, Reporting, and Admin Services — PLANNED

**Status:** Planned  
**Duration:** 3–4 days  
**Dependencies:** Phase 7 database/API foundation; Phase 4 scoring integration

**Tasks:**

1. Implement threat-intelligence provider abstraction
2. Integrate configured legitimate providers
3. Implement local fallback and provenance tracking
4. Implement PDF and CSV report generation
5. Implement admin statistics and audit services
6. Implement provider-health tracking
7. Write tests for fallback, report generation, and admin authorization

**Deliverables:**

- Threat-intelligence service
- Report service
- Admin service layer
- Provider health records
- Tests

### Phase 9 — Premium Frontend and Dashboards — PLANNED

**Status:** Planned  
**Duration:** 5–7 days  
**Dependencies:** Stable APIs from Phases 7–8; can use fixtures during early development

**Tasks:**

1. Implement design system and responsive layout
2. Implement auth pages
3. Implement user dashboard with database-backed statistics
4. Implement scanner pages
5. Implement detailed result pages with explanations
6. Implement history, analytics, reports, settings, and about pages
7. Implement admin dashboard, users, all scans, provider health, and audit views
8. Add JavaScript interactivity and loading/error states
9. Verify responsive and accessible behavior

**Deliverables:**

- Complete Jinja2 template set
- Custom CSS/JS assets
- Dashboard and admin UI
- Responsive frontend

### Phase 10 — Integration, Security, and Performance Testing — PLANNED

**Status:** Planned  
**Duration:** 3–4 days  
**Dependencies:** Phases 4–9

**Tasks:**

1. End-to-end scan flows for all implemented modules
2. Integration tests across engines/services/database
3. Security tests for auth, uploads, CSRF, SSRF, XSS, SQLi, and authorization
4. Performance tests for dashboard, scans, and reports
5. Fix defects and document known limitations
6. Validate that no dashboard/report values are fabricated

**Deliverables:**

- Test suite results
- Security test report
- Performance notes
- Bug-fix log

### Phase 11 — Documentation and Demonstration Preparation — PLANNED

**Status:** Planned  
**Duration:** 2–3 days  
**Dependencies:** Phase 10

**Tasks:**

1. Update README and setup guides
2. Document API endpoints and configuration
3. Document architecture and scoring methodology
4. Document threat-intelligence providers and fallback
5. Prepare user guide and viva explanation notes
6. Prepare demo data/scenarios without fabricating results
7. Create presentation/demo checklist

**Deliverables:**

- Updated documentation
- Setup guide
- API documentation
- Architecture documentation
- Viva preparation notes

### Phase 12 — University Demonstration — PLANNED

**Status:** Planned  
**Duration:** 1 day or as scheduled  
**Dependencies:** Phase 11

**Tasks:**

1. Rehearse login, scanning, result explanation, history, reports, analytics, and admin views
2. Demonstrate explainability and limitations honestly
3. Answer viva questions using documented evidence
4. Submit final project report and repository

**Deliverables:**

- Live demonstration
- Q&A readiness
- Final submission package

### Phase Dependency Summary

```text
Phase 1-3 complete
    |
    v
Phase 4 Feature Extraction & Threat Scoring  [APPROVAL GATE]
    |
    +--------------------------+
    |                          |
    v                          v
Phase 5 Dataset Enhancement  Phase 6 Detection Pipeline
(parallel track)             (OCR/QR/media/logo/video)
    |                          |
    +------------+-------------+
                 |
                 v
Phase 7 Backend/Auth/DB/Core APIs
                 |
                 v
Phase 8 Threat Intel/Reports/Admin Services
                 |
                 v
Phase 9 Premium Frontend/Dashboards
                 |
                 v
Phase 10 Integration/Security/Performance Testing
                 |
                 v
Phase 11 Documentation/Demo Preparation
                 |
                 v
Phase 12 University Demonstration
```

Phase 5 must not be skipped. It can run in parallel with implementation phases, but its findings must be incorporated before final integration claims or logo/model readiness claims.

---

## 18. QUALITY REQUIREMENTS

### 18.1 Code Quality

- PEP 8 style
- Type hints where practical
- Docstrings for public classes/functions
- Meaningful names
- Modular single-responsibility design
- No dead code or placeholder metrics
- No secrets in source control
- Consistent error types and API error format

### 18.2 Documentation Requirements

Required documents:

- `README.md`
- `docs/INSTALLATION.md`
- `docs/API.md`
- `docs/ARCHITECTURE.md`
- `docs/MODEL_TRAINING.md`
- `docs/USER_GUIDE.md`
- `docs/THREAT_INTELLIGENCE.md`
- `docs/SCORING.md`
- `docs/SECURITY.md`
- Phase completion reports for each completed phase

### 18.3 Performance Targets

Targets, not guarantees:

- Dashboard load: under 2 seconds for normal dataset sizes
- URL scan: under 5 seconds including optional provider timeout budget
- Image scan: under 10 seconds for normal image sizes
- QR scan: under 10 seconds
- Video scan: bounded by configured frame/time limits
- PDF generation: under 10 seconds for normal reports
- History page: paginated and under 2 seconds for expected data volume

Performance targets must be measured and reported honestly; unmet targets must be documented.

### 18.4 Accessibility and UX Quality

- Responsive layout down to mobile width
- Keyboard-accessible forms and navigation
- Visible focus states
- Sufficient contrast
- Labels for all form controls
- Non-color-only status indicators
- Loading/error/empty states
- Consistent terminology for Safe/Suspicious/Malicious/Unknown

### 18.5 Academic Integrity

- Report only actual measured metrics
- Disclose dataset size and limitations
- Do not fabricate scan results, provider responses, or user activity
- Clearly distinguish planned, partial, blocked, and complete features
- Cite datasets and external services appropriately
- Preserve raw evidence needed to explain results

---

## 19. KNOWN LIMITATIONS

### 19.1 Dataset and Model Limitations

- Current URL dataset contains only 580 URLs
- Dataset is much smaller than the original target
- BERT metrics apply only to the current test split
- Live-world phishing generalization is unknown
- Logo dataset was unavailable during Phase 2
- Multimedia datasets may be limited or unavailable
- Any future retrained model must be separately evaluated

### 19.2 Threat Intelligence Limitations

- External providers may require API keys, quotas, or paid access
- Provider availability and response formats may change
- Provider results are not real-time guarantees
- Provider failure must not be interpreted as safe
- Local fallback is heuristic and less authoritative than vetted intelligence

### 19.3 Analysis Limitations

- No automatic visiting of suspicious URLs
- No HTML/JavaScript execution
- No screenshot capture from remote websites
- OCR accuracy depends on image quality and Tesseract capability
- QR decoding may fail on damaged or stylized codes
- Video analysis is sampled-frame analysis, not exhaustive frame analysis
- Logo/reference analysis is similarity-based unless a stronger verified method exists

### 19.4 Application Limitations

- Single-instance local deployment is acceptable for the mini-project
- SQLite is suitable for project scale but not large multi-user production use
- Password reset/email workflows may be deferred
- Browser extension, mobile app, SIEM integration, and enterprise SSO are out of scope
- Reports are point-in-time exports, not continuous monitoring

### 19.5 Honesty Requirements

The project must never claim:

- 100% phishing detection in real-world use
- That a Safe result proves a URL is safe
- That dashboard statistics are live network telemetry
- That unavailable modules performed analysis
- That external intelligence was checked when it was not

---

## 20. UNIVERSITY DEMONSTRATION GUIDE

### 20.1 Demonstration Flow

1. Show login page and authenticate as a regular user
2. Show dashboard and explain that all cards/charts come from database records
3. Scan a known-safe URL and explain Safe verdict, confidence, and limitations
4. Scan a suspicious/phishing test URL and explain indicators, risk score, confidence, verdict, and recommendations
5. Upload a QR image and explain extracted payload and URL analysis
6. Upload an image/screenshot and explain OCR/QR findings
7. Upload a short video if implemented and explain sampled-frame analysis
8. Open detailed result page and walk through explanation evidence
9. Download PDF and CSV reports
10. Show scan history and analytics
11. Log in as admin and show user/scan/provider-health/audit views
12. Discuss dataset limitations, model metrics, threat-intelligence fallback, and future work

### 20.2 Viva Explanation Points

- Why BERT alone is insufficient
- How URL features add interpretable evidence
- How threat intelligence differs from local heuristics
- How the unified score combines signals without overstating certainty
- Why confidence and risk are separate
- How missing/failed modules are handled
- Why the dashboard uses database records rather than fabricated metrics
- How authentication and authorization protect user data
- How uploads and URLs are validated safely
- What the current dataset limitations mean for real-world performance

### 20.3 Demo Data Rules

- Use real scans created during rehearsal where possible
- Clearly label any fixture/test records
- Do not show fabricated detections as real results
- Keep backup demo URLs/files ready in case network/provider access fails
- Demonstrate fallback behavior if external threat intelligence is unavailable

---

## 21. NEXT STEPS

### 21.1 Phase 4 Completion

Phase 4 was approved and completed after the v2.2 specification review. Completion evidence is recorded in `PHASE_4_COMPLETE.md` and `docs/SCORING.md`.

Completed deliverables:

- `app/engines/contracts.py`
- `app/engines/url_feature_extractor.py`
- `app/engines/threat_scorer.py`
- Phase 4 unit tests
- Scoring documentation

### 21.2 Next Implementation Tracks

The following tracks are now eligible to start:

1. **Phase 5 — Dataset Enhancement and Training Preparation**
   - Required; may run in parallel with implementation phases
   - Must not be skipped before final model/integration claims

2. **Phase 6 — Detection Pipeline Expansion**
   - OCR, QR, image/screenshot, video, and conditional logo/reference work
   - Can proceed using completed Phase 4 contracts; logo/reference feasibility depends on Phase 5

3. **Phase 7 — Backend, Authentication, Database, and Core APIs**
   - Can proceed against completed Phase 4 scoring contracts
   - Should use fixtures/mocks for not-yet-implemented media modules where needed

### 21.3 Planning Tasks

Preparation for the next tracks may include:

- Dataset source inventory
- Threat-intelligence provider evaluation
- UI wireframe review
- Database schema review
- Test fixture planning

These planning activities must not be represented as completed implementation.

### 21.4 Risks and Mitigations

| Risk | Mitigation |
|---|---|
| External threat-intelligence APIs require keys or quotas | Provider abstraction plus mandatory local fallback |
| Logo dataset remains unavailable | Conditional module; reference-image or dataset-enhancement path only |
| Tesseract OCR quality is limited | Document limitations; use preprocessing and confidence caveats |
| Video processing is slow | Frame/time limits, progress reporting, sampled-frame disclosure |
| Small dataset limits model credibility | Honest metrics, dataset enhancement phase, viva limitations section |
| Scope becomes too large | Phase gates, modular contracts, explicit deferrals |
| Dashboard appears fake | Database-only metrics and empty states |
| Scores appear misleading | Separate risk/confidence, evidence table, unknown/partial states |

---

## 22. APPENDIX

### 22.1 Glossary

- **BERT:** Bidirectional Encoder Representations from Transformers
- **OCR:** Optical Character Recognition
- **QR:** Quick Response code
- **SSRF:** Server-Side Request Forgery
- **CSRF:** Cross-Site Request Forgery
- **TLD:** Top-Level Domain
- **IOC:** Indicator of Compromise
- **Reputation:** External or local assessment of domain/URL trustworthiness
- **Risk score:** Normalized suspicious-evidence score
- **Confidence score:** Certainty of the analysis result given available evidence
- **Fallback:** Deterministic local analysis used when external providers fail

### 22.2 Planned File Structure Additions

```text
app/
├── engines/
│   ├── contracts.py
│   ├── bert_detector.py
│   ├── url_feature_extractor.py
│   ├── threat_scorer.py
│   ├── ocr_extractor.py
│   ├── qr_detector.py
│   ├── image_analyzer.py
│   ├── logo_analyzer.py       # conditional
│   └── video_analyzer.py
├── services/
│   ├── scan_service.py
│   ├── threat_intel/
│   ├── report_service.py
│   ├── analytics_service.py
│   └── audit_service.py
├── repositories/
│   ├── user_repository.py
│   ├── scan_repository.py
│   ├── result_repository.py
│   ├── report_repository.py
│   └── audit_repository.py
├── routes/
│   ├── auth.py
│   ├── dashboard.py
│   ├── scanners.py
│   ├── history.py
│   ├── analytics.py
│   ├── reports.py
│   └── admin.py
├── templates/
│   ├── base.html
│   ├── auth/
│   ├── dashboard/
│   ├── scanners/
│   ├── results/
│   ├── history/
│   ├── analytics/
│   ├── reports/
│   └── admin/
└── static/
    ├── css/
    ├── js/
    └── assets/
```

### 22.3 Existing Artifacts to Preserve

- `models/bert/`
- `data/datasets/urls/processed/`
- `training/train_bert.py`
- `training/evaluate_bert.py`
- `training/prepare_url_dataset.py`
- `training/validate_dataset.py`
- `PHASE_1_COMPLETE.md`
- `PHASE_2_COMPLETE.md`
- `PHASE_2_FINAL_REPORT.md`
- `PHASE_3_TRAINING_REPORT.md`
- `PHASE_4_COMPLETE.md`
- `docs/SCORING.md`
- `DATASET_DOWNLOAD_STATUS.md`
- `DATASET_VERIFICATION_REPORT.md`
- `AUTOMATED_DOWNLOAD_REPORT.md`
- `MANUAL_DOWNLOAD_GUIDE.md`

### 22.4 Version History

**v2.3 — December 12, 2026**

- Marked Phase 4 Feature Extraction and Threat Scoring as complete after approval
- Added Phase 4 engine contracts, extractor, scorer, tests, and documentation to project status
- Updated next-step guidance for Phase 5 dataset enhancement and Phase 6 detection pipeline work

**v2.2 — December 12, 2026**

- Added user authentication, authorization, and admin dashboard requirements
- Added database-backed professional dashboard and analytics requirements
- Added detailed scan-result and explainability requirements
- Added threat-intelligence provider integration with local fallback
- Added PDF/CSV report generation requirements
- Added modular AI pipeline requirements for URL, QR, image, screenshot, logo/reference, and video
- Added dataset enhancement and training preparation as a required phase
- Revised phase sequence and dependency map
- Added explicit approval gate before Phase 4 implementation
- Reinforced prohibition on fabricated metrics, detections, and provider results

**v2.1 — December 11, 2026**

- Expanded scope to include QR, OCR, video analysis
- Added professional dashboard specification
- Added database design
- Updated architecture diagrams
- Documented completed Phases 1–3
- Added security requirements
- Deferred CLIP logo analysis because dataset was unavailable

**v1.0 — December 10, 2026**

- Initial specification
- Basic BERT and CLIP approach
- Simple dashboard

### 22.5 Approval Statement

The v2.2 specification was reviewed and approved for Phase 4 implementation. Phase 4 has now been completed and documented in `PHASE_4_COMPLETE.md`.

**Next gate:** Phase 5 dataset enhancement/training preparation remains required and may run in parallel with Phase 6 detection-pipeline work.

**END OF SPECIFICATION v2.3**
