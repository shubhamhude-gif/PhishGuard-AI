# Threat Scoring Methodology

**Project:** PhishGuard AI  
**Phase:** 4 — Feature Extraction and Threat Scoring  
**Status:** Implemented

---

## 1. Purpose

The unified threat scoring engine combines evidence from multiple detection modules into an explainable risk assessment. It is designed to avoid misleading results by:

- Separating **risk score** from **confidence score**
- Treating missing or failed modules as unavailable evidence, not as clean results
- Renormalizing weights only over signals that actually produced usable evidence
- Reducing confidence when expected evidence coverage is incomplete
- Downgrading malicious verdicts when confidence is below the configured minimum
- Recording every contributing indicator with a plain-language explanation

---

## 2. Components

### 2.1 Shared contracts

Location: `app/engines/contracts.py`

- `Indicator` — one explainable evidence item
- `ModuleResult` — standardized module output
- `ThreatAnalysisResult` — final scorer output

All future engines should return `ModuleResult` or a compatible dictionary so the scorer can consume them consistently.

### 2.2 URL feature extractor

Location: `app/engines/url_feature_extractor.py`

The extractor parses a URL locally and produces deterministic lexical features such as:

- URL/domain length
- Subdomain depth
- IP-address usage
- HTTP/HTTPS scheme
- Non-standard ports
- Special characters and digit ratio
- URL shorteners
- Phishing keywords
- Suspicious TLDs
- Domain entropy
- Punycode, encoding, query depth, and credential-in-URL indicators

The extractor never visits, fetches, executes, or renders the submitted URL.

Its module-level `risk_score` is capped at **65/100** because lexical features alone are weak evidence and should not independently produce a malicious verdict.

### 2.3 Unified threat scorer

Location: `app/engines/threat_scorer.py`

The scorer accepts normalized signals such as:

- `bert_prediction`
- `url_features`
- `threat_intelligence`
- `local_reputation`
- `ocr_keywords`
- `qr_embedded_url`
- `logo_suspicion`

Default weights are configured in `config.yaml` under `threat_scoring.weights`.

---

## 3. Scoring Algorithm

### 3.1 Signal normalization

Each expected signal is normalized to:

- `risk_score`: suspicious-evidence score, 0–100
- `confidence`: confidence in that signal, 0–100
- `status`: `success`, `partial`, `failed`, `unavailable`, `skipped`, `missing`, or `invalid`
- `available`: whether the signal produced usable evidence
- `indicators`: explainable contributing factors
- `limitations`: caveats that must be surfaced to users

BERT outputs are adapted automatically. Supported shapes include:

```python
{"label": 1, "confidence": 0.9, "probabilities": [0.1, 0.9]}
{"prediction": "phishing", "confidence": 0.9}
{"probabilities": {"benign": 0.1, "phishing": 0.9}}
```

For binary BERT results, the phishing probability is used as the risk contribution and the maximum class probability is used as confidence.

### 3.2 Weighting

For available scored signals:

```text
normalized_weight_i = configured_weight_i / sum(configured_weights_available)
```

The risk score is the weighted average of available signal risk scores:

```text
risk_score = sum(normalized_weight_i * risk_score_i)
```

Missing or unavailable signals are excluded from the numerator but still reduce confidence through evidence coverage.

### 3.3 Evidence coverage and confidence

Evidence coverage is calculated as:

```text
coverage = sum(weights_available) / sum(weights_expected)
```

Confidence is then adjusted conservatively:

```text
confidence_score = weighted_signal_confidence * (0.5 + 0.5 * coverage)
```

This means a scan supported by only one or two modules cannot reach the same confidence as a scan with full module coverage.

### 3.4 Classification thresholds

Default thresholds from `config.yaml`:

| Risk score | Verdict |
|---:|---|
| 0–30 | Safe |
| 31–70 | Suspicious |
| 71–100 | Malicious |

If `confidence_score` is below `min_confidence` (default 60/100), a malicious verdict is downgraded to suspicious and the limitation is recorded.

### 3.5 Status values

- `completed`: sufficient expected evidence was available and confidence met the minimum
- `partial`: some expected evidence was missing, unavailable, or low-confidence
- `unknown`: no usable evidence was available; the result is explicitly not safe

---

## 4. Example Usage

```python
from app.engines import ThreatScorer, URLFeatureExtractor

extractor = URLFeatureExtractor()
scorer = ThreatScorer()

url = "https://example.com"
features = extractor.extract(url)

result = scorer.compute_score(
    signals={
        "bert_prediction": {
            "label": 0,
            "confidence": 0.95,
            "probabilities": [0.95, 0.05],
        },
        "url_features": features,
        "threat_intelligence": {
            "risk_score": 10,
            "confidence": 80,
        },
        "local_reputation": {
            "risk_score": 5,
            "confidence": 70,
        },
    },
    scan_type="url",
)

print(result.to_dict())
```

---

## 5. Output Contract

`ThreatAnalysisResult.to_dict()` returns:

- `scan_type`
- `risk_score`
- `confidence_score`
- `threat_level`
- `status`
- `contributing_factors`
- `module_breakdown`
- `missing_signals`
- `unavailable_signals`
- `explanation`
- `recommendations`
- `limitations`

Every contributing factor includes the indicator name, source signal/module, observed value, contribution, direction, explanation, and caveat where applicable.

---

## 6. Safety and Honesty Rules

- Do not treat absent evidence as evidence of safety.
- Do not present heuristic keyword matches as proof of phishing.
- Do not show `unknown` or `partial` results as clean/safe.
- Do not claim live-world accuracy from the current small BERT test set.
- Do not let one weak module dominate when stronger corroborating signals are unavailable; instead, reduce confidence and mark the assessment partial.
- Preserve limitations in reports, API responses, and the detailed scan-result page.

---

## 7. Testing

Focused Phase 4 tests:

```bash
venv/Scripts/python.exe -m pytest tests/test_url_feature_extractor.py tests/test_threat_scorer.py -q
```

Full current suite:

```bash
venv/Scripts/python.exe -m pytest -q
```

The tests cover deterministic extraction, invalid URLs, risk caps, safe/suspicious/malicious scoring, missing and unavailable signals, confidence reduction, BERT probability mapping, aliases, and integration between the feature extractor and scorer.

---

## 8. Known Limitations

- The scorer is only as good as the signals provided by upstream modules.
- Threat intelligence and local reputation providers are not yet implemented; until then, URL scans will normally be `partial` unless those signals are supplied.
- Lexical URL features are capped and should be treated as supporting evidence.
- BERT probabilities are adapted into risk/confidence values; future work should store raw model probabilities alongside derived scores.
- Multimedia modules will reuse this contract in later phases.
