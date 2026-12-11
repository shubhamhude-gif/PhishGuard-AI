# PhishGuard AI - API Documentation

**Status:** To be completed in Phase 10 (Flask Backend API Development)

This document will contain:
- Complete REST API endpoint reference
- Request/response schemas
- Authentication details
- Error codes and handling
- Example API calls (curl, Python, JavaScript)
- Rate limiting information

---

**Planned Endpoints:**

- `POST /api/scan/url` - Scan a URL for phishing
- `POST /api/scan/image` - Analyze an image
- `POST /api/scan/qr` - Scan QR code image
- `POST /api/scan/video` - Analyze video
- `GET /api/history` - Get scan history
- `GET /api/reports/{id}` - Download scan report
- `GET /api/statistics` - Get system statistics

---

See [PROJECT_SPECIFICATION.md](../PROJECT_SPECIFICATION.md) Section 8 for detailed API design.
