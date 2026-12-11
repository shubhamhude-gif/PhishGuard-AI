"""HTML page routes for PhishGuard AI."""

from __future__ import annotations

from flask import Blueprint, current_app, render_template

from app.auth import admin_required, login_required

bp = Blueprint("pages", __name__)


@bp.get("/")
@login_required
def dashboard():
    return render_template("dashboard.html")


@bp.get("/login")
def login():
    return render_template("login.html")


@bp.get("/register")
def register():
    return render_template("register.html")


@bp.get("/scan")
@login_required
def scan():
    return render_template("scan.html")


@bp.get("/result/<int:scan_id>")
@login_required
def result(scan_id: int):
    return render_template("result.html", scan_id=scan_id)


@bp.get("/history")
@login_required
def history():
    return render_template("history.html")


@bp.get("/analytics")
@login_required
def analytics():
    return render_template("analytics.html")


@bp.get("/reports")
@login_required
def reports():
    return render_template("reports.html")


@bp.get("/admin")
@admin_required
def admin():
    return render_template("admin.html")
