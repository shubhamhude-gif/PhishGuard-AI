"""PhishGuard AI Flask application factory."""

from __future__ import annotations

import os
import secrets
from pathlib import Path

import yaml
from flask import Flask, g, jsonify, redirect, render_template, request, session, url_for

from app.db import Database, get_db
from app.engines.pipeline import ScanPipeline
from app.services.scan_service import ScanService
from app.utils.logging_config import configure_logging

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load_config(path: Path = PROJECT_ROOT / "config.yaml") -> dict:
    with path.open("r", encoding="utf-8") as f:
        config = yaml.safe_load(f) or {}
    # Environment overrides for deployment flexibility.
    config.setdefault("app", {})
    config["app"]["secret_key"] = os.getenv("PHISHGUARD_SECRET_KEY", config["app"].get("secret_key"))
    config["app"]["debug"] = os.getenv("PHISHGUARD_DEBUG", str(config["app"].get("debug", False))).lower() in {"1", "true", "yes"}
    config.setdefault("database", {})["path"] = os.getenv("PHISHGUARD_DATABASE", config["database"].get("path", "phishguard.db"))
    config["app"]["host"] = os.getenv("PHISHGUARD_HOST", config["app"].get("host", "127.0.0.1"))
    config["app"]["port"] = int(os.getenv("PHISHGUARD_PORT", config["app"].get("port", 5000)))
    # Never run with the committed placeholder secret: fall back to an ephemeral key.
    if not config["app"].get("secret_key") or "change-in-production" in str(config["app"]["secret_key"]):
        config["app"]["secret_key"] = secrets.token_hex(32)
        config["app"]["ephemeral_secret"] = True
    return config


def create_app(config: dict | None = None, testing: bool = False) -> Flask:
    config = config or load_config()
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.update(
        SECRET_KEY=config["app"].get("secret_key"),
        DEBUG=config["app"].get("debug", False) and not testing,
        HOST=config["app"].get("host", "127.0.0.1"),
        PORT=config["app"].get("port", 5000),
        APP_NAME=config["app"].get("name", "PhishGuard AI"),
        VERSION=config["app"].get("version", "1.0.0"),
        DATABASE_PATH=str(PROJECT_ROOT / config.get("database", {}).get("path", "phishguard.db")),
        MAX_CONTENT_LENGTH=int(config.get("security", {}).get("max_video_size", 104857600)),
        PERMANENT_SESSION_LIFETIME=60 * 60 * 8,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    app.config["PHISHGUARD_CONFIG"] = config

    configure_logging(config)
    if config["app"].get("ephemeral_secret"):
        app.logger.warning("PHISHGUARD_SECRET_KEY not set; using an ephemeral session secret (sessions reset on restart).")
    db = Database(app.config["DATABASE_PATH"])
    db.init()
    app.extensions["db"] = db
    app.extensions["scan_service"] = ScanService(db, pipeline=ScanPipeline(config, project_root=PROJECT_ROOT), project_root=PROJECT_ROOT)

    # Ensure runtime directories exist.
    for rel in ("data/uploads", "data/reports", "logs"):
        (PROJECT_ROOT / rel).mkdir(parents=True, exist_ok=True)

    from app.routes import api as api_bp
    from app.routes import pages as pages_bp

    app.register_blueprint(pages_bp.bp)
    app.register_blueprint(api_bp.bp)

    @app.context_processor
    def inject_globals():
        return {
            "app_name": app.config["APP_NAME"],
            "version": app.config["VERSION"],
            "user": getattr(g, "user", None),
        }

    @app.errorhandler(400)
    def bad_request(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": str(e.description or "Bad request")}), 400
        return render_template("error.html", code=400, message="Bad request"), 400

    @app.errorhandler(401)
    def unauthorized(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Authentication required"}), 401
        return redirect(url_for("pages.login", next=request.path))

    @app.errorhandler(403)
    def forbidden(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Forbidden"}), 403
        return render_template("error.html", code=403, message="Forbidden"), 403

    @app.errorhandler(404)
    def not_found(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Not found"}), 404
        return render_template("error.html", code=404, message="Page not found"), 404

    @app.errorhandler(429)
    def rate_limited(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Rate limit exceeded"}), 429
        return render_template("error.html", code=429, message="Too many requests"), 429

    @app.errorhandler(500)
    def server_error(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Internal server error"}), 500
        return render_template("error.html", code=500, message="Internal server error"), 500

    @app.after_request
    def security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        if app.config.get("PHISHGUARD_CONFIG", {}).get("security", {}).get("enable_csp"):
            response.headers.setdefault(
                "Content-Security-Policy",
                "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; connect-src 'self';",
            )
        return response

    return app
