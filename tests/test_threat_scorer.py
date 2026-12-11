"""Unit tests for ThreatScorer (Phase 4)."""

import pytest

from app.engines import ThreatScorer, URLFeatureExtractor
from app.engines.contracts import ModuleResult


@pytest.fixture
def url_extractor():
    return URLFeatureExtractor()


def _bert_signal(label=1, confidence=0.9):
    return {
        "bert_prediction": {
            "label": label,
            "confidence": confidence,
            "probabilities": [1 - confidence, confidence] if label == 1 else [confidence, 1 - confidence],
        }
    }


def _safe_module_result(module="test_module", risk=10.0, confidence=80.0):
    return ModuleResult(
        module=module,
        status="success",
        available=True,
        risk_score=risk,
        confidence=confidence,
        explanation="Test module result.",
    )


def test_safe_url_assessment_with_all_expected_signals():
    scorer = ThreatScorer()
    signals = {
        "bert": {"label": 0, "confidence": 0.95, "probabilities": [0.95, 0.05]},
        "url_features": _safe_module_result("url_feature_extractor", risk=5.0, confidence=75.0),
        "threat_intelligence": {"risk_score": 10.0, "confidence": 80.0},
        "local_reputation": {"risk_score": 5.0, "confidence": 70.0},
    }

    result = scorer.compute_score(signals, scan_type="url")

    assert result.threat_level == "safe"
    assert result.status == "completed"
    assert result.risk_score is not None and result.risk_score < 30
    assert result.confidence_score is not None and result.confidence_score >= 60
    assert result.missing_signals == []
    assert result.unavailable_signals == []
    assert "risk score" in result.explanation.lower()


def test_malicious_url_assessment_with_all_expected_signals():
    scorer = ThreatScorer()
    signals = {
        "bert": {"label": 1, "confidence": 0.95, "probabilities": [0.05, 0.95]},
        "url_features": _safe_module_result("url_feature_extractor", risk=65.0, confidence=75.0),
        "threat_intelligence": {"risk_score": 90.0, "confidence": 85.0},
        "local_reputation": {"risk_score": 80.0, "confidence": 75.0},
    }

    result = scorer.compute_score(signals, scan_type="url")

    assert result.threat_level == "malicious"
    assert result.status == "completed"
    assert result.risk_score is not None and result.risk_score > 70
    assert result.confidence_score is not None and result.confidence_score >= 60
    assert result.recommendations


def test_missing_signals_reduce_confidence_and_mark_partial():
    scorer = ThreatScorer()
    signals = {
        "bert_prediction": {"risk_score": 90.0, "confidence": 50.0},
        "url_features": _safe_module_result("url_feature_extractor", risk=65.0, confidence=75.0),
    }

    result = scorer.compute_score(signals, scan_type="url")

    assert result.status == "partial"
    assert "threat_intelligence" in result.missing_signals
    assert "local_reputation" in result.missing_signals
    assert result.confidence_score is not None and result.confidence_score < 60
    # High risk with low confidence must not remain malicious.
    assert result.threat_level == "suspicious"


def test_no_usable_signals_returns_unknown_not_safe():
    scorer = ThreatScorer()
    result = scorer.compute_score({}, scan_type="url")

    assert result.threat_level == "unknown"
    assert result.status == "unknown"
    assert result.risk_score is None
    assert result.confidence_score == 0.0
    assert set(result.missing_signals) == {
        "bert_prediction",
        "url_features",
        "threat_intelligence",
        "local_reputation",
    }
    assert "unknown, not safe" in result.explanation


def test_unavailable_module_is_not_treated_as_clean():
    scorer = ThreatScorer()
    failed_features = ModuleResult(
        module="url_feature_extractor",
        status="failed",
        available=False,
        risk_score=None,
        confidence=None,
        error="invalid URL",
    )
    signals = {
        "bert_prediction": {"risk_score": 20.0, "confidence": 80.0},
        "url_features": failed_features,
        "threat_intelligence": {"risk_score": 15.0, "confidence": 75.0},
        "local_reputation": {"risk_score": 10.0, "confidence": 70.0},
    }

    result = scorer.compute_score(signals, scan_type="url")

    assert "url_features" in result.unavailable_signals
    assert result.status == "partial"
    assert any("invalid URL" in limitation for limitation in result.limitations)


def test_bert_alias_and_label_mapping():
    scorer = ThreatScorer(
        weights={"bert_prediction": 1.0},
        thresholds={"safe_max": 30.0, "suspicious_max": 70.0},
        expected_signals={"url": ["bert_prediction"]},
        min_confidence=0.60,
    )

    result = scorer.compute_score({"bert": {"label": 1, "confidence": 0.9}}, scan_type="url")

    assert result.threat_level == "malicious"
    assert result.risk_score == pytest.approx(90.0)
    assert result.confidence_score == pytest.approx(90.0)
    assert result.status == "completed"


def test_bert_probabilities_drive_risk_score():
    scorer = ThreatScorer(
        weights={"bert_prediction": 1.0},
        thresholds={"safe_max": 30.0, "suspicious_max": 70.0},
        expected_signals={"url": ["bert_prediction"]},
        min_confidence=0.60,
    )

    result = scorer.compute_score(
        {"bert_prediction": {"probabilities": [0.2, 0.8]}},
        scan_type="url",
    )

    assert result.risk_score == pytest.approx(80.0)
    assert result.threat_level == "malicious"


def test_url_feature_extractor_integrates_with_scorer(url_extractor):
    scorer = ThreatScorer(
        weights={"url_features": 1.0},
        thresholds={"safe_max": 30.0, "suspicious_max": 70.0},
        expected_signals={"url": ["url_features"]},
        min_confidence=0.60,
    )
    feature_result = url_extractor.extract("http://192.168.1.1:8080/login/verify")

    result = scorer.compute_score({"url_features": feature_result}, scan_type="url")

    assert result.threat_level == "suspicious"
    assert result.status == "completed"
    assert result.risk_score == pytest.approx(feature_result.risk_score)
    assert result.contributing_factors
    assert all("explanation" in factor for factor in result.contributing_factors)


def test_deterministic_scoring_for_identical_inputs():
    scorer = ThreatScorer()
    signals = {
        "bert_prediction": {"risk_score": 55.0, "confidence": 70.0},
        "url_features": _safe_module_result("url_feature_extractor", risk=30.0, confidence=75.0),
        "threat_intelligence": {"risk_score": 45.0, "confidence": 65.0},
        "local_reputation": {"risk_score": 35.0, "confidence": 60.0},
    }

    first = scorer.compute_score(signals, scan_type="url")
    second = scorer.compute_score(signals, scan_type="url")

    assert first.to_dict() == second.to_dict()


def test_from_config_loads_weights_thresholds_and_expected_signals():
    scorer = ThreatScorer.from_config(
        {
            "threat_scoring": {
                "weights": {"bert_prediction": 1.0},
                "thresholds": {"safe": 20, "suspicious": 60},
                "expected_signals": {"url": ["bert_prediction"]},
                "min_confidence": 0.5,
            }
        }
    )

    result = scorer.compute_score({"bert": {"risk_score": 55.0, "confidence": 80.0}}, scan_type="url")

    assert result.threat_level == "suspicious"
    assert scorer.thresholds["safe_max"] == 20.0
    assert scorer.thresholds["suspicious_max"] == 60.0
