# PhishGuard AI — API Reference

Base URL: `/api/v1` · Auth: session cookie (login via `/auth/login`) · All scan endpoints require authentication.

## Auth

| Method | Endpoint | Body | Notes |
|---|---|---|---|
| POST | `/auth/register` | `{username, email, password}` | Creates user, starts session. Username `admin`/`administrator` gets admin role |
| POST | `/auth/login` | `{username|email, password}` | Starts session |
| POST | `/auth/logout` | — | Ends session |
| GET | `/auth/me` | — | Current user or 401 |

Rate limit: 10 req/min per IP on register/login.

## Scanning

| Method | Endpoint | Input | Notes |
|---|---|---|---|
| POST | `/scan/url` | `{url}` | JSON; validates scheme/host, never fetches |
| POST | `/scan/image` | multipart `file` + `kind` (`image`/`qr`/`logo`) | `reference` file optional for `logo` |
| POST | `/scan/video` | multipart `file` | mp4/avi/mov/mkv |

Scan responses include `scan_id`, `threat_level` (safe/suspicious/malicious), `risk_score`, `confidence_score`, `status`, `module_results`, `extracted`, `explanation`, `recommendations`.

Rate limits: URL 20/min, image 10/min, video 5/2min.

## History & reports

| Method | Endpoint | Notes |
|---|---|---|
| GET | `/scans?limit=&offset=` | Own scans (admin sees all via admin endpoints) |
| GET | `/scans/<id>` | Scan detail; 403 for other users' scans |
| GET | `/scans/<id>/indicators` | Contributing factors |
| GET | `/scans/<id>/report?format=pdf|csv|json` | Downloadable report |

## Stats & admin

| Method | Endpoint | Notes |
|---|---|---|
| GET | `/stats` | Dashboard stats from real DB records |
| GET | `/admin/users?limit=` | Admin only |
| GET | `/admin/stats` | Admin only: users, scans, classifications, recent scans |

## Errors

JSON `{"error": "..."}` with 400 (validation), 401 (auth), 403 (forbidden), 404, 429 (rate limit), 500.

## Example

```bash
curl -c cookies.txt -X POST http://127.0.0.1:5000/api/v1/auth/login \
  -H "Content-Type: application/json" -d '{"username":"demo","password":"pass1234"}'
curl -b cookies.txt -X POST http://127.0.0.1:5000/api/v1/scan/url \
  -H "Content-Type: application/json" -d '{"url":"https://example.com"}'
```
