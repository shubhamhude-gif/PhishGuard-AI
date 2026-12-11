"""Threat intelligence providers with mandatory local fallback.

External providers are only used when API keys are configured. When they are
absent or fail, the service falls back to local blocklist/reputation files so
the application remains functional offline.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from urllib.parse import urlparse

import requests

from app.engines.contracts import Indicator, ModuleResult


def _domain_of(url_or_domain: str) -> str:
    text = (url_or_domain or "").strip().lower()
    if not text:
        return ""
    if "://" not in text:
        text = "https://" + text
    try:
        host = urlparse(text).netloc
    except Exception:
        host = text
    host = host.split("@")[-1].split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    parts = [p for p in host.split(".") if p]
    if len(parts) >= 3 and parts[-2] in {"co", "com", "org", "net", "ac", "gov"}:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


class LocalReputationProvider:
    """Local reputation using Tranco benign list and phishing blocklists."""

    MODULE_NAME = "local_reputation"

    def __init__(self, project_root: Path) -> None:
        self.project_root = Path(project_root)
        self.phishing_domains: set[str] = set()
        self.benign_domains: set[str] = set()
        self._load()

    def _load_domains_file(self, path: Path, into: set[str]) -> None:
        if not path.exists():
            return
        with path.open("r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or ";" in line:
                    continue
                domain = _domain_of(line.split(",")[0].strip().strip('"'))
                if domain:
                    into.add(domain)

    def _load(self) -> None:
        raw = self.project_root / "data" / "datasets" / "urls" / "raw"
        self._load_domains_file(raw / "phishtank.csv", self.phishing_domains)
        self._load_domains_file(raw / "phishing_army_blocklist.txt", self.phishing_domains)
        tranco = raw / "tranco_top1m.csv"
        if tranco.exists():
            with tranco.open("r", encoding="utf-8", errors="replace") as f:
                for i, line in enumerate(f):
                    if i >= 200000:
                        break
                    parts = line.strip().split(",")
                    if len(parts) >= 2:
                        domain = _domain_of(parts[1])
                        if domain:
                            self.benign_domains.add(domain)

    def analyze(self, url_or_domain: str) -> ModuleResult:
        domain = _domain_of(url_or_domain)
        if not domain:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": "No domain could be extracted"},
                explanation="Local reputation could not determine a domain.",
                limitations=["Reputation lookup requires a valid domain."],
                error="Invalid domain",
            )
        if domain in self.phishing_domains or any(domain.endswith("." + d) or d.endswith("." + domain) for d in self.phishing_domains if len(d) > 4):
            return ModuleResult(
                module=self.MODULE_NAME,
                status="success",
                available=True,
                risk_score=92.0,
                confidence=82.0,
                indicators=[
                    Indicator(
                        name="domain_in_local_phishing_blocklist",
                        source=self.MODULE_NAME,
                        value=domain,
                        weight=92.0,
                        contribution=92.0,
                        explanation="The domain appears in a local phishing blocklist feed.",
                        direction="increase_risk",
                        caveat="Blocklists can contain stale or disputed entries; verify before blocking.",
                    )
                ],
                evidence={"domain": domain, "match": "phishing_blocklist"},
                explanation=f"Domain '{domain}' is present in the local phishing blocklist.",
                limitations=["Local blocklist coverage is limited to downloaded feeds."],
            )
        if domain in self.benign_domains:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="success",
                available=True,
                risk_score=6.0,
                confidence=72.0,
                indicators=[
                    Indicator(
                        name="domain_in_tranco_benign_list",
                        source=self.MODULE_NAME,
                        value=domain,
                        weight=0.0,
                        contribution=0.0,
                        explanation="The domain appears in the Tranco top-sites benign list.",
                        direction="decrease_risk",
                        caveat="Popularity does not guarantee safety; compromised popular domains exist.",
                    )
                ],
                evidence={"domain": domain, "match": "tranco_top_sites"},
                explanation=f"Domain '{domain}' is present in the Tranco top-sites list.",
                limitations=["Tranco presence is a weak benign signal only."],
            )
        return ModuleResult(
            module=self.MODULE_NAME,
            status="skipped",
            available=False,
            risk_score=None,
            confidence=None,
            evidence={"domain": domain, "match": "unknown"},
            explanation=f"Domain '{domain}' was not found in local reputation lists.",
            limitations=["Unknown domains are not evidence of safety or maliciousness."],
        )


class ThreatIntelligenceService:
    """Aggregate external threat-intel providers with local fallback."""

    MODULE_NAME = "threat_intelligence"

    def __init__(self, project_root: Path, timeout: float = 8.0) -> None:
        self.project_root = Path(project_root)
        self.timeout = timeout
        self.local = LocalReputationProvider(self.project_root)
        self.google_key = os.getenv("GOOGLE_SAFE_BROWSING_API_KEY", "")
        self.urlscan_key = os.getenv("URLSCAN_API_KEY", "")
        self.phishtank_key = os.getenv("PHISHTANK_API_KEY", "")

    def _google_safe_browsing(self, url: str) -> Optional[ModuleResult]:
        if not self.google_key:
            return None
        try:
            response = requests.post(
                f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={self.google_key}",
                json={"client": {"clientId": "phishguard-ai", "clientVersion": "1.0"}, "threatInfo": {"threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"], "platformTypes": ["ANY_PLATFORM"], "threatEntryTypes": ["URL"], "threatEntries": [{"url": url}]}},
                timeout=self.timeout,
            )
            if response.status_code != 200:
                return None
            data = response.json()
            matches = data.get("matches", [])
            if matches:
                return ModuleResult(
                    module=self.MODULE_NAME,
                    status="success",
                    available=True,
                    risk_score=95.0,
                    confidence=90.0,
                    indicators=[Indicator(name="google_safe_browsing_match", source=self.MODULE_NAME, value=matches[0].get("threatType"), weight=95.0, contribution=95.0, explanation="Google Safe Browsing reports a threat match for this URL.", direction="increase_risk")],
                    evidence={"provider": "google_safe_browsing", "matches": matches[:3]},
                    explanation="Google Safe Browsing flagged this URL.",
                    limitations=["Safe Browsing coverage depends on Google threat feeds."],
                )
            return ModuleResult(module=self.MODULE_NAME, status="success", available=True, risk_score=10.0, confidence=80.0, evidence={"provider": "google_safe_browsing", "matches": []}, explanation="Google Safe Browsing reported no threat match.", limitations=["No match does not prove the URL is safe."])
        except Exception:
            return None

    def _urlscan(self, url: str) -> Optional[ModuleResult]:
        if not self.urlscan_key:
            return None
        domain = _domain_of(url)
        if not domain:
            return None
        try:
            response = requests.get(
                "https://urlscan.io/api/v1/search/",
                params={"q": f"domain:{domain}", "size": 5},
                headers={"API-Key": self.urlscan_key},
                timeout=self.timeout,
            )
            if response.status_code != 200:
                return None
            results = response.json().get("results", [])
            malicious = [r for r in results if str(r.get("verdicts", {}).get("overall", {}).get("malicious", "")).lower() in {"true", "1"}]
            if malicious:
                return ModuleResult(module=self.MODULE_NAME, status="success", available=True, risk_score=90.0, confidence=85.0, indicators=[Indicator(name="urlscan_malicious_verdict", source=self.MODULE_NAME, value=len(malicious), weight=90.0, contribution=90.0, explanation="urlscan.io reports malicious verdicts for this domain.", direction="increase_risk")], evidence={"provider": "urlscan", "results": malicious[:3]}, explanation="urlscan.io reports malicious verdicts for this domain.", limitations=["urlscan verdicts are community/model based."])
            return ModuleResult(module=self.MODULE_NAME, status="success", available=True, risk_score=15.0, confidence=70.0, evidence={"provider": "urlscan", "results": results[:3]}, explanation="urlscan.io returned no malicious verdict for this domain.", limitations=["No malicious verdict does not prove safety."])
        except Exception:
            return None

    def analyze_url(self, url: str) -> tuple[ModuleResult, ModuleResult]:
        """Return (threat_intelligence, local_reputation) module results."""
        local_result = self.local.analyze(url)
        intel_result = self._google_safe_browsing(url) or self._urlscan(url)
        if intel_result is None:
            intel_result = ModuleResult(
                module=self.MODULE_NAME,
                status="partial",
                available=True,
                risk_score=local_result.risk_score,
                confidence=min(local_result.confidence or 0.0, 65.0),
                indicators=list(local_result.indicators),
                evidence={"provider": "local_fallback", "domain": _domain_of(url)},
                explanation="External threat-intelligence providers are not configured; local reputation fallback was used.",
                limitations=["External APIs require keys; local fallback has limited coverage."],
            )
        return intel_result, local_result
