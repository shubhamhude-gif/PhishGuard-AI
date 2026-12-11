# Phase 4: Feature Extraction & Threat Scoring — Completion Report

**Project:** PhishGuard AI  
**Phase:** 4 — Feature Extraction & Threat Scoring  
**Date:** December 12, 2026  
**Status:** COMPLETE

---

## 1. Executive Summary

Phase 4 implemented the first scoring layer for PhishGuard AI without modifying the trained BERT artifacts. The phase adds:

- A deterministic URL feature extractor
- A unified explainable threat scoring engine
- Shared engine contracts for future modules
- Configuration-driven weights, thresholds, expected signals, and confidence rules
- Unit tests covering safe, suspicious, malicious, missing-signal, unavailable-signal, and unknown cases
- Scoring methodology documentation

No Flask routes, database tables, frontend pages, OCR/QR/video modules, threat-intelligence providers, or report generation were implemented in this phase.

---

## 2. Files Added

- `app/engines/contracts.py`
- `app/engines/url_feature_extractor.py`
- `app/engines/threat_scorer.py`
- `tests/test_url_feature_extractor.py`
- `tests/test_threat_scorer.py`
- `docs/SCORING.md`
- `PHASE_4_COMPLETE.md`

## 3. Files Modified

- `app/engines/__init__.py` — exports Phase 4 engine contracts/classes
- `config.yaml` — updated `threat_scoring` weights, expected signals, thresholds, and added suspicious TLD configuration
- `tests/test_placeholder.py` — updated outdated skip reasons only

---

## 3.1 Implementation Notes

### URL feature extractor

`URLFeatureExtractor.extract(url)` returns a `ModuleResult` containing:

- Extracted lexical features
- Per-feature plain-language explanations
- Risk-increasing indicators
- Capped module risk score
- Confidence value
- Limitations

The extractor is deterministic and never visits or executes the submitted URL. Its risk score is capped at 65/100 so lexical evidence alone cannot produce a malicious verdict.

### Threat scorer

`ThreatScorer.compute_score(signals, scan_type)` returns a `ThreatAnalysisResult` containing:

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

The scorer supports `ModuleResult` objects, dictionaries, BERT probability outputs, aliases such as `bert`, and scalar scores. Missing or unavailable expected signals reduce confidence and mark the result `partial`; no usable evidence returns `unknown`, not `safe`.

---

## 4. Design Decisions

1. **Evidence coverage is explicit.** Expected signals are configured per scan type. Missing providers/modules reduce confidence instead of being treated as clean.
2. **Risk and confidence are separate.** A high risk score with low confidence is downgraded from malicious to suspicious.
3. **Lexical features are capped.** URL structure alone is supporting evidence, not definitive proof.
4. **BERT outputs are adapted, not rewritten.** The scorer accepts common BERT result shapes without modifying trained model artifacts.
5. **No fabricated metrics.** The scorer only evaluates signals supplied by real modules/tests.

---

## 5. Test Results

Command:

```bash
venv/Scripts/python.exe -m pytest -q
```

Result:

```text
24 passed, 4 skipped in 0.93s
```

Focused Phase 4 result:

```text
17 passed in 1.12s
```

Coverage for Phase 4 modules during the focused run:

- `app/engines/contracts.py`: 97%
- `app/engines/threat_scorer.py`: 84%
- `app/engines/url_feature_extractor.py`: 91%

Skipped tests are pre-existing placeholders for later phases: BERT detector wrapper, conditional logo analyzer, and API endpoints.

---

## 6. Configuration

`config.yaml` now defines:

- Canonical weights for `bert_prediction`, `url_features`, `threat_intelligence`, `local_reputation`, `ocr_keywords`, `qr_embedded_url`, and `logo_suspicion`
- Expected signals for `url`, `image`, `qr`, `video`, and `logo` scan types
- `safe_max = 30` and `suspicious_max = 70`
- `min_confidence = 0.60`
- Suspicious TLD and URL-shortener configuration for the feature extractor

---

## 7. Limitations

- Threat intelligence and local reputation signals are not yet implemented, so real URL scans will normally be `partial` until those modules exist.
- BERT detector wrapper integration is still pending backend work.
- Multimedia modules are not yet implemented.
- The scorer does not persist results; database integration is a later phase.
- Lexical URL features are heuristic and capped by design.

---

## 8. Next Steps

Per the approved specification, the next implementation track is:

- Phase 5: Dataset Enhancement and Training Preparation — required, may run in parallel
- Phase 6: Detection Pipeline Expansion — OCR, QR, image/screenshot, conditional logo/reference, video
- Phase 7: Backend, Authentication, Database, and Core APIs

Phase 4 exit criteria are satisfied: deterministic scoring, no fabricated evidence, unknown/partial states supported, tests passing, and documentation added.
