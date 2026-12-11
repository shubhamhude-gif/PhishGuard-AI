"""Authentication helpers and decorators."""

from __future__ import annotations

from functools import wraps
from typing import Optional

from flask import abort, g, redirect, request, session, url_for

from app.db import Database
from app.repositories import get_user_by_id


def current_user(app) -> Optional[dict]:
    user_id = session.get("user_id")
    if not user_id:
        return None
    db: Database = app.extensions["db"]
    user = get_user_by_id(db, int(user_id))
    return user


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = current_user(args[0] if args else None) if False else None
        # resolved below via flask current_app
        from flask import current_app

        user = current_user(current_app)
        if not user:
            if request.path.startswith("/api/"):
                abort(401, description="Authentication required.")
            return redirect(url_for("pages.login", next=request.path))
        g.user = user
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        from flask import current_app

        user = current_user(current_app)
        if not user:
            if request.path.startswith("/api/"):
                abort(401, description="Authentication required.")
            return redirect(url_for("pages.login", next=request.path))
        if user.get("role") != "admin":
            abort(403, description="Administrator access required.")
        g.user = user
        return fn(*args, **kwargs)
    return wrapper
