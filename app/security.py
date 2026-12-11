"""Security helpers: passwords, URL validation, upload validation, rate limiting."""

from __future__ import annotations

import ipaddress
import os
import re
import socket
import time
from collections import defaultdict, deque
from functools import wraps
from pathlib import Path
from typing import Any, Callable, Dict, Optional
from urllib.parse import urlparse

from flask import abort, request
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

PASSWORD_MIN_LENGTH = 8
USERNAME_RE = re.compile(r"^[A-Za-z0-9_.-]{3,50}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class ValidationError(ValueError):
    pass


def hash_password(password: str) -> str:
    return generate_password_hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return check_password_hash(password_hash, password)


def validate_username(username: str) -> str:
    username = (username or "").strip()
    if not USERNAME_RE.match(username):
        raise ValidationError("Username must be 3-50 characters and contain only letters, numbers, dot, underscore, or hyphen.")
    return username


def validate_email(email: str) -> str:
    email = (email or "").strip().lower()
    if not EMAIL_RE.match(email):
        raise ValidationError("A valid email address is required.")
    return email


def validate_password(password: str) -> str:
    password = password or ""
    if len(password) < PASSWORD_MIN_LENGTH:
        raise ValidationError(f"Password must be at least {PASSWORD_MIN_LENGTH} characters.")
    if len(password) > 128:
        raise ValidationError("Password must be 128 characters or fewer.")
    return password


def normalize_scan_url(url: str) -> str:
    """Validate and normalize a URL for scanning (no fetch is performed)."""
    url = (url or "").strip()
    if not url:
        raise ValidationError("URL is required.")
    if len(url) > 2048:
        raise ValidationError("URL is too long.")
    if not re.match(r"^https?://", url, re.IGNORECASE):
        # Allow bare domains by assuming https.
        if re.match(r"^[A-Za-z0-9.-]+\.[A-Za-z]{2,}(/.*)?$", url):
            url = "https://" + url
        else:
            raise ValidationError("URL must start with http:// or https://.")
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        raise ValidationError("Only http and https URLs are supported.")
    if not parsed.netloc:
        raise ValidationError("URL must include a host.")
    if parsed.username or parsed.password:
        raise ValidationError("URLs containing embedded credentials are not accepted.")
    host = parsed.hostname or ""
    if not host:
        raise ValidationError("URL host is invalid.")
    if any(ch.isspace() for ch in host) or "/" in host or "@" in host:
        raise ValidationError("URL host is invalid.")
    # Block obvious local targets for scan input hygiene (we never fetch, but keep policy).
    if host.lower() in {"localhost", "127.0.0.1", "::1"}:
        raise ValidationError("Localhost URLs are not accepted.")
    ip = None
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        # Catch alternate IP notations: decimal (2130706433), hex (0x7f000001),
        # octal/dotted-short forms (0177.0.0.1, 127.1) via inet_aton semantics.
        try:
            ip = ipaddress.ip_address(socket.inet_aton(host))
        except (OSError, ValueError):
            ip = None
    if ip is not None and (
        ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast or ip.is_unspecified
    ):
        raise ValidationError("Private or reserved IP addresses are not accepted.")
    return url


def allowed_extensions(config: Dict[str, Any], kind: str) -> set[str]:
    security = config.get("security", {})
    if kind in {"image", "qr", "logo"}:
        return {ext.lower() for ext in security.get("allowed_image_extensions", [])}
    if kind == "video":
        return {ext.lower() for ext in security.get("allowed_video_extensions", [])}
    return set()


def validate_upload_filename(filename: str, kind: str, config: Dict[str, Any]) -> str:
    filename = secure_filename(filename or "")
    if not filename:
        raise ValidationError("A valid filename is required.")
    ext = Path(filename).suffix.lower()
    allowed = allowed_extensions(config, kind)
    if ext not in allowed:
        raise ValidationError(f"File type '{ext or 'unknown'}' is not allowed for {kind} uploads.")
    return filename


def validate_upload_size(size: int, kind: str, config: Dict[str, Any]) -> None:
    security = config.get("security", {})
    limit = int(security.get("max_image_size" if kind in {"image", "qr", "logo"} else "max_video_size", 10_000_000))
    if size <= 0:
        raise ValidationError("Uploaded file is empty.")
    if size > limit:
        raise ValidationError(f"File exceeds the {limit // (1024 * 1024)} MB limit.")


def verify_image_bytes(data: bytes) -> bool:
    try:
        from PIL import Image

        with Image.open(__import__("io").BytesIO(data)) as img:
            img.verify()
        return True
    except Exception:
        return False


def verify_video_bytes(data: bytes, suffix: str) -> bool:
    try:
        import cv2
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=suffix or ".mp4", delete=False) as tmp:
            tmp.write(data)
            tmp_path = tmp.name
        try:
            cap = cv2.VideoCapture(tmp_path)
            opened = cap.isOpened()
            if opened:
                # Require at least one decodable frame, not just a valid header.
                ret, _ = cap.read()
                opened = bool(ret)
            cap.release()
            return opened
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
    except Exception:
        return False


class RateLimiter:
    """Simple in-memory fixed-window rate limiter."""

    def __init__(self) -> None:
        self._hits: Dict[str, deque] = defaultdict(deque)

    def check(self, key: str, limit: int, window_seconds: int) -> bool:
        now = time.time()
        q = self._hits[key]
        while q and now - q[0] > window_seconds:
            q.popleft()
        if len(q) >= limit:
            return False
        q.append(now)
        return True


_limiter = RateLimiter()


def rate_limit(limit: int = 30, window: int = 60):
    def decorator(fn: Callable):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            ip = request.headers.get("X-Forwarded-For", request.remote_addr or "unknown")
            key = f"{fn.__name__}:{ip}"
            if not _limiter.check(key, limit, window):
                abort(429, description="Rate limit exceeded. Please slow down.")
            return fn(*args, **kwargs)
        return wrapper
    return decorator
