"""Multimedia analysis engines: OCR, QR, image/logo similarity, and video frames."""

from __future__ import annotations

import io
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

import cv2
import numpy as np
from PIL import Image

from app.engines.contracts import Indicator, ModuleResult
from app.engines.url_feature_extractor import URLFeatureExtractor

URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>'\")\]]+", re.IGNORECASE)


def _load_image(image_bytes: bytes) -> Optional[np.ndarray]:
    try:
        arr = np.frombuffer(image_bytes, dtype=np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        return img
    except Exception:
        return None


def _pil_image(image_bytes: bytes) -> Optional[Image.Image]:
    try:
        return Image.open(io.BytesIO(image_bytes)).convert("RGB")
    except Exception:
        return None


class OCRAnalyzer:
    MODULE_NAME = "ocr_keywords"

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        config = config or {}
        ocr_cfg = config.get("models", {}).get("ocr", {})
        self.tesseract_path = ocr_cfg.get("tesseract_path")
        self.language = ocr_cfg.get("language", "eng")
        self.psm = ocr_cfg.get("config", "--psm 6")
        self.keywords = [str(k).lower() for k in ocr_cfg.get("phishing_keywords", [])]
        self._available: Optional[bool] = None
        self._error: Optional[str] = None
        self._configure_tesseract()

    def _configure_tesseract(self) -> None:
        try:
            import pytesseract

            if self.tesseract_path and Path(self.tesseract_path).exists():
                pytesseract.pytesseract.tesseract_cmd = self.tesseract_path
            pytesseract.get_tesseract_version()
            self._available = True
        except Exception as exc:
            self._available = False
            self._error = str(exc)

    def analyze(self, image_bytes: bytes) -> ModuleResult:
        if not self._available:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="unavailable",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": self._error or "Tesseract OCR is not installed"},
                explanation="OCR is unavailable because the Tesseract binary was not found.",
                limitations=["Screenshot text analysis requires Tesseract-OCR to be installed."],
                error=self._error or "Tesseract OCR is not installed",
            )
        img = _load_image(image_bytes)
        if img is None:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": "Image could not be decoded"},
                explanation="The uploaded image could not be decoded for OCR.",
                limitations=["OCR could not run on this file."],
                error="Image decode failed",
            )
        try:
            import pytesseract

            pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
            text = pytesseract.image_to_string(pil, lang=self.language, config=self.psm)
        except Exception as exc:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": str(exc)},
                explanation="OCR failed while reading image text.",
                limitations=["OCR extraction failed for this image."],
                error=str(exc),
            )

        lowered = text.lower()
        matched = [kw for kw in self.keywords if kw and kw in lowered]
        urls = sorted(set(u.rstrip(".,;:!?)") for u in URL_RE.findall(text)))
        risk = min(85.0, len(matched) * 12.0 + min(len(urls), 3) * 8.0 + (15.0 if any(k in lowered for k in ("password", "credential", "ssn", "card number")) else 0.0))
        indicators = []
        if matched:
            indicators.append(
                Indicator(
                    name="ocr_phishing_keywords",
                    source=self.MODULE_NAME,
                    value=matched,
                    weight=risk,
                    contribution=risk,
                    explanation="OCR detected phishing-related keywords in the image text.",
                    direction="increase_risk",
                    caveat="Keywords in images can appear in legitimate security warnings.",
                )
            )
        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=risk,
            confidence=70.0 if text.strip() else 45.0,
            indicators=indicators,
            evidence={"text": text[:5000], "urls": urls, "matched_keywords": matched},
            explanation=(
                f"OCR extracted {len(text)} characters and found {len(matched)} suspicious keyword(s)."
                if text.strip()
                else "OCR ran successfully but found little or no readable text."
            ),
            limitations=["OCR accuracy depends on image quality and fonts."],
        )


