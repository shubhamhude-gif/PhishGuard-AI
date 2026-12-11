"""PDF and CSV report generation for scan results."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path
from typing import Any, Dict, Optional

from app.db import Database
from app.repositories import create_report, get_scan


def _flatten_result(scan: Dict[str, Any]) -> Dict[str, Any]:
    result = scan.get("result") or {}
    module_results = scan.get("module_results") or {}
    extracted = scan.get("extracted") or {}
    return {
        "scan_id": scan.get("scan_id"),
        "scan_type": scan.get("scan_type"),
        "timestamp": scan.get("scan_timestamp"),
        "input": scan.get("input_data"),
        "filename": scan.get("filename"),
        "threat_level": result.get("threat_level") or scan.get("threat_level"),
        "risk_score": result.get("risk_score", scan.get("threat_score")),
        "confidence_score": result.get("confidence_score", scan.get("confidence_score")),
        "status": result.get("status", scan.get("status")),
        "explanation": result.get("explanation", ""),
        "recommendations": result.get("recommendations", []),
        "limitations": result.get("limitations", []),
        "contributing_factors": result.get("contributing_factors", []),
        "module_breakdown": result.get("module_breakdown", {}),
        "module_results": module_results,
        "extracted": extracted,
    }


def generate_csv(scan: Dict[str, Any]) -> str:
    data = _flatten_result(scan)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["field", "value"])
    for key in ("scan_id", "scan_type", "timestamp", "input", "filename", "threat_level", "risk_score", "confidence_score", "status", "explanation"):
        writer.writerow([key, data.get(key)])
    writer.writerow([])
    writer.writerow(["recommendation", ""])
    for rec in data.get("recommendations", []):
        writer.writerow(["", rec])
    writer.writerow([])
    writer.writerow(["contributing_factor", "source", "value", "contribution", "explanation"])
    for factor in data.get("contributing_factors", []):
        writer.writerow([
            factor.get("name"),
            factor.get("source"),
            factor.get("value"),
            factor.get("contribution"),
            factor.get("explanation"),
        ])
    return output.getvalue()


def generate_pdf(scan: Dict[str, Any]) -> bytes:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    data = _flatten_result(scan)
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, title=f"PhishGuard Report - Scan {data.get('scan_id')}")
    styles = getSampleStyleSheet()
    story = [
        Paragraph("PhishGuard AI Threat Report", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"Scan ID: {data.get('scan_id')}", styles["Heading2"]),
        Paragraph(f"Type: {data.get('scan_type')} | Timestamp: {data.get('timestamp')}", styles["Normal"]),
        Spacer(1, 8),
    ]
    rows = [
        ["Threat level", str(data.get("threat_level"))],
        ["Risk score", str(data.get("risk_score"))],
        ["Confidence", str(data.get("confidence_score"))],
        ["Status", str(data.get("status"))],
        ["Input", str(data.get("input"))[:120]],
    ]
    table = Table(rows, colWidths=[140, 340])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, (0.2, 0.2, 0.2)),
        ("BACKGROUND", (0, 0), (0, -1), (0.9, 0.9, 0.9)),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
    ]))
    story.append(table)
    story.append(Spacer(1, 12))
    story.append(Paragraph("Explanation", styles["Heading3"]))
    story.append(Paragraph(str(data.get("explanation") or "No explanation available."), styles["BodyText"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph("Recommendations", styles["Heading3"]))
    for rec in data.get("recommendations", []) or ["No recommendations available."]:
        story.append(Paragraph(f"• {rec}", styles["BodyText"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph("Contributing factors", styles["Heading3"]))
    factors = data.get("contributing_factors", [])[:20]
    if factors:
        factor_rows = [["Factor", "Source", "Value", "Contribution"]]
        for f in factors:
            factor_rows.append([str(f.get("name")), str(f.get("source")), str(f.get("value"))[:60], str(f.get("contribution"))])
        ft = Table(factor_rows, colWidths=[140, 120, 140, 80])
        ft.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, (0.2, 0.2, 0.2)), ("FONTSIZE", (0, 0), (-1, -1), 8)]))
        story.append(ft)
    else:
        story.append(Paragraph("No contributing factors recorded.", styles["BodyText"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph("Limitations", styles["Heading3"]))
    for lim in data.get("limitations", []) or ["None reported."]:
        story.append(Paragraph(f"• {lim}", styles["BodyText"]))
    doc.build(story)
    return buffer.getvalue()


def store_report(db: Database, scan_id: int, user_id: Optional[int], fmt: str, report_dir: Path) -> tuple[str, str]:
    scan = get_scan(db, scan_id)
    if not scan:
        raise FileNotFoundError("Scan not found")
    scan = {**scan}
    # Attach module results for richer reports.
    if scan.get("module_results_json") and "module_results" not in scan:
        try:
            scan["module_results"] = json.loads(scan["module_results_json"])
        except Exception:
            scan["module_results"] = {}
    report_dir.mkdir(parents=True, exist_ok=True)
    if fmt == "pdf":
        content = generate_pdf(scan)
        ext = "pdf"
    elif fmt == "csv":
        content = generate_csv(scan).encode("utf-8")
        ext = "csv"
    else:
        content = json.dumps(_flatten_result(scan), indent=2).encode("utf-8")
        ext = "json"
    path = report_dir / f"scan_{scan_id}_{fmt}.{ext}"
    path.write_bytes(content)
    create_report(db, scan_id, user_id, fmt, str(path))
    return fmt, str(path)
