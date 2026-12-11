"""Baseline ML URL classifier wrapper for comparison and fallback evidence."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional

import joblib
import numpy as np

from app.engines.contracts import ModuleResult
from app.engines.url_feature_extractor import URLFeatureExtractor


class BaselineDetector:
    """Load the sklearn baseline model trained by training/train_baseline.py."""

    MODULE_NAME = "baseline_ml"

    def __init__(self, model_path: str = "models/baseline/baseline_model.joblib") -> None:
        self.model_path = Path(model_path)
        self._bundle: Optional[Dict[str, Any]] = None
        self._load_error: Optional[str] = None
        self.extractor = URLFeatureExtractor()

    @classmethod
    def from_config(cls, config: Optional[Dict[str, Any]] = None) -> "BaselineDetector":
        config = config or {}
        return cls(model_path=config.get("models", {}).get("baseline", {}).get("model_path", "models/baseline/baseline_model.joblib"))

    def _ensure_loaded(self) -> bool:
        if self._bundle is not None:
            return True
        if self._load_error:
            return False
        try:
            self._bundle = joblib.load(self.model_path)
            return True
        except Exception as exc:  # pragma: no cover - environment dependent
            self._load_error = f"Baseline model could not be loaded: {exc}"
            return False

    def _features(self, url: str) -> np.ndarray:
        result = self.extractor.extract(url)
        features = result.evidence.get("features", {}) if result.available else {}
        names = self._bundle["features"] if self._bundle else []
        vector = []
        for name in names:
            value = features.get(name, 0)
            if isinstance(value, bool):
                value = int(value)
            try:
                vector.append(float(value))
            except (TypeError, ValueError):
                vector.append(0.0)
        return np.array([vector], dtype=float)

    def predict(self, url: str) -> Dict[str, Any]:
        if not self._ensure_loaded():
            raise RuntimeError(self._load_error or "Baseline model unavailable")
        assert self._bundle is not None
        model = self._bundle["model"]
        X = self._features(url)
        proba = model.predict_proba(X)[0]
        classes = list(model.classes_)
        phishing_index = classes.index(1) if 1 in classes else len(classes) - 1
        phishing_prob = float(proba[phishing_index])
        benign_prob = float(proba[classes.index(0)]) if 0 in classes else 1.0 - phishing_prob
        return {
            "model_name": self._bundle.get("model_name"),
            "label": "phishing" if phishing_prob >= benign_prob else "benign",
            "probabilities": {"benign": benign_prob, "phishing": phishing_prob},
            "confidence": max(benign_prob, phishing_prob),
        }

    def analyze(self, url: str) -> ModuleResult:
        try:
            prediction = self.predict(url)
        except Exception as exc:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="unavailable",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": str(exc)},
                explanation="Baseline ML model is unavailable.",
                limitations=["Baseline comparison was not available for this scan."],
                error=str(exc),
            )
        phishing_prob = prediction["probabilities"].get("phishing", 0.0)
        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=max(0.0, min(100.0, phishing_prob * 100.0)),
            confidence=float(prediction["confidence"]) * 100.0,
            evidence={"prediction": prediction},
            explanation=(
                f"Baseline {prediction.get('model_name', 'ML')} model predicts "
                f"'{prediction['label']}' with phishing probability {phishing_prob:.3f}."
            ),
            limitations=[
                "Baseline model uses lexical features only and is for comparison, not the primary verdict.",
            ],
        )
