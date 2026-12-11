"""Unit tests for URLFeatureExtractor (Phase 4)."""

import pytest

from app.engines import URLFeatureExtractor
from app.engines.url_feature_extractor import URLFeatureExtractor as DirectExtractor


@pytest.fixture
def extractor():
    return URLFeatureExtractor()


def test_extract_safe_url_features(extractor):
    result = extractor.extract("https://www.example.com/path")

    assert result.module == "url_feature_extractor"
    assert result.status == "success"
    assert result.available is True
    assert result.risk_score == 0.0
    assert result.confidence == 75.0

    features = result.evidence["features"]
    assert features["has_https"] is True
    assert features["has_ip"] is False
    assert features["subdomain_count"] == 1
    assert features["phishing_keyword_count"] == 0

    explanations = result.evidence["feature_explanations"]
    assert set(explanations) == set(features)


def test_extract_suspicious_url_features(extractor):
    result = extractor.extract("http://192.168.1.1:8080/login/verify?user=1234567890")

    assert result.available is True
    assert result.risk_score <= URLFeatureExtractor.MAX_LEXICAL_RISK_SCORE
    assert result.risk_score > 0

    features = result.evidence["features"]
    assert features["has_ip"] is True
    assert features["has_port"] is True
    assert features["port"] == 8080
    assert features["scheme"] == "http"
    assert "login" in features["phishing_keywords"]
    assert "verify" in features["phishing_keywords"]

    indicator_names = {indicator.name for indicator in result.indicators}
    assert "ip_address_in_url" in indicator_names
    assert "phishing_keywords" in indicator_names
    assert "non_standard_port" in indicator_names
    assert "insecure_http_scheme" in indicator_names


def test_lexical_risk_is_capped_below_malicious(extractor):
    result = extractor.extract(
        "http://user:pass@xn--pple-43d.com:8080/" + "a" * 120 + "/login/verify/account?x=1&y=2"
    )

    assert result.available is True
    assert result.risk_score <= 65.0
    assert any("capped" in limitation for limitation in result.limitations)


def test_invalid_url_returns_failure(extractor):
    result = extractor.extract("not a url")

    assert result.available is False
    assert result.status == "failed"
    assert result.risk_score is None
    assert result.error


def test_empty_url_returns_failure(extractor):
    result = extractor.extract("   ")

    assert result.available is False
    assert result.status == "failed"


def test_from_config_uses_url_features_section():
    extractor = DirectExtractor.from_config(
        {
            "url_features": {
                "suspicious_length": 20,
                "max_subdomains": 1,
                "phishing_keywords": ["login"],
                "suspicious_tlds": ["xyz"],
                "url_shorteners": ["bit.ly"],
            }
        }
    )

    result = extractor.extract("https://a.b.example.xyz/login")
    features = result.evidence["features"]

    assert features["url_length"] > 20
    assert features["subdomain_count"] > 1
    assert features["suspicious_tld"] is True
    assert "login" in features["phishing_keywords"]


def test_extraction_is_deterministic(extractor):
    url = "https://secure-login.example.com/verify?account=123"
    first = extractor.extract(url)
    second = extractor.extract(url)

    assert first.risk_score == second.risk_score
    assert first.confidence == second.confidence
    assert [indicator.name for indicator in first.indicators] == [
        indicator.name for indicator in second.indicators
    ]
