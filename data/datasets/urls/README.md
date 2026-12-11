# URL Datasets

This directory contains URL datasets for BERT-based phishing detection.

## Directory Structure

```
urls/
├── raw/              # Raw downloaded datasets
│   ├── phishtank.csv
│   ├── mendeley_phishing.csv
│   ├── tranco_top1m.csv
│   └── (optional) kaggle_phishing.csv
│
└── processed/        # Processed and split datasets
    ├── train.csv     # Training set (70%)
    ├── val.csv       # Validation set (15%)
    └── test.csv      # Test set (15%)
```

## Raw Datasets

Place downloaded datasets in `raw/` directory:

1. **phishtank.csv** - PhishTank phishing URLs
2. **mendeley_phishing.csv** - Mendeley phishing dataset
3. **tranco_top1m.csv** - Tranco top 1M legitimate domains
4. **(optional) kaggle_phishing.csv** - Kaggle phishing URLs

See `../DOWNLOAD_INSTRUCTIONS.md` for download links.

## Processed Datasets

After running `python training/prepare_url_dataset.py`, you'll have:

- **train.csv** - Training set
- **val.csv** - Validation set
- **test.csv** - Test set

**Format:**
```csv
url,label
https://example.com,0
http://phishing-site.com,1
```

**Labels:**
- 0 = Benign/Legitimate
- 1 = Phishing/Malicious

## Target Dataset Size

- **Total:** ~40,000 URLs
- **Phishing:** ~20,000 URLs
- **Benign:** ~20,000 URLs

**Split:**
- Train: 28,000 URLs (70%)
- Val: 6,000 URLs (15%)
- Test: 6,000 URLs (15%)

## Data Quality

Datasets are cleaned and validated to ensure:
- No duplicate URLs across splits
- No domain overlap between train/val/test
- Balanced class distribution
- Valid URL format

Run `python training/validate_dataset.py --type url` to verify.

## Citation

If using these datasets, cite the original sources:

**PhishTank:**
```
PhishTank data provided by OpenDNS.
https://www.phishtank.com/
```

**Mendeley:**
```
Vrbančič, G., Fister Jr., I., & Podgorelec, V. (2020).
Datasets for phishing websites detection.
Mendeley Data, V1.
```

**Tranco:**
```
Le Pochat, V., et al. (2019).
Tranco: A Research-Oriented Top Sites Ranking.
NDSS 2019.
```
