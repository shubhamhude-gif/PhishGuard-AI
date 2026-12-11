"""Deterministic URL feature extraction for PhishGuard AI.

The extractor converts a URL into explainable lexical features. It never
visits, fetches, executes, or renders the submitted URL.
"""

import ipaddress
import math
from typing import Any, Dict, List, Optional
from urllib.parse import parse_qsl, urlsplit

from app.engines.contracts import Indicator, ModuleResult


class URLFeatureExtractor:
    """Extract explainable lexical features from a URL.

    The resulting ``risk_score`` is intentionally capped below the malicious
    threshold because lexical features alone are weak evidence. Stronger
    conclusions should come from the unified scoring engine after combining
    model, intelligence, and other module signals.
    """

    MODULE_NAME = "url_feature_extractor"
    MAX_LEXICAL_RISK_SCORE = 65.0
    BASE_CONFIDENCE = 75.0

    DEFAULT_PHISHING_KEYWORDS = [
        "login",
        "verify",
        "secure",
        "account",
        "update",
        "confirm",
        "banking",
        "signin",
        "credential",
        "wallet",
        "billing",
        "support",
        "recover",
        "unlock",
        "authenticate",
    ]

    DEFAULT_SUSPICIOUS_TLDS = {
        "bid",
        "cam",
        "click",
        "club",
        "country",
        "cricket",
        "date",
        "download",
        "faith",
        "gq",
        "icu",
        "kim",
        "link",
        "loan",
        "ml",
        "monster",
        "online",
        "quest",
        "racing",
        "rest",
        "review",
        "science",
        "site",
        "stream",
        "tk",
        "top",
        "vip",
        "webcam",
        "win",
        "work",
        "xyz",
        "zip",
    }

    DEFAULT_URL_SHORTENERS = {
        "bit.ly",
        "goo.gl",
        "is.gd",
        "ow.ly",
        "t.co",
        "tinyurl.com",
    }

    SPECIAL_CHARACTERS = set("-_@?&=%#~+;:")

    def __init__(
        self,
        suspicious_length: int = 75,
        max_subdomains: int = 3,
        phishing_keywords: Optional[List[str]] = None,
        suspicious_tlds: Optional[set] = None,
        url_shorteners: Optional[set] = None,
    ) -> None:
        """Initialize the extractor with configurable thresholds.

        Args:
            suspicious_length: URL length above which a feature penalty applies.
            max_subdomains: Subdomain count above which a feature penalty applies.
            phishing_keywords: Keywords that increase lexical risk.
            suspicious_tlds: Top-level domains treated as higher risk.
            url_shorteners: Domains treated as URL shorteners.
        """
        self.suspicious_length = suspicious_length
        self.max_subdomains = max_subdomains
        self.phishing_keywords = list(
            phishing_keywords or self.DEFAULT_PHISHING_KEYWORDS
        )
        self.suspicious_tlds = set(suspicious_tlds or self.DEFAULT_SUSPICIOUS_TLDS)
        self.url_shorteners = set(url_shorteners or self.DEFAULT_URL_SHORTENERS)

    @classmethod
    def from_config(cls, config: Optional[Dict[str, Any]] = None) -> "URLFeatureExtractor":
        """Build an extractor from the ``url_features`` configuration section."""
        config = config or {}
        url_config = config.get("url_features", config)
        return cls(
            suspicious_length=int(url_config.get("suspicious_length", 75)),
            max_subdomains=int(url_config.get("max_subdomains", 3)),
            phishing_keywords=url_config.get("phishing_keywords"),
            suspicious_tlds=set(url_config.get("suspicious_tlds", []))
            if url_config.get("suspicious_tlds")
            else None,
            url_shorteners=set(url_config.get("url_shorteners", []))
            if url_config.get("url_shorteners")
            else None,
        )

    def extract(self, url: str) -> ModuleResult:
        """Extract features and return a standardized module result.

        Args:
            url: URL string to analyze. The URL is parsed locally only.

        Returns:
            ModuleResult containing features, indicators, risk score,
            confidence, explanation, and limitations.
        """
        if not isinstance(url, str) or not url.strip():
            return self._failure("URL input is empty or not a string.")

        cleaned_url = url.strip()
        try:
            parsed = urlsplit(cleaned_url)
            port = parsed.port  # Force port validation before feature extraction.
            hostname = parsed.hostname
        except ValueError as exc:
            return self._failure(f"URL could not be parsed safely: {exc}")

        if not parsed.scheme or not parsed.netloc:
            return self._failure("URL must include a scheme and host, such as https://example.com.")

        if hostname is None:
            return self._failure("URL does not contain a valid hostname.")

        hostname = hostname.lower()
        features = self._extract_features(cleaned_url, parsed, hostname, port)
        indicators = self._build_indicators(features)
        raw_risk = sum(indicator.contribution for indicator in indicators)
        risk_score = min(self.MAX_LEXICAL_RISK_SCORE, raw_risk)
        feature_explanations = self._feature_explanations(features)

        if risk_score == 0:
            explanation = (
                "No significant lexical URL risk indicators were detected. "
                "This does not prove the URL is safe."
            )
        else:
            explanation = (
                f"Lexical analysis found {len(indicators)} risk indicator(s) with "
                f"an uncapped heuristic total of {raw_risk:.1f}. The module risk "
                f"score is capped at {self.MAX_LEXICAL_RISK_SCORE:.0f} because URL "
                "structure alone is not definitive evidence of phishing."
            )

        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=risk_score,
            confidence=self.BASE_CONFIDENCE,
            indicators=indicators,
            evidence={
                "features": features,
                "feature_explanations": feature_explanations,
            },
            explanation=explanation,
            limitations=[
                "Lexical URL features are heuristics, not proof of phishing.",
                "This module does not visit the URL or inspect remote content.",
                "The module risk score is capped to avoid overconfident classification from URL structure alone.",
            ],
        )

    def _failure(self, message: str) -> ModuleResult:
        """Return a standardized failure result."""
        return ModuleResult(
            module=self.MODULE_NAME,
            status="failed",
            available=False,
            risk_score=None,
            confidence=None,
            indicators=[],
            evidence={"error": message},
            explanation=message,
            limitations=["URL feature extraction could not be completed."],
            error=message,
        )

    def _extract_features(
        self,
        url: str,
        parsed: Any,
        hostname: str,
        port: Optional[int],
    ) -> Dict[str, Any]:
        """Extract the feature dictionary for a parsed URL."""
        scheme = (parsed.scheme or "").lower()
        is_ip = self._is_ip_address(hostname)
        tld = self._extract_tld(hostname, is_ip)
        matched_keywords = self._find_keywords(url)
        matched_shortener = self._find_shortener(hostname)
        digit_count = sum(1 for char in url if char.isdigit())
        url_length = len(url)
        domain_entropy = self._shannon_entropy(hostname)
        query_param_count = len(parse_qsl(parsed.query, keep_blank_values=True))
        percent_encoded_count = url.count("%")

        return {
            "url_length": url_length,
            "domain_length": len(hostname),
            "subdomain_count": self._count_subdomains(hostname, is_ip),
            "has_ip": is_ip,
            "ip_version": self._ip_version(hostname),
            "scheme": scheme or "none",
            "has_https": scheme == "https",
            "has_http": scheme == "http",
            "has_port": port is not None,
            "port": port,
            "special_char_count": sum(1 for char in url if char in self.SPECIAL_CHARACTERS),
            "digit_count": digit_count,
            "digit_ratio": round(digit_count / url_length, 4) if url_length else 0.0,
            "has_shortener": matched_shortener is not None,
            "shortener_domain": matched_shortener,
            "phishing_keywords": matched_keywords,
            "phishing_keyword_count": len(matched_keywords),
            "suspicious_tld": tld in self.suspicious_tlds,
            "tld": tld,
            "domain_entropy": round(domain_entropy, 4),
            "has_at_symbol": "@" in parsed.netloc,
            "credential_in_url": bool(parsed.username or parsed.password),
            "punycode": "xn--" in hostname,
            "percent_encoded_count": percent_encoded_count,
            "query_param_count": query_param_count,
            "path_depth": parsed.path.count("/") if parsed.path else 0,
        }

    def _build_indicators(self, features: Dict[str, Any]) -> List[Indicator]:
        """Convert risky feature values into explainable indicators."""
        indicators: List[Indicator] = []

        def add(name: str, value: Any, points: float, explanation: str, caveat: str = "") -> None:
            if points <= 0:
                return
            indicators.append(
                Indicator(
                    name=name,
                    source=self.MODULE_NAME,
                    value=value,
                    weight=points,
                    contribution=points,
                    explanation=explanation,
                    direction="increase_risk",
                    caveat=caveat,
                )
            )

        if features["has_ip"]:
            add(
                "ip_address_in_url",
                features["ip_version"],
                20.0,
                "The URL uses an IP address instead of a recognizable domain name, which is uncommon for legitimate services.",
                "Some legitimate services use IPs, but this is still a risk indicator.",
            )

        if features["credential_in_url"]:
            add(
                "credentials_in_url",
                True,
                15.0,
                "The URL appears to contain embedded credentials or user information.",
                "Embedded credentials are sensitive and are a common phishing lure.",
            )
        elif features["has_at_symbol"]:
            add(
                "at_symbol_in_url",
                True,
                8.0,
                "The URL contains an '@' symbol, which can be used to disguise the real destination.",
                "An '@' symbol is not always malicious, but it deserves review.",
            )

        if features["suspicious_tld"]:
            add(
                "suspicious_tld",
                features["tld"],
                15.0,
                f"The URL uses the top-level domain '.{features['tld']}', which is disproportionately associated with abusive registrations.",
                "TLD alone is not proof of phishing.",
            )

        if features["has_shortener"]:
            add(
                "url_shortener",
                features["shortener_domain"],
                12.0,
                "The URL uses a known shortener domain, which can hide the final destination.",
                "Shorteners are also used legitimately; the destination must be reviewed carefully.",
            )

        if features["phishing_keyword_count"]:
            points = min(15.0, features["phishing_keyword_count"] * 5.0)
            add(
                "phishing_keywords",
                features["phishing_keywords"],
                points,
                "The URL contains keywords commonly associated with phishing or credential theft.",
                "Keywords are weak indicators and require corroborating evidence.",
            )

        if features["url_length"] > self.suspicious_length:
            excess = features["url_length"] - self.suspicious_length
            points = min(15.0, 5.0 + excess / 25.0)
            add(
                "excessive_url_length",
                features["url_length"],
                points,
                f"The URL is {features['url_length']} characters long, exceeding the configured threshold of {self.suspicious_length}.",
                "Long URLs are common in legitimate tracking links and are not definitive.",
            )

        if features["subdomain_count"] > self.max_subdomains:
            excess = features["subdomain_count"] - self.max_subdomains
            points = min(16.0, 6.0 + excess * 2.0)
            add(
                "excessive_subdomains",
                features["subdomain_count"],
                points,
                f"The hostname has {features['subdomain_count']} subdomain levels, above the configured threshold of {self.max_subdomains}.",
                "Deep subdomains can be legitimate, but may also be used to imitate trusted domains.",
            )

        if features["special_char_count"] > 8:
            points = min(12.0, (features["special_char_count"] - 8) * 2.0)
            add(
                "excessive_special_characters",
                features["special_char_count"],
                points,
                "The URL contains an unusually high number of special characters.",
                "Special characters are common in valid URLs and tracking parameters.",
            )

        if features["digit_ratio"] > 0.5:
            add(
                "high_digit_ratio",
                features["digit_ratio"],
                10.0,
                "More than half of the URL characters are digits, which can indicate generated or obfuscated domains.",
                "Numeric domains can be legitimate.",
            )
        elif features["digit_ratio"] > 0.3:
            add(
                "elevated_digit_ratio",
                features["digit_ratio"],
                6.0,
                "The URL has an elevated proportion of digits.",
                "Numeric content alone is weak evidence.",
            )

        if features["has_port"] and features["port"] not in (80, 443):
            add(
                "non_standard_port",
                features["port"],
                8.0,
                f"The URL uses non-standard port {features['port']}.",
                "Non-standard ports are used by legitimate services but are less common for public websites.",
            )

        if features["scheme"] == "http":
            add(
                "insecure_http_scheme",
                "http",
                5.0,
                "The URL uses HTTP rather than HTTPS.",
                "HTTP is common but weaker for credential and payment contexts.",
            )
        elif features["scheme"] not in ("http", "https"):
            add(
                "unsupported_or_unusual_scheme",
                features["scheme"],
                15.0,
                f"The URL uses scheme '{features['scheme']}', which is outside the expected web scanning scope.",
                "Non-HTTP schemes may be legitimate but require separate handling.",
            )

        if features["punycode"]:
            add(
                "punycode_domain",
                True,
                12.0,
                "The hostname contains Punycode, which can be used for homoglyph or internationalized-domain deception.",
                "Punycode is required for many legitimate international domains.",
            )

        if features["percent_encoded_count"] > 10:
            add(
                "excessive_percent_encoding",
                features["percent_encoded_count"],
                6.0,
                "The URL contains many percent-encoded characters, which can obscure the destination.",
                "Encoding is common in valid URLs and may be benign.",
            )

        if features["query_param_count"] > 8:
            add(
                "excessive_query_parameters",
                features["query_param_count"],
                4.0,
                "The URL contains an unusually large number of query parameters.",
                "Tracking-heavy legitimate sites may have many parameters.",
            )

        if features["domain_entropy"] > 4.5:
            add(
                "high_domain_entropy",
                features["domain_entropy"],
                10.0,
                "The domain has high character entropy, which can indicate random or algorithmically generated names.",
                "Some legitimate domains also have high entropy.",
            )
        elif features["domain_entropy"] > 4.0:
            add(
                "elevated_domain_entropy",
                features["domain_entropy"],
                6.0,
                "The domain has elevated character entropy.",
                "Entropy is a weak heuristic and should be combined with other evidence.",
            )

        if features["path_depth"] > 5:
            add(
                "deep_url_path",
                features["path_depth"],
                3.0,
                "The URL path is unusually deep.",
                "Deep paths are common in legitimate sites.",
            )

        if features["has_https"]:
            indicators.append(
                Indicator(
                    name="uses_https",
                    source=self.MODULE_NAME,
                    value=True,
                    weight=0.0,
                    contribution=0.0,
                    explanation="The URL uses HTTPS, which provides transport encryption but does not prove legitimacy.",
                    direction="decrease_risk",
                    caveat="HTTPS alone is not a safety guarantee.",
                )
            )

        return indicators

    def _feature_explanations(self, features: Dict[str, Any]) -> Dict[str, str]:
        """Return a plain-language explanation for every extracted feature."""
        keyword_text = ", ".join(features["phishing_keywords"]) or "none"
        return {
            "url_length": f"The complete URL is {features['url_length']} characters long.",
            "domain_length": f"The hostname is {features['domain_length']} characters long.",
            "subdomain_count": f"The hostname has {features['subdomain_count']} detected subdomain level(s).",
            "has_ip": "The hostname is an IP address." if features["has_ip"] else "The hostname is not an IP address.",
            "ip_version": f"IP version detected: {features['ip_version']}." if features["ip_version"] else "No IP version detected.",
            "scheme": f"URL scheme is '{features['scheme']}'.",
            "has_https": "The URL uses HTTPS." if features["has_https"] else "The URL does not use HTTPS.",
            "has_http": "The URL uses HTTP." if features["has_http"] else "The URL does not use HTTP.",
            "has_port": "The URL explicitly specifies a port." if features["has_port"] else "The URL does not explicitly specify a port.",
            "port": f"Explicit port is {features['port']}." if features["port"] is not None else "No explicit port was found.",
            "special_char_count": f"{features['special_char_count']} special character(s) were counted in the URL.",
            "digit_count": f"{features['digit_count']} digit(s) were counted in the URL.",
            "digit_ratio": f"{features['digit_ratio']:.2%} of URL characters are digits.",
            "has_shortener": "The hostname matches a known URL-shortener domain." if features["has_shortener"] else "The hostname does not match a known URL-shortener domain.",
            "shortener_domain": f"Matched shortener domain: {features['shortener_domain']}." if features["shortener_domain"] else "No shortener domain matched.",
            "phishing_keywords": f"Matched keywords: {keyword_text}.",
            "phishing_keyword_count": f"{features['phishing_keyword_count']} phishing-related keyword(s) matched.",
            "suspicious_tld": "The top-level domain is in the configured suspicious-TLD set." if features["suspicious_tld"] else "The top-level domain is not in the configured suspicious-TLD set.",
            "tld": f"Detected top-level domain: {features['tld'] or 'none'}.",
            "domain_entropy": f"Hostname Shannon entropy is {features['domain_entropy']}.",
            "has_at_symbol": "The URL authority contains an '@' symbol." if features["has_at_symbol"] else "The URL authority does not contain an '@' symbol.",
            "credential_in_url": "The URL appears to contain embedded credentials." if features["credential_in_url"] else "No embedded credentials were detected in the URL authority.",
            "punycode": "The hostname contains Punycode." if features["punycode"] else "The hostname does not contain Punycode.",
            "percent_encoded_count": f"{features['percent_encoded_count']} percent-encoded sequence marker(s) were counted.",
            "query_param_count": f"{features['query_param_count']} query parameter(s) were detected.",
            "path_depth": f"The URL path depth is {features['path_depth']}.",
        }

    def _find_keywords(self, url: str) -> List[str]:
        """Return configured phishing keywords found in the URL."""
        url_lower = url.lower()
        matched = []
        for keyword in self.phishing_keywords:
            normalized = keyword.lower().strip()
            if normalized and normalized in url_lower:
                matched.append(normalized)
        return matched

    def _find_shortener(self, hostname: str) -> Optional[str]:
        """Return the matched shortener domain, if any."""
        for shortener in self.url_shorteners:
            if hostname == shortener or hostname.endswith(f".{shortener}"):
                return shortener
        return None

    def _count_subdomains(self, hostname: str, is_ip: bool) -> int:
        """Estimate subdomain depth from hostname labels."""
        if is_ip or not hostname or "." not in hostname:
            return 0
        labels = [label for label in hostname.split(".") if label]
        return max(0, len(labels) - 2)

    def _extract_tld(self, hostname: str, is_ip: bool) -> Optional[str]:
        """Return the last hostname label as a simple TLD estimate."""
        if is_ip or not hostname or "." not in hostname:
            return None
        return hostname.rsplit(".", 1)[-1]

    def _is_ip_address(self, hostname: str) -> bool:
        """Return True when the hostname is an IPv4 or IPv6 address."""
        try:
            ipaddress.ip_address(hostname.strip("[]"))
            return True
        except ValueError:
            return False

    def _ip_version(self, hostname: str) -> Optional[int]:
        """Return 4 or 6 when the hostname is an IP address."""
        try:
            return ipaddress.ip_address(hostname.strip("[]")).version
        except ValueError:
            return None

    @staticmethod
    def _shannon_entropy(value: str) -> float:
        """Calculate Shannon entropy for a string."""
        if not value:
            return 0.0
        length = len(value)
        counts = {char: value.count(char) for char in set(value)}
        return -sum((count / length) * math.log2(count / length) for count in counts.values())