class QRCodeAnalyzer:
    MODULE_NAME = "qr_embedded_url"

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.extractor = URLFeatureExtractor.from_config(config)

    def analyze(self, image_bytes: bytes) -> ModuleResult:
        img = _load_image(image_bytes)
        if img is None:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": "Image could not be decoded"},
                explanation="The uploaded image could not be decoded for QR analysis.",
                limitations=["QR detection requires a decodable image."],
                error="Image decode failed",
            )
        detector = cv2.QRCodeDetector()
        payload = ""
        try:
            data, points, _ = detector.detectAndDecode(img)
            if data:
                payload = data
        except Exception:
            payload = ""
        if not payload:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="success",
                available=True,
                risk_score=0.0,
                confidence=60.0,
                evidence={"qr_found": False},
                explanation="No QR code was detected in the image.",
                limitations=["QR detection is heuristic and may miss damaged or stylized codes."],
            )

        extracted_urls = [u.rstrip(".,;:!?)") for u in URL_RE.findall(payload)]
        primary_url = extracted_urls[0] if extracted_urls else ""
        url_risk = 0.0
        if primary_url:
            url_result = self.extractor.extract(primary_url)
            if url_result.available and url_result.risk_score is not None:
                url_risk = float(url_result.risk_score)
        risk = max(url_risk, 35.0 if primary_url else 10.0)
        indicators = []
        if primary_url:
            indicators.append(
                Indicator(
                    name="qr_embedded_url",
                    source=self.MODULE_NAME,
                    value=primary_url,
                    weight=risk,
                    contribution=risk,
                    explanation="The QR code embeds a URL that should be analyzed before opening.",
                    direction="increase_risk" if url_risk > 30 else "neutral",
                    caveat="QR codes are commonly used legitimately; inspect the destination before scanning.",
                )
            )
        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=min(90.0, risk),
            confidence=75.0,
            indicators=indicators,
            evidence={"qr_found": True, "payload": payload[:2000], "urls": extracted_urls},
            explanation=f"QR code detected with payload type: {'URL' if primary_url else 'text/data'}.",
            limitations=["Only the decoded payload is analyzed; the destination is not fetched."],
        )


