"""Scan orchestration service: validate input, run pipeline, persist results."""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any, Dict, Optional

from app.db import Database
from app.engines.contracts import ModuleResult, ThreatAnalysisResult
from app.engines.pipeline import ScanPipeline
from app.repositories import add_indicators, create_scan
from app.security import (
    ValidationError,
    validate_upload_filename,
    validate_upload_size,
    verify_image_bytes,
    verify_video_bytes,
)


def _module_to_dict(result: ModuleResult) -> Dict[str, Any]:
    return result.to_dict()


def _threat_to_dict(result: ThreatAnalysisResult) -> Dict[str, Any]:
    return result.to_dict()


class ScanService:
    def __init__(self, db: Database, pipeline: Optional[ScanPipeline] = None, project_root: Optional[Path] = None) -> None:
        self.db = db
        self.project_root = Path(project_root or Path.cwd())
        self.pipeline = pipeline or ScanPipeline(project_root=self.project_root)
        self.upload_dir = self.project_root / "data" / "uploads"
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    def _persist(self, scan_type: str, input_data: str, filename: Optional[str], user_id: Optional[int], user_ip: Optional[str], output: Dict[str, Any]) -> Dict[str, Any]:
        result: ThreatAnalysisResult = output["result"]
        module_results: Dict[str, ModuleResult] = output["module_results"]
        extracted = output.get("extracted", {})
        start = time.time()
        scan_id = create_scan(
            self.db,
            {
                "user_id": user_id,
                "scan_type": scan_type,
                "input_data": input_data[:4000],
                "filename": filename,
                "threat_score": result.risk_score,
                "threat_classification": result.threat_level,
                "threat_level": result.threat_level,
                "confidence": (result.confidence_score or 0.0) / 100.0,
                "confidence_score": result.confidence_score,
                "status": result.status,
                "processing_time": None,
                "user_ip": user_ip,
                "result_json": _threat_to_dict(result),
                "module_results_json": {k: _module_to_dict(v) for k, v in module_results.items()},
                "extracted_json": extracted,
            },
        )
        # Flatten indicators for reporting/analytics.
        indicators = []
        for factor in result.contributing_factors:
            indicators.append(
                {
                    "name": factor.get("name", "indicator"),
                    "value": factor.get("value"),
                    "weight": factor.get("contribution"),
                    "source": factor.get("source", ""),
                    "explanation": factor.get("explanation", ""),
                    "severity": "high" if (factor.get("contribution") or 0) >= 40 else "medium" if (factor.get("contribution") or 0) >= 15 else "low",
                }
            )
        add_indicators(self.db, scan_id, indicators)
        processing_time = round(time.time() - start, 3)
        with self.db.connect() as conn:
            conn.execute("UPDATE scan_history SET processing_time = ? WHERE scan_id = ?", (processing_time, scan_id))
        payload = _threat_to_dict(result)
        payload.update(
            {
                "scan_id": scan_id,
                "scan_type": scan_type,
                "input": input_data,
                "filename": filename,
                "module_results": {k: _module_to_dict(v) for k, v in module_results.items()},
                "extracted": extracted,
                "processing_time": processing_time,
            }
        )
        return payload

    def scan_url(self, url: str, user_id: Optional[int] = None, user_ip: Optional[str] = None) -> Dict[str, Any]:
        output = self.pipeline.analyze_url(url)
        return self._persist("url", url, None, user_id, user_ip, output)

    def scan_image(self, file_storage, kind: str = "image", user_id: Optional[int] = None, user_ip: Optional[str] = None, reference_storage=None) -> Dict[str, Any]:
        filename = validate_upload_filename(file_storage.filename, kind, self.pipeline.config)
        data = file_storage.read()
        validate_upload_size(len(data), kind, self.pipeline.config)
        if kind in {"image", "qr", "logo"} and not verify_image_bytes(data):
            raise ValidationError("Uploaded file is not a valid image.")
        if kind == "image":
            output = self.pipeline.analyze_image(data, filename)
            scan_type = "image"
        elif kind == "qr":
            output = self.pipeline.analyze_qr_image(data, filename)
            scan_type = "qr"
        elif kind == "logo":
            ref_data = reference_storage.read() if reference_storage is not None else None
            output = self.pipeline.analyze_logo(data, filename, ref_data)
            scan_type = "logo"
        else:
            raise ValidationError("Unsupported image scan kind.")
        return self._persist(scan_type, filename, filename, user_id, user_ip, output)

    def scan_video(self, file_storage, user_id: Optional[int] = None, user_ip: Optional[str] = None) -> Dict[str, Any]:
        filename = validate_upload_filename(file_storage.filename, "video", self.pipeline.config)
        data = file_storage.read()
        validate_upload_size(len(data), "video", self.pipeline.config)
        if not verify_video_bytes(data, Path(filename).suffix.lower()):
            raise ValidationError("Uploaded file is not a valid video.")
        output = self.pipeline.analyze_video(data, filename)
        return self._persist("video", filename, filename, user_id, user_ip, output)
