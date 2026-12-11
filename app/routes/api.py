"""JSON API routes for PhishGuard AI."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional

from flask import Blueprint, current_app, jsonify, request, send_file, session

from app.auth import admin_required, current_user, login_required
from app.db import get_db
from app.repositories import (
    audit,
    classification_counts,
    count_scans,
    count_users,
    create_user,
    get_scan,
    get_user_by_email,
    get_user_by_username,
    indicators_for_scan,
    list_scans,
    list_users,
    scan_type_counts,
    touch_login,
)
from app.security import (
    RateLimiter,
    ValidationError,
    hash_password,
    normalize_scan_url,
    rate_limit,
    validate_email,
    validate_password,
    validate_username,
    verify_password,
)
from app.services.report_service import store_report

bp = Blueprint("api", __name__, url_prefix="/api/v1")


def _db():
    return get_db(current_app)


def _service():
    return current_app.extensions["scan_service"]


def _user_id() -> Optional[int]:
    user = current_user(current_app)
    return int(user["user_id"]) if user else None


def _scan_payload(scan: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "scan_id": scan.get("scan_id"),
        "scan_type": scan.get("scan_type"),
        "timestamp": scan.get("scan_timestamp"),
        "input": scan.get("input_data"),
        "filename": scan.get("filename"),
        "threat_level": scan.get("threat_level") or scan.get("threat_classification"),
        "threat_score": scan.get("threat_score"),
        "confidence_score": scan.get("confidence_score"),
        "status": scan.get("status"),
        "processing_time": scan.get("processing_time"),
        "result": scan.get("result"),
    }


@bp.post("/auth/register")
@rate_limit(limit=10, window=60)
def register():
    data = request.get_json(silent=True) or {}
    try:
        username = validate_username(data.get("username", ""))
        email = validate_email(data.get("email", ""))
        password = validate_password(data.get("password", ""))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    db = _db()
    if get_user_by_username(db, username) or get_user_by_email(db, email):
        return jsonify({"error": "Username or email already registered"}), 409
    user_id = create_user(db, username, email, hash_password(password), role="admin" if username.lower() in {"admin", "administrator"} else "user")
    session["user_id"] = user_id
    audit(db, user_id, "register", username)
    user = get_user_by_username(db, username)
    return jsonify({"user": {k: user.get(k) for k in ("user_id", "username", "email", "role", "created_at")}}), 201


@bp.post("/auth/login")
@rate_limit(limit=10, window=60)
def login():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or data.get("email") or "").strip()
    password = data.get("password", "")
    db = _db()
    user = get_user_by_username(db, username) or get_user_by_email(db, username)
    if not user or not verify_password(password, user.get("password_hash", "")):
        return jsonify({"error": "Invalid username/email or password"}), 401
    session["user_id"] = user["user_id"]
    touch_login(db, user["user_id"])
    audit(db, user["user_id"], "login", "")
    return jsonify({"user": {k: user.get(k) for k in ("user_id", "username", "email", "role", "created_at", "last_login")}})


@bp.post("/auth/logout")
def logout():
    session.pop("user_id", None)
    return jsonify({"ok": True})


@bp.get("/auth/me")
def me():
    user = current_user(current_app)
    if not user:
        return jsonify({"error": "Not authenticated"}), 401
    return jsonify({"user": {k: user.get(k) for k in ("user_id", "username", "email", "role", "created_at", "last_login")}})


@bp.post("/scan/url")
@login_required
@rate_limit(limit=20, window=60)
def scan_url():
    data = request.get_json(silent=True) or {}
    try:
        url = normalize_scan_url(data.get("url", ""))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    try:
        result = _service().scan_url(url, user_id=_user_id(), user_ip=request.remote_addr)
    except Exception as exc:
        current_app.logger.exception("URL scan failed")
        return jsonify({"error": f"Scan failed: {exc}"}), 500
    audit(_db(), _user_id(), "scan_url", url)
    return jsonify(result), 200


@bp.post("/scan/image")
@login_required
@rate_limit(limit=10, window=60)
def scan_image():
    file = request.files.get("file")
    if file is None:
        return jsonify({"error": "Image file is required"}), 400
    kind = request.form.get("kind", "image")
    if kind not in {"image", "qr", "logo"}:
        return jsonify({"error": "kind must be image, qr, or logo"}), 400
    reference = request.files.get("reference") if kind == "logo" else None
    try:
        result = _service().scan_image(file, kind=kind, user_id=_user_id(), user_ip=request.remote_addr, reference_storage=reference)
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        current_app.logger.exception("Image scan failed")
        return jsonify({"error": f"Scan failed: {exc}"}), 500
    audit(_db(), _user_id(), f"scan_{kind}", file.filename or "")
    return jsonify(result), 200


@bp.post("/scan/video")
@login_required
@rate_limit(limit=5, window=120)
def scan_video():
    file = request.files.get("file")
    if file is None:
        return jsonify({"error": "Video file is required"}), 400
    try:
        result = _service().scan_video(file, user_id=_user_id(), user_ip=request.remote_addr)
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        current_app.logger.exception("Video scan failed")
        return jsonify({"error": f"Scan failed: {exc}"}), 500
    audit(_db(), _user_id(), "scan_video", file.filename or "")
    return jsonify(result), 200


@bp.get("/scans")
@login_required
def scans():
    limit = min(int(request.args.get("limit", 50)), 100)
    offset = int(request.args.get("offset", 0))
    rows = list_scans(_db(), user_id=_user_id(), limit=limit, offset=offset)
    return jsonify({"scans": [_scan_payload(r) for r in rows], "count": len(rows)})


@bp.get("/scans/<int:scan_id>")
@login_required
def scan_detail(scan_id: int):
    scan = get_scan(_db(), scan_id)
    if not scan:
        return jsonify({"error": "Scan not found"}), 404
    user = current_user(current_app)
    if scan.get("user_id") != user.get("user_id") and user.get("role") != "admin":
        return jsonify({"error": "Forbidden"}), 403
    payload = _scan_payload(scan)
    payload["module_results"] = scan.get("module_results")
    payload["extracted"] = scan.get("extracted")
    payload["contributing_factors"] = (scan.get("result") or {}).get("contributing_factors", [])
    payload["indicators"] = indicators_for_scan(_db(), scan_id)
    return jsonify(payload)


@bp.get("/scans/<int:scan_id>/indicators")
@login_required
def scan_indicators(scan_id: int):
    scan = get_scan(_db(), scan_id)
    if not scan:
        return jsonify({"error": "Scan not found"}), 404
    user = current_user(current_app)
    if scan.get("user_id") != user.get("user_id") and user.get("role") != "admin":
        return jsonify({"error": "Forbidden"}), 403
    return jsonify({"indicators": indicators_for_scan(_db(), scan_id)})


@bp.post("/scans/<int:scan_id>/report")
@bp.get("/scans/<int:scan_id>/report")
@login_required
def scan_report(scan_id: int):
    scan = get_scan(_db(), scan_id)
    if not scan:
        return jsonify({"error": "Scan not found"}), 404
    user = current_user(current_app)
    if scan.get("user_id") != user.get("user_id") and user.get("role") != "admin":
        return jsonify({"error": "Forbidden"}), 403
    fmt = (request.args.get("format") or (request.get_json(silent=True) or {}).get("format") or "pdf").lower()
    if fmt not in {"pdf", "csv", "json"}:
        return jsonify({"error": "format must be pdf, csv, or json"}), 400
    config = current_app.config.get("PHISHGUARD_CONFIG", {})
    report_dir = Path(config.get("file_handling", {}).get("report_folder", "data/reports"))
    report_dir = Path(current_app.root_path).parent / report_dir
    try:
        _fmt, path = store_report(_db(), scan_id, _user_id(), fmt, report_dir)
    except Exception as exc:
        current_app.logger.exception("Report generation failed")
        return jsonify({"error": f"Report generation failed: {exc}"}), 500
    audit(_db(), _user_id(), "report", f"scan {scan_id} {fmt}")
    return send_file(path, as_attachment=True, download_name=Path(path).name)


@bp.get("/stats")
@login_required
def stats():
    db = _db()
    uid = _user_id()
    user = current_user(current_app)
    is_admin = user.get("role") == "admin"
    return jsonify(
        {
            "total_scans": count_scans(db, user_id=None if is_admin else uid),
            "user_scans": count_scans(db, user_id=uid),
            "classifications": classification_counts(db, user_id=None if is_admin else uid),
            "scan_types": scan_type_counts(db, user_id=None if is_admin else uid),
            "recent": [_scan_payload(r) for r in list_scans(db, user_id=None if is_admin else uid, limit=10)],
        }
    )


@bp.get("/admin/users")
@admin_required
def admin_users():
    limit = min(int(request.args.get("limit", 100)), 200)
    offset = int(request.args.get("offset", 0))
    users = list_users(_db(), limit=limit, offset=offset)
    return jsonify({"users": [{k: u.get(k) for k in ("user_id", "username", "email", "role", "created_at", "last_login")} for u in users], "count": len(users), "total": count_users(_db())})


@bp.get("/admin/stats")
@admin_required
def admin_stats():
    db = _db()
    return jsonify(
        {
            "users": count_users(db),
            "scans": count_scans(db),
            "classifications": classification_counts(db),
            "scan_types": scan_type_counts(db),
            "recent_scans": [_scan_payload(r) for r in list_scans(db, limit=20)],
        }
    )