class LogoSimilarityAnalyzer:
    MODULE_NAME = "logo_suspicion"

    def __init__(self, config: Optional[Dict[str, Any]] = None, reference_dir: str = "data/datasets/logos/raw") -> None:
        self.config = config or {}
        self.reference_dir = Path(reference_dir)
        self.clip_cfg = self.config.get("models", {}).get("clip", {})
        self._clip = None
        self._clip_error: Optional[str] = None

    def _load_clip(self):
        if self._clip is not None or self._clip_error:
            return self._clip
        try:
            import clip  # type: ignore

            device = "cuda" if self.clip_cfg.get("device") == "cuda" else "cpu"
            model, preprocess = clip.load(self.clip_cfg.get("model_name", "ViT-B/32"), device=device)
            self._clip = (model, preprocess, device)
        except Exception as exc:
            self._clip_error = str(exc)
        return self._clip

    def _reference_images(self, limit: int = 24) -> List[Path]:
        if not self.reference_dir.exists():
            return []
        exts = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
        files = [p for p in self.reference_dir.iterdir() if p.suffix.lower() in exts]
        return files[:limit]

    def analyze(self, image_bytes: bytes, reference_bytes: Optional[bytes] = None) -> ModuleResult:
        pil = _pil_image(image_bytes)
        if pil is None:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": "Image could not be decoded"},
                explanation="The uploaded logo/image could not be decoded.",
                limitations=["Logo analysis requires a decodable image."],
                error="Image decode failed",
            )

        clip_bundle = self._load_clip()
        if clip_bundle is not None:
            return self._analyze_clip(pil, clip_bundle)

        refs = self._reference_images()
        if reference_bytes is not None:
            ref_pil = _pil_image(reference_bytes)
            if ref_pil is not None:
                refs = [ref_pil]
        if not refs and reference_bytes is None:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="unavailable",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": self._clip_error or "No reference logos or CLIP model available"},
                explanation="Logo similarity analysis is unavailable: CLIP is not installed and no reference logos exist.",
                limitations=[
                    "Install the OpenAI CLIP package or provide reference logos for similarity scoring.",
                    "Without references, logo similarity cannot be measured reliably.",
                ],
                error=self._clip_error or "No reference logos available",
            )

        similarities = []
        for ref in refs:
            try:
                if isinstance(ref, Path):
                    ref_pil = Image.open(ref).convert("RGB")
                else:
                    ref_pil = ref
                sim = self._hash_similarity(pil, ref_pil)
                similarities.append(round(sim, 4))
            except Exception:
                continue
        if not similarities:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": "No comparable reference images"},
                explanation="Logo similarity could not be computed.",
                limitations=["Reference image comparison failed."],
                error="Reference comparison failed",
            )
        max_sim = max(similarities)
        risk = max(0.0, min(80.0, (max_sim - 0.55) * 120.0))
        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=risk,
            confidence=55.0,
            indicators=[
                Indicator(
                    name="logo_similarity",
                    source=self.MODULE_NAME,
                    value=max_sim,
                    weight=risk,
                    contribution=risk,
                    explanation="The uploaded image is visually similar to a reference logo; similarity alone is not proof of impersonation.",
                    direction="increase_risk" if risk > 30 else "neutral",
                    caveat="Perceptual similarity is a weak signal without brand/context verification.",
                )
            ],
            evidence={"similarities": similarities, "method": "perceptual_hash_fallback"},
            explanation=f"Highest reference similarity is {max_sim:.3f} using the fallback image-hash method.",
            limitations=["CLIP was unavailable; similarity used a lightweight perceptual-hash fallback."],
        )

    def _analyze_clip(self, pil: Image.Image, bundle) -> ModuleResult:
        model, preprocess, device = bundle
        import torch

        prompts = self.clip_cfg.get("text_prompts", ["a legitimate company logo", "a fake logo", "a phishing website screenshot"])
        try:
            image_input = preprocess(pil).unsqueeze(0).to(device)
            text_inputs = torch.cat([preprocess(prompt).unsqueeze(0).to(device) for prompt in prompts])
            with torch.no_grad():
                image_features = model.encode_image(image_input)
                text_features = model.encode_text(text_inputs)
                image_features /= image_features.norm(dim=-1, keepdim=True)
                text_features /= text_features.norm(dim=-1, keepdim=True)
                logits = (100.0 * image_features @ text_features.T).softmax(dim=-1)[0].tolist()
        except Exception as exc:
            return ModuleResult(
                module=self.MODULE_NAME,
                status="failed",
                available=False,
                risk_score=None,
                confidence=None,
                evidence={"error": str(exc)},
                explanation="CLIP logo analysis failed.",
                limitations=["CLIP inference failed for this image."],
                error=str(exc),
            )
        suspicious_idx = [i for i, p in enumerate(prompts) if any(w in p.lower() for w in ("fake", "phishing", "suspicious", "fraudulent"))]
        suspicious_prob = sum(float(logits[i]) for i in suspicious_idx) if suspicious_idx else 0.0
        risk = min(90.0, suspicious_prob * 100.0)
        return ModuleResult(
            module=self.MODULE_NAME,
            status="success",
            available=True,
            risk_score=risk,
            confidence=65.0,
            indicators=[
                Indicator(
                    name="clip_suspicious_prompt_probability",
                    source=self.MODULE_NAME,
                    value=round(suspicious_prob, 4),
                    weight=risk,
                    contribution=risk,
                    explanation="CLIP assigns probability to suspicious/fake/phishing visual prompts.",
                    direction="increase_risk" if risk > 30 else "neutral",
                    caveat="CLIP prompt probabilities are semantic similarities, not verified brand impersonation.",
                )
            ],
            evidence={"prompt_probabilities": {p: round(float(logits[i]), 4) for i, p in enumerate(prompts)}},
            explanation=f"CLIP suspicious-prompt probability is {suspicious_prob:.3f}.",
            limitations=["CLIP measures visual-text similarity and should be combined with other evidence."],
        )

    @staticmethod
    def _hash_similarity(a: Image.Image, b: Image.Image, hash_size: int = 16) -> float:
        def ahash(img: Image.Image) -> int:
            img = img.convert("L").resize((hash_size, hash_size))
            pixels = np.array(img)
            return int(sum(1 << i for i, v in enumerate(pixels.flatten()) if v > pixels.mean()))

        def dhash(img: Image.Image) -> int:
            img = img.convert("L").resize((hash_size + 1, hash_size))
            pixels = np.array(img)
            diff = pixels[:, 1:] > pixels[:, :-1]
            return int(sum(1 << i for i, v in enumerate(diff.flatten()) if v))

        def hamming(x: int, y: int) -> int:
            return bin(x ^ y).count("1")

        bits = hash_size * hash_size
        sim_a = 1.0 - hamming(ahash(a), ahash(b)) / bits
        sim_d = 1.0 - hamming(dhash(a), dhash(b)) / bits
        return (sim_a + sim_d) / 2.0


