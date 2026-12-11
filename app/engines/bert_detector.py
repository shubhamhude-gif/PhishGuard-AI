"""Lazy-loaded BERT URL phishing classifier wrapper."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, Optional

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

from app.engines.contracts import Indicator, ModuleResult


class BERTDetector:
    """Load the local BERT checkpoint and return standardized module results."""

    MODULE_NAME = "bert_prediction"

    def __init__(self, model_path: str = "models/bert", max_length: int = 128, device: str = "cpu") -> None:
        self.model_path = Path(model_path)
        self.max_length = int(max_length)
        self.device = torch.device(device if torch.cuda.is_available() or device == "cpu" else "cpu")
        self._tokenizer = None
        self._model = None
        self._load_error: Optional[str] = None

    @classmethod
    def from_config(cls, config: Optional[Dict[str, Any]] = None) -> "BERTDetector":
        config = config or {}
        bert = config.get("models", {}).get("bert", {})
        return cls(
            model_path=bert.get("model_path", "models/bert"),
            max_length=bert.get("max_length", 128),
            device=bert.get("device", "cpu"),
        )

    def _ensure_loaded(self) -> bool:
        if self._model is not None and self._tokenizer is not None:
            return True
        if self._load_error:
            return False
        try:
            self._tokenizer = AutoTokenizer.from_pretrained(str(self.model_path), local_files_only=True)
            self._model = AutoModelForSequenceClassification.from_pretrained(str(self.model_path), local_files_only=True)
            self._model.to(self.device)
            self._model.eval()
            return True
        except Exception as exc:  # pragma: no cover - environment dependent
            self._load_error = f"BERT model could not be loaded: {exc}"
            return False

    def predict(self, url: str) -> Dict[str, Any]:
        """Return raw prediction probabilities for a URL."""
        if not self._ensure_loaded():
            raise RuntimeError(self._load_error or "BERT model unavailable")
        assert self._tokenizer is not None and self._model is not None
        inputs = self._tokenizer(
            url,
            return_tensors="pt",
            truncation=True,
            max_length=self.max_length,
            padding=True,
        )
        inputs = {key: value.to(self.device) for key, value in inputs.items()}
        with torch.no_grad():
            logits = self._model(**inputs).logits
        probs = torch.softmax(logits, dim=-1)[0].detach().cpu().tolist()
        benign = float(probs[0])
        phishing = float(probs[1]) if len(probs) > 1 else 0.0
        return {
            "label": "phishing" if phishing >= benign else "benign",
            "probabilities": {"benign": benign, "phishing": phishing},
            "confidence": max(benign, phishing),
        }

    def analyze(self, url: str) -> ModuleResult:
        """Analyze a URL and return a ModuleResult for the scorer."""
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
                explanation="BERT URL classifier is unavailable.",
                limitations=["BERT inference failed; this signal was excluded from scoring."],
                error=str(exc),
            )

        probs = prediction["probabilities"]
        phishing_prob = probs.get("phishing", 0.0)
        confidence = float(prediction["confidence"])
        risk_score = max(0.0, min(100.0, phishing_prob * 100.0))
        indicators = []
        if phishing_prob >= 0.5:
            indicators.append(
                Indicator(
                    name="bert_phishing_probability",
                    source=self.MODULE_NAME,
                    value=round(phishing_prob, 4),
                    weight=risk_score,
                    contribution=risk_score,
                    explanation="The fine-tuned BERT classifier assigns a high phishing probability to this URL.",
                    direction="increase_risk",
                    caveat="Neural classifiers can be confident on unusual but legitimate URLs.",
                )
            )
        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=risk_score,
            confidence=confidence * 100.0,
            indicators=indicators,
            evidence={
                "prediction": prediction,
                "model_path": str(self.model_path),
                "max_length": self.max_length,
            },
            explanation=(
                f"BERT predicts '{prediction['label']}' with phishing probability "
                f"{phishing_prob:.3f}."
            ),
            limitations=[
                "BERT was trained on a limited URL dataset and may not generalize to all campaigns.",
                "Probability is model confidence, not a guarantee of safety or maliciousness.",
            ],
        )
