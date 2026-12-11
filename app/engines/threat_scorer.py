"""Unified explainable threat scoring for PhishGuard AI.

The scorer combines normalized evidence from multiple detection modules. It is
deliberately conservative: missing or unavailable signals reduce confidence
instead of being treated as clean results.
"""

from typing import Any, Dict, List, Mapping, Optional

from app.engines.contracts import Indicator, ModuleResult, ThreatAnalysisResult


DEFAULT_WEIGHTS: Dict[str, float] = {
    "bert_prediction": 0.30,
    "url_features": 0.20,
    "threat_intelligence": 0.20,
    "local_reputation": 0.15,
    "ocr_keywords": 0.05,
    "qr_embedded_url": 0.05,
    "logo_suspicion": 0.05,
}

DEFAULT_THRESHOLDS: Dict[str, float] = {
    "safe_max": 30.0,
    "suspicious_max": 70.0,
}

DEFAULT_EXPECTED_SIGNALS: Dict[str, List[str]] = {
    "url": [
        "bert_prediction",
        "url_features",
        "threat_intelligence",
        "local_reputation",
    ],
    "image": [
        "url_features",
        "ocr_keywords",
        "qr_embedded_url",
        "threat_intelligence",
        "local_reputation",
    ],
    "qr": [
        "bert_prediction",
        "url_features",
        "threat_intelligence",
        "local_reputation",
        "qr_embedded_url",
    ],
    "video": [
        "bert_prediction",
        "url_features",
        "ocr_keywords",
        "qr_embedded_url",
        "threat_intelligence",
        "local_reputation",
    ],
    "logo": [
        "logo_suspicion",
        "url_features",
        "threat_intelligence",
        "local_reputation",
    ],
}

SIGNAL_ALIASES: Dict[str, str] = {
    "bert": "bert_prediction",
    "bert_url": "bert_prediction",
    "model": "bert_prediction",
    "features": "url_features",
    "url_feature_extractor": "url_features",
    "url_feature": "url_features",
    "intel": "threat_intelligence",
    "threat_intel": "threat_intelligence",
    "reputation": "threat_intelligence",
    "local": "local_reputation",
    "local_features": "local_reputation",
    "heuristics": "local_reputation",
    "ocr": "ocr_keywords",
    "qr": "qr_embedded_url",
    "logo": "logo_suspicion",
    "video": "video_analysis",
}

UNAVAILABLE_STATUSES = {"failed", "unavailable", "error", "skipped", "timeout"}


