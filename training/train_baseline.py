#!/usr/bin/env python3
"""Train a lightweight baseline URL classifier for PhishGuard AI.

Uses the enhanced URL dataset and deterministic lexical features from
URLFeatureExtractor. Saves the best model and honest metrics JSON.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.engines.url_feature_extractor import URLFeatureExtractor  # noqa: E402

DATA_DIR = PROJECT_ROOT / "data" / "datasets" / "urls" / "processed_enhanced"
MODEL_DIR = PROJECT_ROOT / "models" / "baseline"

NUMERIC_FEATURES = [
    "url_length",
    "domain_length",
    "subdomain_count",
    "has_ip",
    "has_https",
    "has_http",
    "has_port",
    "special_char_count",
    "digit_count",
    "digit_ratio",
    "has_shortener",
    "phishing_keyword_count",
    "suspicious_tld",
    "domain_entropy",
    "has_at_symbol",
    "credential_in_url",
    "punycode",
    "percent_encoded_count",
    "query_param_count",
    "path_depth",
]


def load_split(path: Path) -> tuple[list[str], list[int]]:
    urls: list[str] = []
    labels: list[int] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            urls.append(row["url"])
            labels.append(int(row["label"]))
    return urls, labels


def feature_vector(url: str, extractor: URLFeatureExtractor) -> list[float]:
    result = extractor.extract(url)
    features = result.evidence.get("features", {}) if result.available else {}
    vector = []
    for name in NUMERIC_FEATURES:
        value = features.get(name, 0)
        if isinstance(value, bool):
            value = int(value)
        try:
            vector.append(float(value))
        except (TypeError, ValueError):
            vector.append(0.0)
    return vector


def build_matrix(urls: list[str], extractor: URLFeatureExtractor) -> np.ndarray:
    return np.array([feature_vector(url, extractor) for url in urls], dtype=float)


def main() -> int:
    parser = argparse.ArgumentParser(description="Train baseline URL phishing classifier")
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--max-train", type=int, default=0, help="Optional cap for quick runs")
    args = parser.parse_args()

    train_path = args.data_dir / "train.csv"
    val_path = args.data_dir / "val.csv"
    test_path = args.data_dir / "test.csv"
    for path in (train_path, val_path, test_path):
        if not path.exists():
            print(f"Missing dataset file: {path}")
            return 1

    extractor = URLFeatureExtractor()
    train_urls, train_y = load_split(train_path)
    val_urls, val_y = load_split(val_path)
    test_urls, test_y = load_split(test_path)

    if args.max_train and len(train_urls) > args.max_train:
        train_urls = train_urls[: args.max_train]
        train_y = train_y[: args.max_train]

    print(f"Train: {len(train_urls)} | Val: {len(val_urls)} | Test: {len(test_urls)}")
    X_train = build_matrix(train_urls, extractor)
    X_val = build_matrix(val_urls, extractor)
    X_test = build_matrix(test_urls, extractor)
    y_train = np.array(train_y)
    y_val = np.array(val_y)
    y_test = np.array(test_y)

    models = {
        "logistic_regression": make_pipeline(
            StandardScaler(),
            LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=12,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1,
        ),
    }

    results = {}
    best_name = None
    best_score = -1.0
    best_model = None
    for name, model in models.items():
        model.fit(X_train, y_train)
        val_pred = model.predict(X_val)
        val_f1 = f1_score(y_val, val_pred)
        results[name] = {
            "val_accuracy": float(accuracy_score(y_val, val_pred)),
            "val_f1": float(val_f1),
            "val_precision": float(precision_score(y_val, val_pred, zero_division=0)),
            "val_recall": float(recall_score(y_val, val_pred, zero_division=0)),
        }
        print(name, results[name])
        if val_f1 > best_score:
            best_score = val_f1
            best_name = name
            best_model = model

    assert best_model is not None and best_name is not None
    test_pred = best_model.predict(X_test)
    test_metrics = {
        "accuracy": float(accuracy_score(y_test, test_pred)),
        "f1": float(f1_score(y_test, test_pred)),
        "precision": float(precision_score(y_test, test_pred, zero_division=0)),
        "recall": float(recall_score(y_test, test_pred, zero_division=0)),
    }

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    model_path = MODEL_DIR / "baseline_model.joblib"
    joblib.dump(
        {
            "model": best_model,
            "model_name": best_name,
            "features": NUMERIC_FEATURES,
        },
        model_path,
    )

    report = {
        "dataset_dir": str(args.data_dir.relative_to(PROJECT_ROOT)),
        "train_samples": len(train_urls),
        "val_samples": len(val_urls),
        "test_samples": len(test_urls),
        "selected_model": best_name,
        "validation": results,
        "test": test_metrics,
        "model_path": str(model_path.relative_to(PROJECT_ROOT)),
        "feature_count": len(NUMERIC_FEATURES),
    }
    (MODEL_DIR / "baseline_metrics.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
