# PhishGuard AI — Project Documentation

## 1. Architecture

```
Browser (dark dashboard)
   │  HTML forms / fetch JSON
   ▼
Flask app factory (app/__init__.py)
   ├── pages blueprint   → templates (login/register/dashboard/scan/result/history/analytics/reports/admin)
   ├── api blueprint     → /api/v1 JSON endpoints
   ├── security.py       → validation, password hashing, login rate limit, security headers, SSRF rules
   ├── repositories      → SQLite data access
   └── services
         ├── scan_service   → upload validation, scan orchestration, persistence
         ├── threat_intel   → Google Safe Browsing / URLScan / PhishTank (optional) + local fallback
         └── report_service → PDF / CSV / JSON generation
   ▼
Detection pipeline (app/engines/pipeline.py)
   ├── URLFeatureExtractor  → 20+ deterministic lexical/structural features
   ├── BertDetector         → fine-tuned local BERT (models/bert)
   ├── BaselineDetector     → sklearn RandomForest (models/baseline)
   ├── MediaAnalyzer        → OCR (Tesseract), QR (pyzbar/cv2), logo similarity, video frames
   ├── ThreatScorer         → weighted, explainable verdict
   └── ScanResult contract  → standardized output for API/UI/reports
```

Every scan records: user, scan type, input, verdict, risk score, confidence, extracted indicators, module details, and provider metadata into SQLite (`phishguard.db`, gitignored).

## 2. Database schema (summary)

`app/db/schema.sql` defines: `users`, `scan_history`, `scan_results`, `scan_indicators`, `threat_intel_checks`, `reports`, `admin_audit_log`. Relationships are indexed on `user_id`, `created_at`, `verdict`.

## 3. AI models

| Model | Role | Status |
|---|---|---|
| Fine-tuned BERT (`models/bert`) | URL phishing classification | Retrained on enhanced 10,088-URL set; test acc 0.9050 / F1 0.9049 (n=1,495). Previous 580-URL checkpoint backed up at `models/bert_backup_580/` (local only) |
| Baseline RandomForest (`models/baseline`) | Comparison/ensemble signal | Trained on enhanced dataset; val acc 0.829, test F1 ≈0.795 |
| URL feature extractor | Explainable lexical features | Deterministic, no fabrication |
| OCR/QR/logo/video analyzers | Media signals | Functional; OCR needs Tesseract binary; CLIP optional |

Model metrics are only reported from real evaluation artifacts (`results/`, `models/baseline/baseline_metrics.json`, `training/reports`).

## 4. Dataset documentation

Enhanced URL dataset: `data/datasets/urls/processed_enhanced/`

- **10,088 unique URLs** — 4,850 phishing / 5,238 benign
- Domain-grouped splits (train 7,066 / val 1,527 / test 1,495) to prevent leakage
- Conflicting domains dropped; deduplication by normalized URL and registered domain
- Sources: Tranco top-sites (benign), OpenPhish feed + Phishing Army community blocklist + PhishTank-style sources (phishing), existing processed splits merged
- Builder script: `training/enhance_url_dataset.py` (reproducible)
- Original dataset notes remain in `data/datasets/DATASETS.md`

## 5. Testing

```bash
python -m pytest -q
```

Verified result: **31 passed, 4 skipped**. Coverage includes URL feature extraction, threat scoring, auth/validation, scan API (URL/image/report), admin stats, and pipeline orchestration.

## 6. How to run

```bash
pip install -r requirements.txt
python run.py
```

- App: http://127.0.0.1:5000
- Register → Dashboard → URL/Image/QR/Logo/Video scanners
- History, Analytics, Reports (PDF/CSV/JSON), Admin panel (admin role)

Optional: install Tesseract-OCR for OCR; set threat-intel API keys for live reputation checks (otherwise local fallback is used).

## 7. Demonstration script (viva)

1. Register a new account and log in.
2. Scan `https://www.google.com` → expect Safe verdict with explanation.
3. Scan a suspicious URL (e.g., `http://secure-login.verify-account.xyz/...`) → expect Suspicious/Malicious with indicators (hyphens, IP/keyword heuristics, BERT/baseline signals).
4. Upload a QR/image containing a URL → show extracted payload and combined verdict.
5. Open History → open a result → download PDF/CSV/JSON report.
6. Open Analytics → show real Safe/Suspicious/Malicious counts.
7. Log in as admin → show users/scans/audit stats.

## 8. Viva preparation notes

- Explain the layered design: deterministic features + BERT + baseline ML + media signals fused by a weighted scorer.
- Emphasize explainability: every verdict lists contributing indicators and module availability.
- Emphasize honesty: scores reflect only executed modules; unavailable engines reduce confidence rather than fabricate signals.
- Mention dataset leakage control (domain-grouped splits) and deduplication.
- Mention security controls: upload validation, no URL fetching, SSRF rules, rate limiting, password hashing.
- Known limitations: BERT trained on small original set (enhanced data available for retraining); OCR requires external Tesseract binary; CLIP logo analysis is optional; threat-intel providers need API keys for live lookups.

## 9. Files of record

- Spec: `PROJECT_SPECIFICATION_V2.md`
- Phase reports: `PHASE_*_COMPLETE.md`
- Scoring: `docs/SCORING.md`
- Phase 4 tests: `tests/test_url_feature_extractor.py`, `tests/test_threat_scorer.py`
- Backend tests: `tests/test_backend.py`
