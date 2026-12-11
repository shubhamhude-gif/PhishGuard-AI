# PhishGuard AI — Viva Preparation Guide

## 1. Project summary

PhishGuard AI is a multi-modal phishing detection and prevention web application. It analyzes URLs, QR codes, images/screenshots, logos, and videos using a modular AI pipeline, fuses signals into an explainable threat score, and presents results through a dark cybersecurity dashboard with auth, history, analytics, reports, and an admin panel.

## 2. Architecture

```
Browser ──► Flask (pages + /api/v1 JSON)
              ├── auth/security (password hashing, sessions, rate limit, headers)
              ├── ScanService (upload validation → pipeline → SQLite persistence)
              ├── ThreatIntel (optional external APIs + local fallback)
              └── ReportService (PDF/CSV/JSON)
                    │
                    ▼
            DetectionPipeline
              ├── URLFeatureExtractor  (20+ lexical/structural features)
              ├── BERTDetector         (fine-tuned bert-base-uncased)
              ├── BaselineDetector     (sklearn RandomForest)
              ├── MediaAnalyzer        (OCR/Tesseract, QR, logo similarity, video frames)
              └── ThreatScorer         (weighted fusion → safe/suspicious/malicious)
```

Key design choice: **modular engines behind a shared contract** (`ModuleResult`/`ThreatAnalysisResult`). Every scan records which modules ran; missing/unavailable modules reduce confidence instead of fabricating signals.

## 3. AI models

| Component | What it does | Training data |
|---|---|---|
| BERT URL classifier | Binary phishing/benign text classification of URLs | Fine-tuned `bert-base-uncased` on the enhanced 10,088-URL set (2 epochs, max_length 64) |
| Baseline RandomForest | Comparison/ensemble signal on 20 engineered URL features | Same enhanced dataset, domain-grouped splits |
| URL feature extractor | Deterministic indicators (length, entropy, IP host, keywords, brand impersonation, TLS, etc.) | Rule-based, no training |
| OCR (Tesseract) | Text/URL extraction from images | External binary, optional |
| QR decoder | Extracts embedded URLs from QR images | pyzbar/OpenCV |
| Logo similarity | Perceptual-hash/CLIP-style similarity vs reference | Optional CLIP |
| Video analyzer | OpenCV frame sampling → per-frame media analysis | Rule-based aggregation |

## 4. Dataset

- Enhanced set: **10,088 URLs** (4,850 phishing / 5,238 benign)
- Splits: train 7,066 / val 1,527 / test 1,495
- **Leakage control:** grouped by registered domain — no domain appears in more than one split; conflicting labels dropped
- Sources: Tranco top-sites (benign), OpenPhish feed, Phishing Army public blocklist, PhishTank-style sources, prior processed data
- Reproduce: `python training/enhance_url_dataset.py`

## 5. Methodology

1. Normalize, deduplicate, and label URLs; group by domain for splits.
2. Extract deterministic URL features (explainable indicators).
3. Fine-tune BERT and train a RandomForest baseline on identical splits.
4. At inference, each engine emits a `ModuleResult` (score + indicators + availability).
5. `ThreatScorer` applies per-scan-type weights, caps contributions, and produces:
   - **risk score** (0–100 weighted evidence)
   - **confidence score** (how much reliable evidence was available)
   - **verdict** safe / suspicious / malicious with plain-language explanation

## 6. Evaluation (actual measured values)

All numbers below are measured on the **same enhanced test split** (n = 1,495, domain-grouped, no leakage) unless noted.

| Model | Accuracy | Precision | Recall | F1 | Notes |
|---|---|---|---|---|---|
| BERT (bert-base-uncased, fine-tuned, 2 epochs, CPU) | 0.9050 | 0.9055 | 0.9050 | 0.9049 | Confusion matrix: TN 729, FP 56, FN 86, TP 624 |
| RandomForest baseline (20 URL features) | 0.7980 | 0.7663 | 0.8268 | 0.7954 | Selected over LogisticRegression (val F1 0.828 vs 0.811) |

- BERT validation F1: 0.9271; baseline validation F1: 0.8277
- Earlier BERT run (580 URLs, test n=87): accuracy 0.977 — small test set, superseded by the enhanced run above
- Artifacts: `results/bert_enhanced/test_results_*.json`, `models/baseline/baseline_metrics.json`

Takeaway for viva: BERT outperforms the feature baseline by ~11 F1 points on unseen domains, justifying the deep-model component while the baseline remains useful as a fast comparison/ensemble signal.

## 7. Security

- Passwords: Werkzeug hashing; sessions server-side signed cookies; login rate limiting
- Uploads: extension whitelist + size caps + magic-byte verification (Pillow/cv2); files stored temporarily, never executed
- URLs: scheme whitelist (http/https), no embedded credentials, localhost/private/link-local IPs rejected; **the app never fetches submitted URLs** (no SSRF surface)
- Threat intel: optional API keys via env; local fallback always available
- Headers: security headers applied; error messages sanitized; audit log for auth/scan events

## 8. Limitations (be honest in viva)

- BERT fine-tuning/inference on CPU is slow (~30–60 s per URL scan)
- OCR requires the external Tesseract binary (installed locally via winget; engine degrades gracefully if absent)
- CLIP logo analysis optional; perceptual-hash fallback used otherwise
- Threat-intel providers need API keys for live reputation; local heuristics used otherwise
- Enhanced dataset is URL-only; multimedia training data is limited
- Verdicts are decision support, not a replacement for enterprise secure web gateways

## 9. Likely viva questions

- **Why domain-grouped splits?** Prevents near-duplicate domains leaking across train/test → realistic generalization.
- **Risk vs confidence?** Risk = weighted malicious evidence; confidence = coverage/reliability of executed modules. A malicious verdict with low confidence means thin evidence.
- **What if BERT is unavailable?** Pipeline marks module unavailable; scorer relies on remaining signals and lowers confidence — no fabricated scores.
- **How are uploads safe?** Whitelist + sniffing + no execution + temp storage.
- **How is this "prevention"?** In-app blocking: confirmed malicious verdicts are flagged/warned and recorded; the app never opens or executes submitted content.
