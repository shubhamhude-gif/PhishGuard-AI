#!/usr/bin/env python3
"""Enhance the PhishGuard URL dataset from local and public sources.

Sources used:
- Existing processed train/val/test CSVs (preserved as labeled examples).
- data/datasets/urls/raw/phishtank.csv (single-column URL feed).
- Tranco top-1m CSV for benign domains.
- Phishing Army public community blocklist (domain list) for additional
  phishing domains. Domains are converted into representative http(s) URLs.

The script deduplicates by normalized URL and registered domain, drops domains
with conflicting labels, and splits by domain group so no domain appears in
more than one of train/validation/test.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "datasets" / "urls" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "datasets" / "urls" / "processed"
ENHANCED_DIR = PROJECT_ROOT / "data" / "datasets" / "urls" / "processed_enhanced"
BLOCKLIST_PATH = RAW_DIR / "phishing_army_blocklist.txt"
BLOCKLIST_URL = "https://phishing.army/download/phishing_army_blocklist_extended.txt"
TRANCOS_PATH = RAW_DIR / "tranco_top1m.csv"
PHISHTANK_PATH = RAW_DIR / "phishtank.csv"
OPENPHISH_URL = "https://openphish.com/feed.txt"

BENIGN_VARIANTS = ("https://{domain}", "https://www.{domain}", "http://{domain}")
PHISH_VARIANTS = ("https://{domain}", "http://{domain}", "https://www.{domain}")


def normalize_url(url: str) -> str:
    url = url.strip().lower()
    url = url.split("#", 1)[0].rstrip("/")
    return url


def registered_domain(url: str) -> str:
    try:
        host = urlparse(url if "://" in url else f"https://{url}").netloc.lower()
    except Exception:
        return ""
    host = host.split("@")[-1].split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    parts = [p for p in host.split(".") if p]
    if len(parts) >= 3 and parts[-2] in {"co", "com", "org", "net", "ac", "gov"}:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def valid_http_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
    except Exception:
        return False
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc) and len(url) <= 2048


def load_processed() -> list[tuple[str, int, str]]:
    rows: list[tuple[str, int, str]] = []
    for name in ("train.csv", "val.csv", "test.csv"):
        path = PROCESSED_DIR / name
        if not path.exists():
            continue
        with path.open("r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                url = normalize_url(row.get("url", ""))
                label = int(row.get("label", "0"))
                if valid_http_url(url) and label in (0, 1):
                    rows.append((url, label, f"processed/{name}"))
    return rows


def load_single_column_phishing(path: Path, source: str) -> list[tuple[str, int, str]]:
    rows: list[tuple[str, int, str]] = []
    if not path.exists():
        return rows
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            url = normalize_url(line.strip().strip(","))
            if valid_http_url(url):
                rows.append((url, 1, source))
    return rows


def download_blocklist(force: bool = False) -> Path:
    if BLOCKLIST_PATH.exists() and not force and BLOCKLIST_PATH.stat().st_size > 100_000:
        return BLOCKLIST_PATH
    BLOCKLIST_PATH.parent.mkdir(parents=True, exist_ok=True)
    response = requests.get(BLOCKLIST_URL, timeout=60)
    response.raise_for_status()
    BLOCKLIST_PATH.write_bytes(response.content)
    return BLOCKLIST_PATH


def parse_blocklist_domains(path: Path) -> list[str]:
    domains: list[str] = []
    seen: set[str] = set()
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#") or ";" in line:
                continue
            domain = line.lower().strip()
            if not domain or " " in domain or "." not in domain:
                continue
            if domain in {"amiprotected.it", "www.amiprotected.it"}:
                continue
            if domain not in seen:
                seen.add(domain)
                domains.append(domain)
    return domains


def iter_tranco_domains(limit: int):
    count = 0
    with TRANCOS_PATH.open("r", encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if len(row) < 2:
                continue
            domain = row[1].strip().lower()
            if not domain or "." not in domain:
                continue
            yield domain
            count += 1
            if count >= limit:
                break


def build_candidates(
    phishing_limit: int,
    benign_limit: int,
    tranco_top: int,
    seed: int,
) -> tuple[list[tuple[str, int, str]], Counter]:
    rng = random.Random(seed)
    candidates: list[tuple[str, int, str]] = []
    sources = Counter()

    candidates.extend(load_processed())
    sources["processed_existing"] += len(load_processed())

    phishtank = load_single_column_phishing(PHISHTANK_PATH, "raw/phishtank.csv")
    candidates.extend(phishtank)
    sources["phishtank_feed"] += len(phishtank)

    try:
        openphish = []
        response = requests.get(OPENPHISH_URL, timeout=30)
        response.raise_for_status()
        for line in response.text.splitlines():
            url = normalize_url(line.strip())
            if valid_http_url(url):
                openphish.append((url, 1, "openphish_feed"))
        candidates.extend(openphish)
        sources["openphish_feed"] += len(openphish)
    except Exception:
        sources["openphish_feed"] = 0

    blocklist_path = download_blocklist()
    domains = parse_blocklist_domains(blocklist_path)
    rng.shuffle(domains)
    phish_added = 0
    for domain in domains:
        if phish_added >= phishing_limit:
            break
        for template in PHISH_VARIANTS:
            url = normalize_url(template.format(domain=domain))
            candidates.append((url, 1, "phishing_army_blocklist"))
            phish_added += 1
            if phish_added >= phishing_limit:
                break
    sources["phishing_army_blocklist"] = phish_added

    benign_added = 0
    seen_domains = set()
    for domain in iter_tranco_domains(tranco_top):
        if benign_added >= benign_limit:
            break
        if domain in seen_domains:
            continue
        seen_domains.add(domain)
        for template in BENIGN_VARIANTS:
            url = normalize_url(template.format(domain=domain))
            candidates.append((url, 0, "tranco_top1m"))
            benign_added += 1
            if benign_added >= benign_limit:
                break
    sources["tranco_top1m"] = benign_added

    return candidates, sources


def deduplicate(candidates: list[tuple[str, int, str]]) -> tuple[list[tuple[str, int, str]], dict]:
    by_url: dict[str, tuple[int, set[str]]] = {}
    dropped_url_dupes = 0
    for url, label, source in candidates:
        url = normalize_url(url)
        if not valid_http_url(url):
            continue
        if url in by_url:
            dropped_url_dupes += 1
            existing_label, existing_sources = by_url[url]
            if existing_label != label:
                by_url[url] = (-1, existing_sources | {source})
            else:
                by_url[url] = (label, existing_sources | {source})
        else:
            by_url[url] = (label, {source})

    domain_labels: dict[str, set[int]] = defaultdict(set)
    for url, (label, _) in by_url.items():
        if label in (0, 1):
            domain_labels[registered_domain(url)].add(label)
    conflicting_domains = {d for d, labels in domain_labels.items() if len(labels) > 1}

    final: list[tuple[str, int, str]] = []
    dropped_conflicts = 0
    for url, (label, sources_set) in by_url.items():
        domain = registered_domain(url)
        if label == -1 or domain in conflicting_domains:
            dropped_conflicts += 1
            continue
        final.append((url, label, "+".join(sorted(sources_set))))

    stats = {
        "input_rows": len(candidates),
        "unique_urls": len(by_url),
        "dropped_url_duplicates": dropped_url_dupes,
        "conflicting_domains": len(conflicting_domains),
        "dropped_conflicting_rows": dropped_conflicts,
        "final_rows": len(final),
    }
    return final, stats


def domain_split(rows: list[tuple[str, int, str]], seed: int) -> dict[str, list[tuple[str, int]]]:
    rng = random.Random(seed)
    by_domain_label: dict[tuple[str, int], set[str]] = defaultdict(set)
    urls_by_domain: dict[str, list[tuple[str, int, str]]] = defaultdict(list)
    for url, label, source in rows:
        domain = registered_domain(url) or url
        by_domain_label[(domain, label)].add(source)
        urls_by_domain[domain].append((url, label, source))

    domains_by_label: dict[int, list[str]] = {0: [], 1: []}
    for domain, items in urls_by_domain.items():
        labels = {item[1] for item in items}
        if len(labels) != 1:
            continue
        domains_by_label[next(iter(labels))].append(domain)

    splits: dict[str, list[tuple[str, int]]] = {"train": [], "val": [], "test": []}
    ratios = {"train": 0.70, "val": 0.15, "test": 0.15}
    for label, domains in domains_by_label.items():
        rng.shuffle(domains)
        total = len(domains)
        train_end = int(total * ratios["train"])
        val_end = train_end + int(total * ratios["val"])
        split_domains = {
            "train": domains[:train_end],
            "val": domains[train_end:val_end],
            "test": domains[val_end:],
        }
        for split_name, split_domain_list in split_domains.items():
            for domain in split_domain_list:
                for url, row_label, _source in urls_by_domain[domain]:
                    if row_label == label:
                        splits[split_name].append((url, row_label))

    for split_name in splits:
        splits[split_name].sort()
    return splits


def save_split(rows: list[tuple[str, int]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["url", "label"])
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Enhance PhishGuard URL dataset")
    parser.add_argument("--phishing-limit", type=int, default=5000)
    parser.add_argument("--benign-limit", type=int, default=5000)
    parser.add_argument("--tranco-top", type=int, default=200000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--refresh-blocklist", action="store_true")
    args = parser.parse_args()

    candidates, sources = build_candidates(
        phishing_limit=args.phishing_limit,
        benign_limit=args.benign_limit,
        tranco_top=args.tranco_top,
        seed=args.seed,
    )
    rows, dedup_stats = deduplicate(candidates)
    splits = domain_split(rows, seed=args.seed)

    ENHANCED_DIR.mkdir(parents=True, exist_ok=True)
    for name, split_rows in splits.items():
        save_split(split_rows, ENHANCED_DIR / f"{name}.csv")

    label_counts = Counter(label for rows_split in splits.values() for _url, label in rows_split)
    split_counts = {name: len(rows_split) for name, rows_split in splits.items()}
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "sources": dict(sources),
        "deduplication": dedup_stats,
        "split_counts": split_counts,
        "label_counts": {str(k): v for k, v in label_counts.items()},
        "output_dir": str(ENHANCED_DIR.relative_to(PROJECT_ROOT)),
        "notes": [
            "Phishing Army domains were converted into representative http(s) URLs.",
            "Splits are grouped by registered domain to reduce train/test leakage.",
            "Conflicting domains (same domain with both labels) were dropped.",
        ],
    }
    (ENHANCED_DIR / "dataset_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
