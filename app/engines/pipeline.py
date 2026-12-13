"""Unified URL detection pipeline orchestrating engines into scorer signals."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional

from app.engines.baseline_detector import BaselineDetector
from app.engines.bert_detector import BERTDetector
from app.engines.contracts import ModuleResult
from app.engines.threat_scorer import ThreatScorer
from app.engines.url_feature_extractor import URLFeatureExtractor
from app.services.threat_intel import ThreatIntelligenceService


class ScanPipeline:
    """Run the modular AI pipeline for URL phishing detection."""

    def __init__(self, config: Optional[Dict[str, Any]] = None, project_root: Optional[Path] = None) -> None:
        self.config = config or {}
        self.project_root = Path(project_root or Path.cwd())
        self.extractor = URLFeatureExtractor.from_config(self.config)
        self.scorer = ThreatScorer.from_config(self.config)
        self.bert = BERTDetector.from_config(self.config)
        self.baseline = BaselineDetector.from_config(self.config)
        self.intel = ThreatIntelligenceService(self.project_root)

    def analyze_url(self, url: str) -> Dict[str, Any]:
        intel_result, local_result = self.intel.analyze_url(url)
        signals = {
            "bert_prediction": self.bert.analyze(url),
            "url_features": self.extractor.extract(url),
            "threat_intelligence": intel_result,
            "local_reputation": local_result,
        }
        module_results = dict(signals)
        module_results["baseline_ml"] = self.baseline.analyze(url)
        result = self.scorer.compute_score(signals, scan_type="url")
        return {
            "scan_type": "url",
            "input": url,
            "result": result,
            "module_results": module_results,
            "extracted": {"url": url},
        }
