"""Detection engines for PhishGuard AI."""

from app.engines.baseline_detector import BaselineDetector
from app.engines.bert_detector import BERTDetector
from app.engines.contracts import Indicator, ModuleResult, ThreatAnalysisResult
from app.engines.media import LogoSimilarityAnalyzer, OCRAnalyzer, QRCodeAnalyzer, VideoAnalyzer
from app.engines.pipeline import ScanPipeline
from app.engines.threat_scorer import ThreatScorer
from app.engines.url_feature_extractor import URLFeatureExtractor

__all__ = [
    "BaselineDetector",
    "BERTDetector",
    "Indicator",
    "LogoSimilarityAnalyzer",
    "ModuleResult",
    "OCRAnalyzer",
    "QRCodeAnalyzer",
    "ScanPipeline",
    "ThreatAnalysisResult",
    "ThreatScorer",
    "URLFeatureExtractor",
    "VideoAnalyzer",
]
