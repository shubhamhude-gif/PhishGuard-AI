# PhishGuard AI 🛡️

**AI-Powered Phishing URL, Website, and Multimedia Threat Detection & Prevention System**

A university B.Tech mini-project that detects phishing across URLs, QR codes, images/screenshots, logos, and videos using a modular, explainable AI pipeline and a dark cybersecurity web dashboard.

---

## Features

- **URL scanning** — fine-tuned BERT classifier + deterministic lexical features + threat intelligence + local reputation
- **QR scanning** — decodes QR payloads and analyzes embedded URLs without opening them
- **Image / screenshot scanning** — OCR text/URL extraction (Tesseract), QR detection, keyword analysis
- **Logo similarity** — optional OpenAI CLIP prompt similarity, reference-image perceptual-hash fallback
- **Video scanning** — OpenCV frame sampling with OCR/QR/URL aggregation and highest-risk-frame reporting
- **Unified threat scoring** — weighted, explainable safe/suspicious/malicious verdicts with separate risk and confidence scores
- **Auth & history** — registration, login, per-user scan history
- **Admin dashboard** — users, scans, classification/type statistics
- **Analytics** — verdict and scan-type distributions from real DB records
- **Reports** — PDF, CSV, and JSON export per scan
- **Security** — upload validation, URL validation, SSRF hygiene, rate limiting, security headers, no remote fetching/execution of submissions

## Quick start

```bash
pip install -r requirements.txt
# Optional: install Tesseract-OCR for OCR features
python run.py
```

Open `http://127.0.0.1:5000`, register an account, and run scans from the dashboard.

Environment overrides (see `.env.example`): `PHISHGUARD_SECRET_KEY`, `PHISHGUARD_DATABASE`, `PHISHGUARD_PORT`, `PHISHGUARD_DEBUG`, and optional threat-intel keys.

## Project layout

```
app/
  engines/        contracts, BERT/baseline detectors, URL features, media (OCR/QR/logo/video), scorer, pipeline
  services/       scan orchestration, threat intelligence, PDF/CSV reports
  routes/         pages + JSON API blueprints
  templates/      dark responsive UI
  static/         CSS/JS
  db/             SQLite schema
  security.py     validation, hashing, rate limiting
  repositories/   data access
data/datasets/    URL datasets (raw + processed + enhanced)
training/         dataset enhancement, baseline training, BERT training scripts
models/           bert/ (fine-tuned), baseline/ (sklearn comparison)
tests/            unit + backend integration tests
docs/             scoring, documentation, phase reports
```

## Models & data (actual)

- **BERT**: local checkpoint in `models/bert` fine-tuned on the enhanced 10,088-URL set — test accuracy 0.9050 / F1 0.9049 (`results/bert_enhanced/`); previous checkpoint backed up locally
- **Baseline ML**: sklearn RandomForest trained on the same enhanced dataset (`models/baseline/baseline_metrics.json`; test accuracy ≈0.798, F1 ≈0.795)
- **Enhanced dataset**: `data/datasets/urls/processed_enhanced/` — 10,088 URLs (4,850 phishing / 5,238 benign), domain-grouped splits, sources include Tranco, PhishTank/OpenPhish feed, and the Phishing Army public blocklist.

## Documentation

- `docs/DEMO_GUIDE.md` — step-by-step evaluator demo flow
- `docs/VIVA_GUIDE.md` — viva preparation (architecture, models, dataset, evaluation, security, limitations)
- `docs/PROJECT_DOCUMENTATION.md` — architecture, schema, models, datasets, tests
- `docs/SCORING.md` — threat scoring methodology
- `PROJECT_SPECIFICATION_V2.md` — full specification
- `PHASE_*_COMPLETE.md` — phase reports
- `demo/` — safe sample URLs and media files for the demonstration

## Testing

```bash
python -m pytest -q
```

Latest verified run: **31 passed, 4 skipped** (skips are legacy placeholders superseded by real tests).

## Security notes

- Uploaded files are validated by extension, size, and content sniffing; they are never executed.
- URLs are validated (http/https only, no embedded credentials, no localhost/private IPs) and are **never fetched** by the app.
- External threat-intel APIs are optional; local reputation fallback is always used when keys are absent.
- OCR requires the Tesseract binary; without it the OCR signal is reported as unavailable rather than faked.

## License

MIT — see `LICENSE`.