class ThreatScorer:
    """Compute an explainable unified threat assessment.

    Args:
        weights: Canonical signal weights. Weights are renormalized over the
            signals that are actually available for a scan.
        thresholds: ``safe_max`` and ``suspicious_max`` risk boundaries.
        expected_signals: Expected canonical signals by scan type.
        min_confidence: Minimum confidence fraction required before a
            malicious classification is allowed to stand.
    """

    def __init__(
        self,
        weights: Optional[Mapping[str, float]] = None,
        thresholds: Optional[Mapping[str, float]] = None,
        expected_signals: Optional[Mapping[str, List[str]]] = None,
        min_confidence: float = 0.60,
    ) -> None:
        self.weights = {str(key): float(value) for key, value in (weights or DEFAULT_WEIGHTS).items()}
        self.thresholds = {str(key): float(value) for key, value in (thresholds or DEFAULT_THRESHOLDS).items()}
        self.expected_signals = {
            str(key): list(value) for key, value in (expected_signals or DEFAULT_EXPECTED_SIGNALS).items()
        }
        self.min_confidence = float(min_confidence)

        if self.thresholds.get("safe_max", 0) >= self.thresholds.get("suspicious_max", 0):
            raise ValueError("safe_max threshold must be lower than suspicious_max threshold")
        if any(value < 0 for value in self.weights.values()):
            raise ValueError("signal weights must be non-negative")
        if not 0 <= self.min_confidence <= 1:
            raise ValueError("min_confidence must be between 0 and 1")

    @classmethod
    def from_config(cls, config: Optional[Dict[str, Any]] = None) -> "ThreatScorer":
        """Build a scorer from the ``threat_scoring`` configuration section."""
        config = config or {}
        section = config.get("threat_scoring", config) if isinstance(config, dict) else {}

        thresholds = dict(section.get("thresholds") or {})
        if "safe_max" not in thresholds and "safe" in thresholds:
            thresholds["safe_max"] = thresholds["safe"]
        if "suspicious_max" not in thresholds and "suspicious" in thresholds:
            thresholds["suspicious_max"] = thresholds["suspicious"]

        return cls(
            weights=section.get("weights") or DEFAULT_WEIGHTS,
            thresholds=thresholds or DEFAULT_THRESHOLDS,
            expected_signals=section.get("expected_signals") or DEFAULT_EXPECTED_SIGNALS,
            min_confidence=float(section.get("min_confidence", 0.60)),
        )

    def compute_score(
        self,
        signals: Optional[Mapping[str, Any]],
        scan_type: str = "url",
    ) -> ThreatAnalysisResult:
        """Compute a unified threat assessment from module signals.

        Args:
            signals: Mapping of module/signal names to ``ModuleResult`` objects,
                dictionaries, or scalar scores.
            scan_type: Scan type used to select expected signals.

        Returns:
            ThreatAnalysisResult containing risk, confidence, verdict,
            contributing factors, missing signals, explanation, and limitations.
        """
        provided = self._canonicalize_signals(signals or {})
        expected = self._expected_signals(scan_type, provided)
        normalized = {
            signal_name: self._normalize_signal(signal_name, provided.get(signal_name))
            for signal_name in expected
        }

        missing_signals = [name for name, result in normalized.items() if result["status"] == "missing"]
        unavailable_signals = [
            name
            for name, result in normalized.items()
            if result["status"] != "missing" and not result["available"]
        ]
        scored_results = [
            result
            for result in normalized.values()
            if result["available"] and result["risk_score"] is not None and result["weight"] > 0
        ]

        if not scored_results:
            return self._unknown_result(
                scan_type=scan_type,
                normalized=normalized,
                missing_signals=missing_signals,
                unavailable_signals=unavailable_signals,
            )

        available_weight = sum(result["weight"] for result in scored_results)
        expected_weight = sum(
            self.weights.get(name, 0.0)
            for name in expected
            if self.weights.get(name, 0.0) > 0
        )
        coverage = (available_weight / expected_weight) if expected_weight > 0 else 1.0
        coverage = max(0.0, min(1.0, coverage))

        risk_score = sum(
            result["weight"] * float(result["risk_score"]) for result in scored_results
        ) / available_weight
        weighted_confidence = sum(
            result["weight"] * float(result["confidence"]) for result in scored_results
        ) / available_weight
        confidence_factor = 0.5 + (0.5 * coverage) if expected_weight > 0 else 0.8
        confidence_score = weighted_confidence * confidence_factor

        risk_score = self._clamp(risk_score)
        confidence_score = self._clamp(confidence_score)
        threat_level = self._classify(risk_score)
        limitations = self._collect_limitations(normalized, scored_results)

        if (
            confidence_score < self.min_confidence * 100
            and threat_level == "malicious"
        ):
            threat_level = "suspicious"
            limitations.append(
                "Confidence is below the configured minimum, so a malicious classification was downgraded to suspicious."
            )

        status = self._determine_status(
            coverage=coverage,
            confidence_score=confidence_score,
            missing_signals=missing_signals,
            unavailable_signals=unavailable_signals,
        )
        contributing_factors = self._collect_contributing_factors(scored_results)
        module_breakdown = self._build_module_breakdown(
            normalized=normalized,
            scored_results=scored_results,
            available_weight=available_weight,
        )
        explanation = self._build_explanation(
            scan_type=scan_type,
            risk_score=risk_score,
            confidence_score=confidence_score,
            threat_level=threat_level,
            status=status,
            scored_results=scored_results,
            missing_signals=missing_signals,
            unavailable_signals=unavailable_signals,
            coverage=coverage,
        )
        recommendations = self._recommendations(threat_level=threat_level, status=status)

        return ThreatAnalysisResult(
            scan_type=scan_type,
            risk_score=round(risk_score, 1),
            confidence_score=round(confidence_score, 1),
            threat_level=threat_level,
            status=status,
            contributing_factors=contributing_factors,
            module_breakdown=module_breakdown,
            missing_signals=missing_signals,
            unavailable_signals=unavailable_signals,
            explanation=explanation,
            recommendations=recommendations,
            limitations=limitations,
        )

    def _canonicalize_signals(self, signals: Mapping[str, Any]) -> Dict[str, Any]:
        """Map caller-friendly signal names to canonical scorer names."""
        canonical: Dict[str, Any] = {}
        exact_names = set(self.weights) | {name for names in self.expected_signals.values() for name in names}

        for key, value in signals.items():
            key_text = str(key)
            if key_text in exact_names:
                canonical[key_text] = value
                continue
            canonical[SIGNAL_ALIASES.get(key_text, key_text)] = value
        return canonical

    def _expected_signals(
        self,
        scan_type: str,
        provided: Mapping[str, Any],
    ) -> List[str]:
        """Return expected canonical signals for a scan type."""
        expected = list(self.expected_signals.get(scan_type, []))
        if expected:
            return expected
        return [name for name in self.weights if name in provided and self.weights.get(name, 0) > 0]

    def _normalize_signal(self, signal_name: str, raw: Any) -> Dict[str, Any]:
        """Normalize a module result into scorer-ready evidence."""
        weight = float(self.weights.get(signal_name, 0.0))
        if raw is None:
            return {
                "signal": signal_name,
                "status": "missing",
                "available": False,
                "risk_score": None,
                "confidence": None,
                "weight": weight,
                "indicators": [],
                "limitations": [],
                "error": None,
            }

        if isinstance(raw, ModuleResult):
            status = str(raw.status or "success").lower()
            available = bool(raw.available) and status not in UNAVAILABLE_STATUSES
            risk_score = self._normalize_percent(raw.risk_score, fraction_if_unit_interval=False)
            confidence = self._normalize_percent(raw.confidence, fraction_if_unit_interval=True)
            if risk_score is None:
                available = False
                status = "invalid" if status == "success" else status
            return {
                "signal": signal_name,
                "status": status,
                "available": available,
                "risk_score": risk_score,
                "confidence": confidence if confidence is not None else 50.0,
                "weight": weight,
                "indicators": list(raw.indicators),
                "limitations": list(raw.limitations),
                "error": raw.error,
            }

        if isinstance(raw, Mapping):
            status = str(raw.get("status", "success")).lower()
            available = bool(raw.get("available", True)) and status not in UNAVAILABLE_STATUSES
            risk_score, derived_confidence = self._extract_scores(signal_name, raw)
            confidence = self._normalize_percent(
                self._first_present(raw, "confidence_score", "confidence"),
                fraction_if_unit_interval=True,
            )
            if confidence is None:
                confidence = derived_confidence
            if confidence is None:
                confidence = 50.0
            if risk_score is None:
                available = False
                status = "invalid" if status == "success" else status
            return {
                "signal": signal_name,
                "status": status,
                "available": available,
                "risk_score": risk_score,
                "confidence": confidence,
                "weight": weight,
                "indicators": list(raw.get("indicators", []) or []),
                "limitations": list(raw.get("limitations", []) or []),
                "error": raw.get("error"),
            }

        try:
            scalar_risk = float(raw)
        except (TypeError, ValueError):
            return {
                "signal": signal_name,
                "status": "invalid",
                "available": False,
                "risk_score": None,
                "confidence": None,
                "weight": weight,
                "indicators": [],
                "limitations": [],
                "error": "Signal value is not a recognized module result or numeric score.",
            }
        if 0 < scalar_risk <= 1:
            scalar_risk *= 100
        return {
            "signal": signal_name,
            "status": "success",
            "available": True,
            "risk_score": self._clamp(scalar_risk),
            "confidence": 50.0,
            "weight": weight,
            "indicators": [],
            "limitations": [],
            "error": None,
        }

    def _extract_scores(self, signal_name: str, data: Mapping[str, Any]) -> tuple:
        """Extract normalized risk and optional derived confidence."""
        risk_value = self._first_present(data, "risk_score", "threat_score", "score")
        confidence_value = self._first_present(data, "confidence_score", "confidence")
        derived_confidence = None

        if signal_name == "bert_prediction":
            bert_risk, bert_confidence = self._bert_scores(data)
            derived_confidence = bert_confidence
            if risk_value is None and bert_risk is not None:
                return bert_risk, bert_confidence

        if risk_value is None and "suspicion_score" in data:
            risk_value = data.get("suspicion_score")
            return (
                self._normalize_percent(risk_value, fraction_if_unit_interval=True),
                self._normalize_percent(confidence_value, fraction_if_unit_interval=True)
                or derived_confidence,
            )

        risk_score = self._normalize_percent(
            risk_value,
            fraction_if_unit_interval=signal_name != "url_features",
        )
        if risk_score is None and signal_name == "url_features":
            # url_features normally provides risk_score directly. If a caller
            # supplies only score/threat_score as a fraction, accept it.
            risk_score = self._normalize_percent(risk_value, fraction_if_unit_interval=True)
        explicit_confidence = self._normalize_percent(
            confidence_value,
            fraction_if_unit_interval=True,
        )
        return risk_score, explicit_confidence if explicit_confidence is not None else derived_confidence

    def _bert_scores(self, data: Mapping[str, Any]) -> tuple:
        """Derive risk/confidence from common BERT result shapes."""
        probabilities = data.get("probabilities")
        if isinstance(probabilities, Mapping):
            benign = probabilities.get("benign", probabilities.get("safe", 0.0))
            phishing = probabilities.get("phishing", probabilities.get("malicious", 0.0))
            try:
                benign_f = float(benign)
                phishing_f = float(phishing)
            except (TypeError, ValueError):
                benign_f = phishing_f = 0.0
            if benign_f > 1 or phishing_f > 1:
                benign_f /= 100.0
                phishing_f /= 100.0
            if benign_f or phishing_f:
                return self._clamp(phishing_f * 100), self._clamp(max(benign_f, phishing_f) * 100)

        if isinstance(probabilities, (list, tuple)) and len(probabilities) >= 2:
            try:
                benign_f = float(probabilities[0])
                phishing_f = float(probabilities[1])
            except (TypeError, ValueError):
                benign_f = phishing_f = 0.0
            if benign_f > 1 or phishing_f > 1:
                benign_f /= 100.0
                phishing_f /= 100.0
            if benign_f or phishing_f:
                return self._clamp(phishing_f * 100), self._clamp(max(benign_f, phishing_f) * 100)

        label = self._first_present(data, "label", "prediction", "class", "bert_prediction")
        confidence = self._first_present(data, "confidence", "confidence_score")
        if confidence is None:
            return None, None
        try:
            confidence_fraction = float(confidence)
        except (TypeError, ValueError):
            return None, None
        if confidence_fraction > 1:
            confidence_fraction /= 100.0
        confidence_fraction = max(0.0, min(1.0, confidence_fraction))

        label_text = str(label).lower() if label is not None else ""
        if label_text in {"1", "phishing", "malicious", "positive"}:
            return self._clamp(confidence_fraction * 100), self._clamp(confidence_fraction * 100)
        if label_text in {"0", "benign", "safe", "negative"}:
            return self._clamp((1 - confidence_fraction) * 100), self._clamp(confidence_fraction * 100)
        if label_text == "suspicious":
            return self._clamp(confidence_fraction * 70), self._clamp(confidence_fraction * 100)
        return None, self._clamp(confidence_fraction * 100)

    def _classify(self, risk_score: float) -> str:
        """Classify a risk score using configured thresholds."""
        if risk_score <= self.thresholds["safe_max"]:
            return "safe"
        if risk_score <= self.thresholds["suspicious_max"]:
            return "suspicious"
        return "malicious"

    def _determine_status(
        self,
        coverage: float,
        confidence_score: float,
        missing_signals: List[str],
        unavailable_signals: List[str],
    ) -> str:
        """Determine whether the assessment is complete or partial."""
        if coverage >= 0.8 and confidence_score >= self.min_confidence * 100 and not missing_signals and not unavailable_signals:
            return "completed"
        return "partial"

    def _collect_contributing_factors(self, scored_results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Collect and sort explainable indicators from scored modules."""
        factors: List[Dict[str, Any]] = []
        for result in scored_results:
            for indicator in result["indicators"]:
                factor = self._indicator_to_dict(indicator, result["signal"])
                factors.append(factor)
        factors.sort(key=lambda item: abs(float(item.get("contribution", 0.0))), reverse=True)
        return factors

    def _indicator_to_dict(self, indicator: Any, signal_name: str) -> Dict[str, Any]:
        """Normalize Indicator objects or dictionaries for output."""
        if isinstance(indicator, Indicator):
            data = indicator.to_dict()
        elif isinstance(indicator, Mapping):
            data = dict(indicator)
        else:
            data = {"name": str(indicator), "value": indicator}
        data.setdefault("signal", signal_name)
        data.setdefault("module", data.get("source", signal_name))
        data.setdefault("direction", "neutral")
        data.setdefault("contribution", 0.0)
        data.setdefault("explanation", "")
        data.setdefault("caveat", "")
        return data

    def _build_module_breakdown(
        self,
        normalized: Mapping[str, Dict[str, Any]],
        scored_results: List[Dict[str, Any]],
        available_weight: float,
    ) -> Dict[str, Dict[str, Any]]:
        """Build a transparent per-signal breakdown."""
        scored_by_signal = {result["signal"]: result for result in scored_results}
        breakdown: Dict[str, Dict[str, Any]] = {}
        for signal_name, result in normalized.items():
            included = signal_name in scored_by_signal
            normalized_weight = 0.0
            if included:
                normalized_weight = result["weight"] / available_weight
            breakdown[signal_name] = {
                "status": result["status"],
                "available": result["available"],
                "included_in_score": included,
                "weight": result["weight"],
                "normalized_weight": round(normalized_weight, 4),
                "risk_score": result["risk_score"],
                "confidence": result["confidence"],
                "error": result["error"],
                "limitations": list(result["limitations"]),
            }
        return breakdown

    def _collect_limitations(
        self,
        normalized: Mapping[str, Dict[str, Any]],
        scored_results: List[Dict[str, Any]],
    ) -> List[str]:
        """Collect unique limitations from modules and scoring coverage."""
        limitations: List[str] = []
        seen = set()

        def add_limitations(items: List[str]) -> None:
            for item in items:
                text = str(item).strip()
                if text and text not in seen:
                    seen.add(text)
                    limitations.append(text)

        for result in scored_results:
            add_limitations(result["limitations"])
        for result in normalized.values():
            if not result["available"]:
                add_limitations(result["limitations"])
                if result["error"]:
                    add_limitations([f"Signal '{result['signal']}' error: {result['error']}"])

        limitations.append("Threat scores are advisory analysis outputs, not proof of safety or maliciousness.")
        return limitations

    def _build_explanation(
        self,
        scan_type: str,
        risk_score: float,
        confidence_score: float,
        threat_level: str,
        status: str,
        scored_results: List[Dict[str, Any]],
        missing_signals: List[str],
        unavailable_signals: List[str],
        coverage: float,
    ) -> str:
        """Build a concise human-readable scoring explanation."""
        scored_names = ", ".join(result["signal"] for result in scored_results) or "none"
        parts = [
            f"Unified {scan_type} assessment produced risk score {risk_score:.1f}/100 "
            f"({threat_level}) with confidence {confidence_score:.1f}/100.",
            f"Scored signals: {scored_names}. Evidence coverage: {coverage:.0%}.",
        ]
        if missing_signals:
            parts.append(f"Missing expected signals: {', '.join(missing_signals)}.")
        if unavailable_signals:
            parts.append(f"Unavailable expected signals: {', '.join(unavailable_signals)}.")
        if status == "partial":
            parts.append("The assessment is partial; absent evidence may change the verdict and must not be treated as clean.")
        return " ".join(parts)

    def _recommendations(self, threat_level: str, status: str) -> List[str]:
        """Return evidence-appropriate recommendations."""
        if threat_level == "malicious":
            return [
                "Do not open the resource, enter credentials, make payments, or download files.",
                "Verify the destination through an independent trusted channel.",
                "Report the item through your organization's security process if required.",
            ]
        if threat_level == "suspicious":
            return [
                "Avoid entering credentials or sensitive information until the destination is verified.",
                "Compare the domain and URL with an official source obtained independently.",
                "Review the listed indicators before deciding whether to proceed.",
            ]
        if threat_level == "safe" and status == "completed":
            return [
                "No significant indicators were detected within the analyzed evidence.",
                "Re-scan if the destination, content, or context changes.",
            ]
        if threat_level == "safe":
            return [
                "No significant indicators were detected in the available evidence, but coverage is limited.",
                "Treat the result as low-risk only for the signals that were analyzed.",
            ]
        return [
            "The scan could not produce enough reliable evidence for a verdict.",
            "Retry after required modules are available or provide a different input.",
        ]

    def _unknown_result(
        self,
        scan_type: str,
        normalized: Mapping[str, Dict[str, Any]],
        missing_signals: List[str],
        unavailable_signals: List[str],
    ) -> ThreatAnalysisResult:
        """Return an honest unknown result when no usable evidence exists."""
        limitations = [
            "Insufficient reliable evidence was available to compute a meaningful threat score.",
            "Threat scores are advisory analysis outputs, not proof of safety or maliciousness.",
        ]
        for result in normalized.values():
            limitations.extend(result["limitations"])
            if result["error"]:
                limitations.append(f"Signal '{result['signal']}' error: {result['error']}")
        explanation = (
            f"Unified {scan_type} assessment could not compute a score because no expected "
            "signal produced usable evidence. This result is unknown, not safe."
        )
        return ThreatAnalysisResult(
            scan_type=scan_type,
            risk_score=None,
            confidence_score=0.0,
            threat_level="unknown",
            status="unknown",
            contributing_factors=[],
            module_breakdown=self._build_module_breakdown(
                normalized=normalized,
                scored_results=[],
                available_weight=0.0,
            ),
            missing_signals=missing_signals,
            unavailable_signals=unavailable_signals,
            explanation=explanation,
            recommendations=self._recommendations(threat_level="unknown", status="unknown"),
            limitations=list(dict.fromkeys(limitations)),
        )

    @staticmethod
    def _first_present(data: Mapping[str, Any], *keys: str) -> Any:
        """Return the first non-None value among candidate keys."""
        for key in keys:
            if key in data and data[key] is not None:
                return data[key]
        return None

    @staticmethod
    def _normalize_percent(value: Any, fraction_if_unit_interval: bool) -> Optional[float]:
        """Normalize a score-like value to a 0-100 percentage."""
        if value is None:
            return None
        try:
            number = float(value)
        except (TypeError, ValueError):
            return None
        if fraction_if_unit_interval and 0 <= number <= 1:
            number *= 100
        return ThreatScorer._clamp(number)

    @staticmethod
    def _clamp(value: float) -> float:
        """Clamp a numeric value to the 0-100 range."""
        return max(0.0, min(100.0, float(value)))