class VideoAnalyzer:
    MODULE_NAME = "video_analysis"

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        video_cfg = self.config.get("models", {}).get("video", {})
        self.frame_rate = float(video_cfg.get("frame_extraction_rate", 1.0))
        self.max_frames = int(video_cfg.get("max_frames", 300))
        self.max_ocr_frames = 12
        self.ocr = OCRAnalyzer(self.config)
        self.qr = QRCodeAnalyzer(self.config)
        self.extractor = URLFeatureExtractor.from_config(self.config)

    def analyze(self, video_bytes: bytes, filename: str = "video") -> ModuleResult:
        suffix = Path(filename).suffix.lower() or ".mp4"
        tmp_path = Path("data/uploads") / f"video_{abs(hash(filename))}{suffix}"
        tmp_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_bytes(video_bytes)
        try:
            cap = cv2.VideoCapture(str(tmp_path))
            if not cap.isOpened():
                return ModuleResult(
                    module=self.MODULE_NAME,
                    status="failed",
                    available=False,
                    risk_score=None,
                    confidence=None,
                    evidence={"error": "Video could not be opened"},
                    explanation="The uploaded video could not be decoded.",
                    limitations=["Video analysis requires a supported container/codec."],
                    error="cv2.VideoCapture failed",
                )
            fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
            duration = total_frames / fps if fps else 0.0
            interval = max(1, int(round(fps / max(self.frame_rate, 0.1))))
            max_sample = min(self.max_frames, total_frames if total_frames else self.max_frames)
            sampled = list(range(0, max_sample, interval))[: self.max_frames]

            best = {"risk": 0.0, "frame": -1, "urls": [], "text": "", "qr_payload": ""}
            all_urls: List[str] = []
            ocr_done = 0
            for idx, frame_no in enumerate(sampled):
                cap.set(cv2.CAP_PROP_POS_FRAMES, frame_no)
                ok, frame = cap.read()
                if not ok:
                    continue
                _, buf = cv2.imencode(".jpg", frame)
                frame_bytes = buf.tobytes()
                frame_risk = 0.0
                urls_here: List[str] = []
                qr_payload = ""
                if ocr_done < self.max_ocr_frames:
                    ocr_res = self.ocr.analyze(frame_bytes)
                    ocr_done += 1
                    if ocr_res.available and ocr_res.risk_score is not None:
                        frame_risk += float(ocr_res.risk_score) * 0.6
                        urls_here.extend((ocr_res.evidence or {}).get("urls", []))
                qr_res = self.qr.analyze(frame_bytes)
                if qr_res.available and qr_res.evidence.get("qr_found"):
                    qr_payload = str(qr_res.evidence.get("payload", ""))[:500]
                    frame_risk += float(qr_res.risk_score or 0.0) * 0.8
                    urls_here.extend((qr_res.evidence or {}).get("urls", []))
                for url in urls_here:
                    ures = self.extractor.extract(url)
                    if ures.available and ures.risk_score is not None:
                        frame_risk += float(ures.risk_score) * 0.5
                all_urls.extend(urls_here)
                if frame_risk > best["risk"]:
                    best = {"risk": frame_risk, "frame": frame_no, "urls": urls_here, "text": "", "qr_payload": qr_payload}
            cap.release()

            unique_urls = sorted(set(u for u in all_urls if u))[:20]
            risk = min(95.0, best["risk"])
            return ModuleResult(
                module=self.MODULE_NAME,
                status="success",
                available=True,
                risk_score=risk,
                confidence=65.0 if sampled else 40.0,
                indicators=[
                    Indicator(
                        name="video_highest_risk_frame",
                        source=self.MODULE_NAME,
                        value=best["frame"],
                        weight=risk,
                        contribution=risk,
                        explanation="Video frames were sampled and the highest-risk frame determined the video signal.",
                        direction="increase_risk" if risk > 40 else "neutral",
                        caveat="Frame sampling may miss brief phishing overlays between sampled frames.",
                    )
                ] if sampled else [],
                evidence={
                    "duration_seconds": round(duration, 2),
                    "total_frames": total_frames,
                    "frames_sampled": len(sampled),
                    "highest_risk_frame": best["frame"],
                    "highest_risk_score": round(best["risk"], 2),
                    "extracted_urls": unique_urls,
                    "highest_risk_qr_payload": best["qr_payload"],
                },
                explanation=f"Analyzed {len(sampled)} sampled frame(s); highest frame risk {best['risk']:.1f}.",
                limitations=[
                    "Video analysis samples frames and may not inspect every frame.",
                    "OCR/QR inside video depends on frame clarity.",
                ],
            )
        finally:
            try:
                tmp_path.unlink(missing_ok=True)
            except Exception:
                pass
