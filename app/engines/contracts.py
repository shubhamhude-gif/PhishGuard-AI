"""Shared contracts for PhishGuard AI detection engines.

These dataclasses define the standardized evidence format used by URL,
multimedia, threat-intelligence, and scoring components. They are intentionally
framework-agnostic so engines can be tested without Flask or a database.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Indicator:
    """A single explainable piece of detection evidence."""

    name: str
    source: str
    value: Any = None
    weight: float = 0.0
    contribution: float = 0.0
    explanation: str = ""
    direction: str = "neutral"
    caveat: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Return a JSON-serializable representation of the indicator."""
        return {
            "name": self.name,
            "source": self.source,
            "value": self.value,
            "weight": self.weight,
            "contribution": self.contribution,
            "explanation": self.explanation,
            "direction": self.direction,
            "caveat": self.caveat,
        }


@dataclass
class ModuleResult:
    """Standardized result returned by a detection module.

    Attributes:
        module: Stable module identifier, such as ``url_feature_extractor``.
        status: One of ``success``, ``partial``, ``failed``, ``unavailable``,
            or ``skipped``.
        available: Whether the module produced usable evidence.
        risk_score: Normalized suspicious-evidence score from 0 to 100.
        confidence: Confidence in this module's assessment from 0 to 100.
        indicators: Explainable indicators produced by the module.
        evidence: Module-specific raw or normalized evidence.
        explanation: Short human-readable module explanation.
        limitations: Caveats that should be surfaced to users.
        error: Safe error message when the module cannot complete.
    """

    module: str
    status: str = "success"
    available: bool = True
    risk_score: Optional[float] = None
    confidence: Optional[float] = None
    indicators: List[Indicator] = field(default_factory=list)
    evidence: Dict[str, Any] = field(default_factory=dict)
    explanation: str = ""
    limitations: List[str] = field(default_factory=list)
    error: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Return a JSON-serializable representation of the module result."""
        return {
            "module": self.module,
            "status": self.status,
            "available": self.available,
            "risk_score": self.risk_score,
            "confidence": self.confidence,
            "indicators": [indicator.to_dict() for indicator in self.indicators],
            "evidence": self.evidence,
            "explanation": self.explanation,
            "limitations": list(self.limitations),
            "error": self.error,
        }


@dataclass
class ThreatAnalysisResult:
    """Final explainable threat assessment produced by the scorer."""

    scan_type: str
    risk_score: Optional[float]
    confidence_score: Optional[float]
    threat_level: str
    status: str
    contributing_factors: List[Dict[str, Any]] = field(default_factory=list)
    module_breakdown: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    missing_signals: List[str] = field(default_factory=list)
    unavailable_signals: List[str] = field(default_factory=list)
    explanation: str = ""
    recommendations: List[str] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Return a JSON-serializable representation of the assessment."""
        return {
            "scan_type": self.scan_type,
            "risk_score": self.risk_score,
            "confidence_score": self.confidence_score,
            "threat_level": self.threat_level,
            "status": self.status,
            "contributing_factors": list(self.contributing_factors),
            "module_breakdown": self.module_breakdown,
            "missing_signals": list(self.missing_signals),
            "unavailable_signals": list(self.unavailable_signals),
            "explanation": self.explanation,
            "recommendations": list(self.recommendations),
            "limitations": list(self.limitations),
        }
