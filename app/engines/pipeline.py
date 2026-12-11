"""Unified detection pipeline orchestrating engines into scorer signals."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional

from app.engines.baseline_detector import BaselineDetector
from app.engines.bert_detector import BERTDetector
from app.engines.contracts import ModuleResult, ThreatAnalysisResult
from app.engines.media import LogoSimilarityAnalyzer, OCRAnalyzer, QRCodeAnalyzer, VideoAnalyzer
from app.engines.threat_scorer import ThreatScorer
from app.engines.url_feature_extractor import URLFeatureExtractor
from app.services.threat_intel import ThreatIntelligenceService


class ScanPipeline:
    """Run the modular AI pipeline for URL/image/QR/video/logo scans."""

    def __init__(self, config: Optional[Dict[str, Any]] = None, project_root: Optional[Path] = None) -> None:
        self.config = config or {}
        self.project_root = Path(project_root or Path.cwd())
        self.extractor = URLFeatureExtractor.from_config(self.config)
        self.scorer = ThreatScorer.from_config(self.config)
        self.bert = BERTDetector.from_config(self.config)
        self.baseline = BaselineDetector.from_config(self.config)
        self.intel = ThreatIntelligenceService(self.project_root)
        self.ocr = OCRAnalyzer(self.config)
        self.qr = QRCodeAnalyzer(self.config)
        self.logo = LogoSimilarityAnalyzer(self.config, str(self.project_root / "data" / "datasets" / "logos" / "raw"))
        self.video = VideoAnalyzer(self.config)

    def _url_signals(self, url: str) -> Dict[str, ModuleResult]:
        intel_result, local_result = self.intel.analyze_url(url)
        return {
            "bert_prediction": self.bert.analyze(url),
            "url_features": self.extractor.extract(url),
            "threat_intelligence": intel_result,
            "local_reputation": local_result,
        }

    def _score(self, scan_type: str, signals: Dict[str, ModuleResult], extra: Optional[Dict[str, ModuleResult]] = None) -> tuple[ThreatAnalysisResult, Dict[str, ModuleResult]]:
        module_results = dict(signals)
        if extra:
            module_results.update(extra)
        result = self.scorer.compute_score(signals, scan_type=scan_type)
        return result, module_results

    def analyze_url(self, url: str) -> Dict[str, Any]:
        signals = self._url_signals(url)
        result, module_results = self._score("url", signals, {"baseline_ml": self.baseline.analyze(url)})
        return {
            "scan_type": "url",
            "input": url,
            "result": result,
            "module_results": module_results,
            "extracted": {"url": url},
        }

    def analyze_qr_image(self, image_bytes: bytes, filename: str = "qr") -> Dict[str, Any]:
        qr_result = self.qr.analyze(image_bytes)
        urls = list((qr_result.evidence or {}).get("urls", []))
        primary_url = urls[0] if urls else ""
        signals: Dict[str, ModuleResult] = {"qr_embedded_url": qr_result}
        if primary_url:
            signals.update(self._url_signals(primary_url))
            signals["qr_embedded_url"] = qr_result
        else:
            signals.update({
                "bert_prediction": ModuleResult(module="bert_prediction", status="skipped", available=False, evidence={"reason": "QR payload is not a URL"}, explanation="BERT was skipped because the QR payload is not a URL."),
                "url_features": ModuleResult(module="url_feature_extractor", status="skipped", available=False, evidence={"reason": "QR payload is not a URL"}, explanation="URL features were skipped because the QR payload is not a URL."),
                "threat_intelligence": ModuleResult(module="threat_intelligence", status="skipped", available=False, evidence={"reason": "QR payload is not a URL"}, explanation="Threat intelligence was skipped because the QR payload is not a URL."),
                "local_reputation": ModuleResult(module="local_reputation", status="skipped", available=False, evidence={"reason": "QR payload is not a URL"}, explanation="Local reputation was skipped because the QR payload is not a URL."),
            })
        result, module_results = self._score("qr", signals)
        return {
            "scan_type": "qr",
            "input": filename,
            "result": result,
            "module_results": module_results,
            "extracted": {"qr_payload": (qr_result.evidence or {}).get("payload", ""), "urls": urls},
        }

    def analyze_image(self, image_bytes: bytes, filename: str = "image") -> Dict[str, Any]:
        ocr_result = self.ocr.analyze(image_bytes)
        qr_result = self.qr.analyze(image_bytes)
        logo_result = self.logo.analyze(image_bytes)
        urls = sorted(set((ocr_result.evidence or {}).get("urls", []) + (qr_result.evidence or {}).get("urls", [])))
        primary_url = ""
        if urls:
            scored = [(self.extractor.extract(u).risk_score or 0.0, u) for u in urls]
            primary_url = max(scored)[1]
        signals: Dict[str, ModuleResult] = {
            "ocr_keywords": ocr_result,
            "qr_embedded_url": qr_result,
        }
        if primary_url:
            url_signals = self._url_signals(primary_url)
            signals["url_features"] = url_signals["url_features"]
            signals["threat_intelligence"] = url_signals["threat_intelligence"]
            signals["local_reputation"] = url_signals["local_reputation"]
        else:
            reason = "No URL was extracted from the image"
            for name, module in {
                "url_features": "url_feature_extractor",
                "threat_intelligence": "threat_intelligence",
                "local_reputation": "local_reputation",
            }.items():
                signals[name] = ModuleResult(module=module, status="skipped", available=False, evidence={"reason": reason}, explanation=f"{module} was skipped: {reason}.")
        result, module_results = self._score("image", signals, {"logo_suspicion": logo_result, "baseline_ml": self.baseline.analyze(primary_url) if primary_url else logo_result})
        return {
            "scan_type": "image",
            "input": filename,
            "result": result,
            "module_results": module_results,
            "extracted": {"urls": urls, "primary_url": primary_url, "ocr_text": (ocr_result.evidence or {}).get("text", "")[:2000]},
        }

    def analyze_video(self, video_bytes: bytes, filename: str = "video") -> Dict[str, Any]:
        video_result = self.video.analyze(video_bytes, filename)
        urls = list((video_result.evidence or {}).get("extracted_urls", []))
        primary_url = ""
        if urls:
            scored = [(self.extractor.extract(u).risk_score or 0.0, u) for u in urls]
            primary_url = max(scored)[1]
        signals: Dict[str, ModuleResult] = {}
        if primary_url:
            url_signals = self._url_signals(primary_url)
            signals.update(url_signals)
        else:
            reason = "No URL was extracted from video frames"
            for name, module in {
                "bert_prediction": "bert_prediction",
                "url_features": "url_feature_extractor",
                "threat_intelligence": "threat_intelligence",
                "local_reputation": "local_reputation",
            }.items():
                signals[name] = ModuleResult(module=module, status="skipped", available=False, evidence={"reason": reason}, explanation=f"{module} was skipped: {reason}.")
        qr_payload = str((video_result.evidence or {}).get("highest_risk_qr_payload", ""))
        qr_found = bool(qr_payload)
        signals["ocr_keywords"] = ModuleResult(
            module="ocr_keywords",
            status="success",
            available=True,
            risk_score=min(85.0, (video_result.risk_score or 0.0) * 0.6),
            confidence=55.0,
            evidence={"aggregated_from": "video_frames", "video_risk": video_result.risk_score},
            explanation="OCR-related risk was aggregated from sampled video frames.",
            limitations=["Video OCR is sampled and may miss transient text."],
        )
        signals["qr_embedded_url"] = ModuleResult(
            module="qr_embedded_url",
            status="success" if qr_found else "success",
            available=True,
            risk_score=min(80.0, (video_result.risk_score or 0.0) * 0.4) if qr_found else 0.0,
            confidence=60.0 if qr_found else 50.0,
            evidence={"qr_found": qr_found, "payload": qr_payload[:1000]},
            explanation="QR evidence was aggregated from sampled video frames." if qr_found else "No QR payload was detected in sampled video frames.",
            limitations=["Video QR detection is sampled and may miss brief codes."],
        )
        result, module_results = self._score("video", signals, {"video_analysis": video_result})
        return {
            "scan_type": "video",
            "input": filename,
            "result": result,
            "module_results": module_results,
            "extracted": {"urls": urls, "primary_url": primary_url, "video": video_result.evidence},
        }

    def analyze_logo(self, image_bytes: bytes, filename: str = "logo", reference_bytes: Optional[bytes] = None) -> Dict[str, Any]:
        logo_result = self.logo.analyze(image_bytes, reference_bytes)
        ocr_result = self.ocr.analyze(image_bytes)
        urls = list((ocr_result.evidence or {}).get("urls", []))
        primary_url = ""
        if urls:
            scored = [(self.extractor.extract(u).risk_score or 0.0, u) for u in urls]
            primary_url = max(scored)[1]
        signals: Dict[str, ModuleResult] = {"logo_suspicion": logo_result}
        if primary_url:
            url_signals = self._url_signals(primary_url)
            signals["url_features"] = url_signals["url_features"]
            signals["threat_intelligence"] = url_signals["threat_intelligence"]
            signals["local_reputation"] = url_signals["local_reputation"]
        else:
            reason = "No URL was extracted from the logo image"
            for name, module in {
                "url_features": "url_feature_extractor",
                "threat_intelligence": "threat_intelligence",
                "local_reputation": "local_reputation",
            }.items():
                signals[name] = ModuleResult(module=module, status="skipped", available=False, evidence={"reason": reason}, explanation=f"{module} was skipped: {reason}.")
        result, module_results = self._score("logo", signals, {"ocr_keywords": ocr_result})
        return {
            "scan_type": "logo",
            "input": filename,
            "result": result,
            "module_results": module_results,
            "extracted": {"urls": urls, "primary_url": primary_url},
        }
