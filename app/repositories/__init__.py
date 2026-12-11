"""Repository helpers for users, scans, reports, and audit logs."""

from __future__ import annotations

import json
import sqlite3
from typing import Any, Dict, List, Optional

from app.db import Database


def _row_to_dict(row: Optional[sqlite3.Row]) -> Optional[Dict[str, Any]]:
    if row is None:
        return None
    data = dict(row)
    for key in ("result_json", "module_results_json", "extracted_json"):
        if key in data and data[key]:
            try:
                data[key.replace("_json", "")] = json.loads(data[key])
            except Exception:
                data[key.replace("_json", "")] = None
    return data


def create_user(db: Database, username: str, email: str, password_hash: str, role: str = "user") -> int:
    with db.connect() as conn:
        cur = conn.execute(
            "INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, ?)",
            (username, email, password_hash, role),
        )
        return int(cur.lastrowid)


def get_user_by_username(db: Database, username: str) -> Optional[Dict[str, Any]]:
    with db.connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        return _row_to_dict(row)


def get_user_by_email(db: Database, email: str) -> Optional[Dict[str, Any]]:
    with db.connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        return _row_to_dict(row)


def get_user_by_id(db: Database, user_id: int) -> Optional[Dict[str, Any]]:
    with db.connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)).fetchone()
        return _row_to_dict(row)


def touch_login(db: Database, user_id: int) -> None:
    with db.connect() as conn:
        conn.execute("UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE user_id = ?", (user_id,))


def list_users(db: Database, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
    with db.connect() as conn:
        rows = conn.execute(
            "SELECT user_id, username, email, role, created_at, last_login FROM users ORDER BY created_at DESC LIMIT ? OFFSET ?",
            (limit, offset),
        ).fetchall()
        return [_row_to_dict(r) for r in rows]


def count_users(db: Database) -> int:
    with db.connect() as conn:
        return int(conn.execute("SELECT COUNT(*) FROM users").fetchone()[0])


def create_scan(db: Database, scan: Dict[str, Any]) -> int:
    columns = [
        "user_id", "scan_type", "input_data", "filename", "threat_score", "threat_classification",
        "threat_level", "confidence", "confidence_score", "status", "processing_time", "user_ip",
        "result_json", "module_results_json", "extracted_json",
    ]
    values = []
    for key in columns:
        value = scan.get(key)
        if key.endswith("_json") and value is not None:
            value = json.dumps(value)
        values.append(value)
    placeholders = ", ".join("?" for _ in columns)
    with db.connect() as conn:
        cur = conn.execute(
            f"INSERT INTO scan_history ({', '.join(columns)}) VALUES ({placeholders})",
            values,
        )
        return int(cur.lastrowid)


def get_scan(db: Database, scan_id: int) -> Optional[Dict[str, Any]]:
    with db.connect() as conn:
        row = conn.execute("SELECT * FROM scan_history WHERE scan_id = ?", (scan_id,)).fetchone()
        return _row_to_dict(row)


def list_scans(db: Database, user_id: Optional[int] = None, limit: int = 50, offset: int = 0) -> List[Dict[str, Any]]:
    with db.connect() as conn:
        if user_id is None:
            rows = conn.execute(
                "SELECT scan_id, user_id, scan_type, scan_timestamp, input_data, filename, threat_score, threat_classification, threat_level, confidence_score, status, processing_time FROM scan_history ORDER BY scan_timestamp DESC LIMIT ? OFFSET ?",
                (limit, offset),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT scan_id, user_id, scan_type, scan_timestamp, input_data, filename, threat_score, threat_classification, threat_level, confidence_score, status, processing_time FROM scan_history WHERE user_id = ? ORDER BY scan_timestamp DESC LIMIT ? OFFSET ?",
                (user_id, limit, offset),
            ).fetchall()
        return [_row_to_dict(r) for r in rows]


def count_scans(db: Database, user_id: Optional[int] = None) -> int:
    with db.connect() as conn:
        if user_id is None:
            return int(conn.execute("SELECT COUNT(*) FROM scan_history").fetchone()[0])
        return int(conn.execute("SELECT COUNT(*) FROM scan_history WHERE user_id = ?", (user_id,)).fetchone()[0])


def classification_counts(db: Database, user_id: Optional[int] = None) -> Dict[str, int]:
    with db.connect() as conn:
        if user_id is None:
            rows = conn.execute(
                "SELECT threat_classification, COUNT(*) AS c FROM scan_history GROUP BY threat_classification"
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT threat_classification, COUNT(*) AS c FROM scan_history WHERE user_id = ? GROUP BY threat_classification",
                (user_id,),
            ).fetchall()
        return {str(r["threat_classification"] or "unknown"): int(r["c"]) for r in rows}


def scan_type_counts(db: Database, user_id: Optional[int] = None) -> Dict[str, int]:
    with db.connect() as conn:
        if user_id is None:
            rows = conn.execute("SELECT scan_type, COUNT(*) AS c FROM scan_history GROUP BY scan_type").fetchall()
        else:
            rows = conn.execute(
                "SELECT scan_type, COUNT(*) AS c FROM scan_history WHERE user_id = ? GROUP BY scan_type",
                (user_id,),
            ).fetchall()
        return {str(r["scan_type"]): int(r["c"]) for r in rows}


def recent_scans(db: Database, limit: int = 10, user_id: Optional[int] = None) -> List[Dict[str, Any]]:
    return list_scans(db, user_id=user_id, limit=limit)


def add_indicators(db: Database, scan_id: int, indicators: List[Dict[str, Any]]) -> None:
    if not indicators:
        return
    with db.connect() as conn:
        conn.executemany(
            "INSERT INTO detection_indicators (scan_id, indicator_type, indicator_value, severity, weight, source, explanation) VALUES (?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    scan_id,
                    str(i.get("name", "indicator"))[:80],
                    str(i.get("value", ""))[:1000],
                    i.get("severity", "info"),
                    i.get("weight"),
                    i.get("source", "")[:80],
                    i.get("explanation", "")[:2000],
                )
                for i in indicators
            ],
        )


def indicators_for_scan(db: Database, scan_id: int) -> List[Dict[str, Any]]:
    with db.connect() as conn:
        rows = conn.execute(
            "SELECT * FROM detection_indicators WHERE scan_id = ? ORDER BY weight DESC",
            (scan_id,),
        ).fetchall()
        return [_row_to_dict(r) for r in rows]


def create_report(db: Database, scan_id: int, user_id: Optional[int], fmt: str, file_path: str) -> int:
    with db.connect() as conn:
        cur = conn.execute(
            "INSERT INTO threat_reports (scan_id, user_id, report_format, file_path) VALUES (?, ?, ?, ?)",
            (scan_id, user_id, fmt, file_path),
        )
        return int(cur.lastrowid)


def audit(db: Database, user_id: Optional[int], action: str, details: str = "") -> None:
    with db.connect() as conn:
        conn.execute(
            "INSERT INTO audit_log (user_id, action, details) VALUES (?, ?, ?)",
            (user_id, action, details[:2000]),
        )
