# PhishGuard AI — Demonstration Guide (University Evaluator)

## 0. Start the app (single command)

```bash
pip install -r requirements.txt   # first time only
python run.py
```

Open http://127.0.0.1:5000 — a registration page appears.

## 1. Authentication (2 min)

1. Register a new account (any username/password, min 8 chars).
2. Log in → you land on the **Security dashboard** with real counts from the database.
3. Show `/history` (empty or populated) and note scans are per-user.

## 2. URL scanning (3 min)

Use `demo/sample_urls.txt`:

| Input | Expected | What to point out |
|---|---|---|
| `https://www.google.com` | Safe, low risk | Explanation + contributing factors |
| `http://secure-login.verify-account.xyz/signin?user=admin` | Malicious/Suspicious | Indicators: keywords, hyphens, suspicious TLD, BERT + baseline signals |
| `http://localhost:5000/admin` | Rejected | SSRF protection — local addresses blocked |
| `ftp://example.com` | Rejected | Only http/https allowed |

On the result page show: verdict badge, risk score vs confidence score (explained as separate metrics), module breakdown (BERT, baseline ML, URL features, threat intel), and plain-language explanation/recommendations.

## 3. Multimedia scanning (4 min)

Files in `demo/`:

- **QR — phishing**: upload `demo/qr_phish.png` with kind=QR → embedded URL is extracted and analyzed (expect Malicious).
- **QR — safe**: `demo/qr_safe.png` → Safe.
- **Image/screenshot**: `demo/screenshot.png` → OCR/keyword analysis (note: OCR requires Tesseract installed; without it the module reports unavailable — confidence reflects only executed modules).
- **Logo similarity**: upload `demo/screenshot.png` as logo with `demo/qr_safe.png` as reference → similarity score shown.
- **Video**: `demo/sample.mp4` → frame sampling + aggregated verdict.

Security points to mention: uploads validated by extension + content sniffing, files never executed, URLs never fetched.

## 4. History, analytics, reports (2 min)

- `/history` — every scan persisted with verdict/score/timestamp.
- `/result/<id>` — detailed explanation page.
- `/analytics` — charts of Safe/Suspicious/Malicious from real DB records.
- Reports page or API `/api/v1/scans/<id>/report?format=pdf|csv|json` — downloadable report.

## 5. Admin panel (1 min)

Log in as `admin` (auto-admin username) → `/admin` shows users, scan counts, classification stats, audit log.

## Fallbacks

- No internet → threat-intel providers fall back to local reputation; scans still complete.
- No Tesseract → OCR module reports unavailable; other signals still work.
- CPU-only BERT inference is slow (~seconds per URL scan) — this is expected.
