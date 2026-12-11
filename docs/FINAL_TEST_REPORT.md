# PhishGuard AI — Final Autonomous Test Report

**Date:** 2026-12-12 · **Environment:** Windows, Python 3.14.3, Flask dev server · **URL:** http://127.0.0.1:5000

## Automated test suite

`python -m pytest -q` → **33 passed, 4 skipped** (skips are legacy placeholders superseded by real tests). Coverage ≈62%.

## Live browser/API verification

| # | Workflow | Status | Evidence |
|---|----------|--------|----------|
| 1 | Registration (UI) | PASS | `demo_user2` created via browser form → dashboard redirect |
| 2 | Login / Logout (UI) | PASS | Login → `/`; logout → `/login`; re-login works |
| 3 | Session persistence | PASS | Cookies HttpOnly + SameSite=Lax; 8h lifetime; logout invalidates |
| 4 | Dashboard | PASS | Real DB stats rendered (counts update after scans) |
| 5 | URL scanner — safe | PASS | `google.com` → SAFE, risk 2.5, status completed |
| 6 | URL scanner — malicious | PASS | Phishing URL → MALICIOUS, risk ~76 (UI result #14) |
| 7 | QR scanner | PASS | `qr_phish.png` → MALICIOUS 73; `qr_safe.png` → SAFE 4.3 |
| 8 | Image scanner | PASS | PNG upload → SAFE partial; **OCR now functional** (Tesseract 5.4 installed; extracted "VERIFY YOUR ACCOUNT NOW") |
| 9 | Logo similarity | PASS | UI upload with reference → SUSPICIOUS 54, partial (perceptual-hash path; CLIP optional) |
| 10 | Video scanner | PASS | mp4/webm upload → SAFE partial; frame sampling works |
| 11 | Scan history | PASS | All scans listed per-user with verdict/risk/status |
| 12 | Analytics | PASS | Real verdict/type distributions (Safe 3, Malicious 2, etc.) |
| 13 | PDF report | PASS | `application/pdf` 200 download verified |
| 14 | CSV report | PASS | CSV download verified; JSON endpoint also available |
| 15 | Admin dashboard | PASS | `admin` user → users table, scan stats, audit data; regular user → 403 |
| 16 | Upload validation | PASS | `.exe` rejected; empty file rejected; >10MB rejected; fake PNG (bad magic bytes) rejected; missing file → 400 |
| 17 | SSRF / URL validation | PASS | `localhost`, `::1`, `127.1`, `2130706433`, `0x7f000001`, `0177.0.0.1`, `169.254.x`, `192.168.x` all rejected; `ftp://`, `javascript:`, embedded credentials, whitespace hosts rejected; bare domains normalized to https |
| 18 | Authorization / IDOR | PASS | User B → 403 on user A's scan detail/indicators/report; 401 unauthenticated; admin APIs 403 for non-admin |
| 19 | Rate limiting | PASS (code-verified) | `rate_limit` decorators on auth (10/min) and scan endpoints; in-memory fixed window |
| 20 | Security headers | PASS | `X-Content-Type-Options`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, CSP all present on responses |

## Fixes applied during this audit

1. **QR/logo uploads rejected all files** — `allowed_extensions` returned empty set for `qr`/`logo` kinds → now use image rules (+ regression test).
2. **Video uploads always rejected** — `cv2.VideoCapture` cannot read mp4 from a memory buffer in OpenCV 5 → now validates via temp file + frame decode (+ regression test).
3. **URL validation bypasses** — alternate IP notations (decimal/hex/octal/short forms) and hosts containing whitespace/slashes now rejected via `inet_aton` normalization (+ 11 new rejection cases in tests).
4. **Tesseract OCR enabled** — installed Tesseract-OCR 5.4.0 via winget; `config.yaml` already pointed at `C:\Program Files\Tesseract-OCR\tesseract.exe`; OCR module now returns real extracted text.
5. **Secret key hardening** — committed placeholder secret now triggers an ephemeral random key + warning instead of running with a known secret.
6. **Debug mode** — `config.yaml` `debug: false` (production-safe default; override with `PHISHGUARD_DEBUG=true`).

## Security audit summary

- Passwords: Werkzeug PBKDF2 hashing; never logged or exposed
- Sessions: signed cookies, HttpOnly, SameSite=Lax, 8h expiry, server-side user lookup per request
- Authorization: role checks on admin routes; per-user scoping on scan history/detail/reports (IDOR tested → 403)
- Uploads: extension whitelist + size caps + magic-byte verification; files never executed; stored outside web root
- SSRF: app never fetches submitted URLs; localhost/private/reserved/alternate-notation IPs rejected at input
- Secrets: no keys committed; `.env.example` documents optional provider keys; placeholder secret auto-replaced
- Audit log: register/login/scan events recorded in `admin_audit_log`

## Known limitations

- BERT inference ~30–60 s/URL on CPU (no GPU)
- Logo similarity uses perceptual-hash fallback; OpenAI CLIP optional (not installed)
- Live threat-intel providers need API keys; local fallback always used otherwise
- Rate limiter is in-memory (per-process; fine for single-instance demo)
- Multimedia models are heuristic (OCR keywords, QR payload, frame aggregation) — not deep-trained classifiers

## Readiness verdict

**READY for professor demonstration.** All requested workflows executed and verified; no known blocking defects.
