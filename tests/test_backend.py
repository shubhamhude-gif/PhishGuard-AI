"""Backend integration tests for PhishGuard AI."""

from __future__ import annotations

import pytest

from app import create_app
from app.engines.contracts import ThreatAnalysisResult


class FakePipeline:
    config = {"security": {"allowed_image_extensions": [".png"], "allowed_video_extensions": [".mp4"], "max_image_size": 1024, "max_video_size": 1024}}

    def analyze_url(self, url):
        return {
            "scan_type": "url",
            "input": url,
            "result": ThreatAnalysisResult(
                scan_type="url",
                risk_score=12.0,
                confidence_score=80.0,
                threat_level="safe",
                status="completed",
                explanation="Stubbed safe result for tests.",
                recommendations=["No action needed."],
            ),
            "module_results": {},
            "extracted": {"url": url},
        }


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("PHISHGUARD_DATABASE", str(tmp_path / "test.db"))
    app = create_app(testing=True)
    app.extensions["scan_service"].pipeline = FakePipeline()
    return app.test_client(), app


def test_register_login_me_logout(client):
    c, _ = client
    r = c.post("/api/v1/auth/register", json={"username": "alice", "email": "alice@example.com", "password": "password123"})
    assert r.status_code == 201
    r = c.get("/api/v1/auth/me")
    assert r.status_code == 200
    assert r.get_json()["user"]["username"] == "alice"
    r = c.post("/api/v1/auth/logout")
    assert r.status_code == 200
    r = c.get("/api/v1/auth/me")
    assert r.status_code == 401


def test_login_with_bad_password(client):
    c, _ = client
    c.post("/api/v1/auth/register", json={"username": "bob", "email": "bob@example.com", "password": "password123"})
    r = c.post("/api/v1/auth/login", json={"username": "bob", "password": "wrong"})
    assert r.status_code == 401


def test_scan_url_success_and_history(client):
    c, _ = client
    c.post("/api/v1/auth/register", json={"username": "carol", "email": "carol@example.com", "password": "password123"})
    r = c.post("/api/v1/scan/url", json={"url": "https://example.com"})
    assert r.status_code == 200
    payload = r.get_json()
    assert payload["scan_id"] == 1
    assert payload["threat_level"] == "safe"
    r = c.get("/api/v1/scans")
    assert r.status_code == 200
    assert len(r.get_json()["scans"]) == 1
    r = c.get("/api/v1/scans/1")
    assert r.status_code == 200
    assert r.get_json()["scan_type"] == "url"


def test_scan_url_rejects_invalid(client):
    c, _ = client
    c.post("/api/v1/auth/register", json={"username": "dave", "email": "dave@example.com", "password": "password123"})
    for bad in [
        "",
        "ftp://example.com",
        "http://localhost",
        "https://user:pass@example.com",
        "http://2130706433/",
        "http://0x7f000001/",
        "http://0177.0.0.1/",
        "http://127.1/",
        "http://169.254.169.254/latest",
        "http://192.168.1.1/router",
        "http://exa mple.com",
        "javascript:alert(1)",
    ]:
        r = c.post("/api/v1/scan/url", json={"url": bad})
        assert r.status_code == 400, bad


def test_scan_requires_auth(client):
    c, _ = client
    r = c.post("/api/v1/scan/url", json={"url": "https://example.com"})
    assert r.status_code == 401


def test_pages_render(client):
    c, _ = client
    c.post("/api/v1/auth/register", json={"username": "erin", "email": "erin@example.com", "password": "password123"})
    for path in ["/", "/scan", "/history", "/analytics", "/reports"]:
        r = c.get(path)
        assert r.status_code == 200, path


def test_admin_forbidden_for_regular_user(client):
    c, _ = client
    c.post("/api/v1/auth/register", json={"username": "frank", "email": "frank@example.com", "password": "password123"})
    r = c.get("/api/v1/admin/users")
    assert r.status_code == 403


def test_qr_and_logo_uploads_accept_image_extensions(client):
    """Regression: qr/logo scan kinds must use image extension rules."""
    from app.security import allowed_extensions, validate_upload_filename

    c, app = client
    config = app.extensions["scan_service"].pipeline.config
    for kind in ("qr", "logo"):
        assert ".png" in allowed_extensions(config, kind)
        assert validate_upload_filename("code.png", kind, config) == "code.png"


def test_video_bytes_verification(tmp_path):
    """Regression: verify_video_bytes must validate real video content via temp file."""
    import cv2
    import numpy as np
    from app.security import verify_video_bytes

    path = tmp_path / "clip.mp4"
    vw = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 10, (160, 120))
    for _ in range(5):
        vw.write(np.zeros((120, 160, 3), dtype=np.uint8))
    vw.release()

    assert verify_video_bytes(path.read_bytes(), ".mp4") is True
    assert verify_video_bytes(b"not a video", ".mp4") is False
