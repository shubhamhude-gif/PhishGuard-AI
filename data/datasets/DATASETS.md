# PhishGuard AI - Dataset Documentation

**Status:** Phase 2 - Data Preparation  
**Last Updated:** December 2024

---

## Table of Contents

1. [Phishing URL Datasets](#phishing-url-datasets)
2. [Benign URL Datasets](#benign-url-datasets)
3. [Logo Datasets](#logo-datasets)
4. [Dataset Preparation Workflow](#dataset-preparation-workflow)
5. [Dataset Statistics](#dataset-statistics)
6. [Licenses and Citations](#licenses-and-citations)

---

## 1. PHISHING URL DATASETS

### 1.1 PhishTank (Recommended - Primary Source)

**Source:** https://www.phishtank.com/  
**Type:** Community-submitted verified phishing URLs  
**Format:** CSV, JSON  
**Update Frequency:** Daily  
**Size:** ~15,000-20,000 active phishing URLs  

**Access:**
- Public API available (free registration required)
- Download URL: https://data.phishtank.com/data/online-valid.csv
- Developer API: https://www.phishtank.com/api_info.php

**Data Fields:**
- phish_id
- url (phishing URL)
- phish_detail_url
- submission_time
- verified (yes/no)
- verification_time
- online (yes/no)
- target (brand/service targeted)

**License:** Creative Commons Attribution-ShareAlike 2.5 (CC BY-SA 2.5)  
**Citation Required:** Yes - "PhishTank data provided by OpenDNS"

**Advantages:**
- High-quality, verified phishing URLs
- Regularly updated
- Includes target brand information
- Community-validated

**Limitations:**
- Only active phishing sites (may become inactive quickly)
- Requires API key for automated downloads
- Rate limiting on API requests

**Estimated Size:** ~2-3 MB compressed, ~10-15 MB uncompressed

**Usage in PhishGuard AI:**
- Primary source for phishing URL training data
- Extract URLs for BERT fine-tuning
- Use target field for logo dataset correlation

---

### 1.2 OpenPhish (Secondary Source)

**Source:** https://openphish.com/  
**Type:** Automated phishing detection feed  
**Format:** Plain text (one URL per line)  
**Update Frequency:** Hourly  
**Size:** ~5,000-10,000 URLs per feed  

**Access:**
- Free feed: https://openphish.com/feed.txt
- Premium feed: Requires subscription (not needed for academic project)

**Data Fields:**
- URL only (plain text list)

**License:** Public use allowed for research and non-commercial purposes  
**Citation Recommended:** Yes - "OpenPhish Community Feed"

**Advantages:**
- Frequently updated
- Simple format (easy to parse)
- No registration required for free feed
- Good for supplementing PhishTank data

**Limitations:**
- URLs only (no metadata)
- May include false positives
- No target brand information

**Estimated Size:** ~500 KB - 1 MB

**Usage in PhishGuard AI:**
- Supplementary phishing URL source
- Combine with PhishTank for larger dataset
- Real-time feed integration (future feature)

---

### 1.3 UCI Phishing Websites Dataset

**Source:** https://archive.ics.uci.edu/ml/datasets/phishing+websites  
**Type:** Feature-extracted phishing dataset  
**Format:** ARFF, CSV  
**Size:** 11,055 instances  

**Access:**
- Direct download from UCI repository
- No registration required

**Data Fields:**
- 30 features extracted from URLs (e.g., having_IP_Address, URL_Length, Shortining_Service)
- Result: -1 (phishing), 1 (legitimate)

**License:** Open for academic use (Creative Commons)  
**Citation Required:** Yes

**Citation:**
```
Rami M. Mohammad, Fadi Thabtah, and Lee McCluskey. 
"Predicting phishing websites based on self-structuring neural network." 
Neural Computing and Applications 25.2 (2014): 443-458.
```

**Advantages:**
- Pre-labeled dataset
- Good for traditional ML approaches
- Includes feature engineering examples

**Limitations:**
- Dataset from 2014 (may be outdated)
- URLs not provided (only features)
- Limited diversity

**Estimated Size:** ~1 MB

**Usage in PhishGuard AI:**
- Reference for URL feature extraction methods
- Validation of feature importance
- **NOT** suitable for BERT training (no raw URLs)

---

### 1.4 APWG eCrime Exchange

**Source:** https://apwg.org/  
**Type:** Anti-Phishing Working Group database  
**Format:** Varies  
**Size:** Large (100,000+ reports)  

**Access:**
- Requires APWG membership ($1,250-$5,000/year)
- **NOT RECOMMENDED** for academic student project

**License:** Commercial/Member-only  
**Citation Required:** Yes if accessed

**Status for PhishGuard AI:** **NOT USING** (membership cost prohibitive)

---

### 1.5 Mendeley Phishing URL Dataset

**Source:** https://data.mendeley.com/datasets/72ptz43s9v/1  
**Type:** Labeled phishing and legitimate URLs  
**Format:** CSV  
**Size:** 5,000 phishing URLs + 5,000 legitimate URLs = 10,000 total  

**Access:**
- Direct download (free, registration required)
- DOI: 10.17632/72ptz43s9v.1

**Data Fields:**
- URL
- Label (phishing, legitimate)

**License:** CC BY 4.0 (Attribution)  
**Citation Required:** Yes

**Citation:**
```
Vrbančič, Grega; Fister Jr., Iztok; Podgorelec, Vili (2020), 
"Datasets for phishing websites detection", 
Mendeley Data, V1, doi: 10.17632/72ptz43s9v.1
```

**Advantages:**
- Balanced dataset (50/50 split)
- Raw URLs provided
- Recent (2020)
- Good for BERT training

**Limitations:**
- Smaller dataset size
- May need supplementing

**Estimated Size:** ~2-3 MB

**Usage in PhishGuard AI:**
- Primary training dataset for BERT
- Good balance for classification
- Combine with PhishTank for larger corpus

---

### 1.6 Kaggle Phishing Site URLs

**Source:** https://www.kaggle.com/datasets/taruntiwarihp/phishing-site-urls  
**Type:** Labeled URLs  
**Format:** CSV  
**Size:** 549,346 URLs (legitimate + phishing)  

**Access:**
- Kaggle account required (free)
- Direct download via Kaggle API or web interface

**Data Fields:**
- URL
- Label (good, bad)

**License:** Database: Open Database, Contents: Database Contents (permissive)  
**Citation Recommended:** Yes

**Advantages:**
- Very large dataset
- Suitable for deep learning
- Good diversity

**Limitations:**
- Quality varies (crowdsourced)
- May need cleaning
- Large download size (~50 MB)

**Estimated Size:** ~50 MB compressed, ~100-150 MB uncompressed

**Usage in PhishGuard AI:**
- **PRIMARY RECOMMENDATION** for BERT training
- Largest available free dataset
- Good diversity and size for deep learning

**⚠️ Note:** Due to size, will ask for confirmation before downloading.

---

### 1.7 PhishBench (Research Dataset)

**Source:** Research paper - not publicly available as simple download  
**Type:** Academic phishing benchmark  
**Size:** Varies  

**Status:** May require contacting authors  
**Recommendation:** Skip for this project (access complexity)

---

## 2. BENIGN URL DATASETS

### 2.1 Alexa/Tranco Top Sites

**Source:** https://tranco-list.eu/ (successor to Alexa Top 1M)  
**Type:** Top-ranked legitimate websites  
**Format:** CSV (domain list)  
**Size:** Top 1 million domains  

**Access:**
- Free download, no registration
- Updated daily
- API available

**Data Fields:**
- Rank
- Domain

**License:** Public domain  
**Citation Recommended:** Yes

**Citation:**
```
Victor Le Pochat, Tom Van Goethem, Samaneh Tajalizadehkhoob, 
Maciej Korczyński, and Wouter Joosen. 
"Tranco: A Research-Oriented Top Sites Ranking Hardened Against Manipulation." 
In Proceedings of the 26th Annual Network and Distributed System Security Symposium (NDSS 2019).
```

**Advantages:**
- High-quality legitimate domains
- Regularly updated
- Large size
- Resistant to manipulation

**Limitations:**
- Domains only (need to construct full URLs)
- May include URL shorteners

**Estimated Size:** ~10-15 MB

**Usage in PhishGuard AI:**
- Primary source for benign URLs
- Extract top 20,000-50,000 domains
- Construct full URLs with common paths

---

### 2.2 Common Crawl

**Source:** https://commoncrawl.org/  
**Type:** Web crawl data  
**Size:** Petabytes (too large)  

**Status:** **NOT RECOMMENDED** (massive size, requires significant infrastructure)

---

### 2.3 DMOZ / Curlie

**Source:** https://curlie.org/ (successor to DMOZ)  
**Type:** Web directory  
**Format:** RDF dump  
**Size:** ~5 million URLs  

**Status:** RDF format requires parsing; consider as supplementary source

**Estimated Size:** ~2-3 GB (too large for initial phase)

---

### 2.4 Majestic Million

**Source:** https://majestic.com/reports/majestic-million  
**Type:** Top 1 million websites by backlinks  
**Format:** CSV  
**Size:** Top 1 million domains  

**Access:**
- Free download, no registration
- Updated daily

**Data Fields:**
- GlobalRank
- TldRank
- Domain
- TLD
- RefSubNets
- RefIPs

**License:** Free to use  
**Citation Recommended:** Yes

**Estimated Size:** ~25 MB

**Usage in PhishGuard AI:**
- Alternative/supplementary to Tranco
- High-quality legitimate domains

---

### 2.5 Government and Educational Domains

**Source:** Manual collection  
**Type:** Verified legitimate domains  
**Format:** Manual list  
**Size:** 500-1,000 domains  

**Examples:**
- .gov domains (USA: data.gov API)
- .edu domains (universities)
- Major banking institutions
- E-commerce platforms

**License:** Public domain  
**Citation:** Not required (public websites)

**Usage in PhishGuard AI:**
- High-confidence benign samples
- Supplement Tranco/Majestic data
- Target brands for logo dataset

---

## 3. LOGO DATASETS

### 3.1 LogoDet-3K (Recommended - Primary)

**Source:** https://github.com/Wangjing1551/LogoDet-3K  
**Type:** Logo detection benchmark  
**Format:** Images (JPEG) + annotations (XML/JSON)  
**Size:** 3,000+ brand classes, 158,652 logo images  

**Access:**
- GitHub repository
- Google Drive download links
- Requires citation

**Data Structure:**
- Train set: ~130,000 images
- Test set: ~28,000 images
- 3,000 logo classes (brands)

**License:** Research use only  
**Citation Required:** Yes

**Citation:**
```
Jing Wang, Weiqing Min, Sujuan Hou, Shengnan Ma, Yuanjie Zheng, 
Haishuai Wang, Shuqiang Jiang. 
"LogoDet-3K: A Large-Scale Image Dataset for Logo Detection." 
ACM Transactions on Multimedia Computing, Communications, and Applications (TOMM), 2022.
```

**Advantages:**
- Large-scale, high-quality
- Real-world logo variations
- Includes bounding boxes
- Recent dataset (2022)

**Limitations:**
- Large download size (~50 GB)
- Research use only
- No "fake logo" labels

**Estimated Size:** ~50 GB (LARGE - will ask before downloading)

**Usage in PhishGuard AI:**
- Primary logo dataset for CLIP
- Train on legitimate logos
- Use for brand identification

**⚠️ Important:** Due to size, will NOT download without explicit confirmation

---

### 3.2 FlickrLogos-32

**Source:** http://www.multimedia-computing.de/flickrlogos/  
**Type:** Logo retrieval and recognition  
**Format:** Images (JPEG) + annotations  
**Size:** 32 logo classes, 8,240 images  

**Access:**
- Direct download
- Free for research

**Data Structure:**
- 32 logo classes
- Training set: 10 images per class
- Validation set: 30 images per class
- Test set: 30 images per class

**License:** Research and non-commercial use  
**Citation Required:** Yes

**Citation:**
```
S. Romberg, L. G. Pueyo, R. Lienhart, and R. van Zwol. 
"Scalable logo recognition in real-world images." 
In Proceedings of ACM International Conference on Multimedia Retrieval (ICMR), 2011.
```

**Advantages:**
- Smaller size (manageable)
- Well-documented
- Good for initial testing
- Includes non-logo images

**Limitations:**
- Only 32 brands
- Older dataset (2011)
- Limited diversity

**Estimated Size:** ~200 MB

**Usage in PhishGuard AI:**
- Initial CLIP evaluation
- Prototype development
- Smaller alternative to LogoDet-3K

---

### 3.3 BelgaLogos

**Source:** Research paper  
**Type:** Logo detection in real-world images  
**Size:** 37 logo classes, 10,000 images  

**Access:** May require contacting authors  
**Status:** Skip (access complexity)

---

### 3.4 LOGO-Net (Synthetic)

**Source:** Research dataset  
**Type:** Synthetic logo dataset  
**Size:** Varies  

**Status:** Skip (focus on real-world images)

---

### 3.5 Brand Logos from ImageNet

**Source:** ImageNet subset  
**Type:** General object recognition dataset with logo categories  
**Format:** Images  
**Size:** Varies by logo class  

**Access:** ImageNet registration required  
**License:** Research use  

**Status:** Consider as supplementary if needed

---

### 3.6 Fake Logo Dataset (Manual Collection)

**Source:** Manual collection from phishing sites (archived)  
**Type:** Fake/impersonated brand logos  
**Format:** Images  
**Size:** To be manually collected (100-500 images)  

**Collection Strategy:**
1. Extract logos from known phishing websites (PhishTank targets)
2. Screenshots of phishing login pages
3. Public phishing awareness resources
4. PhishTank screenshots

**Safety:**
- Use archived/inactive phishing sites only
- Never visit live phishing sites directly
- Use safe browsing APIs (Google Safe Browsing)

**License:** Fair use for research (screenshots of publicly reported threats)

**Estimated Size:** ~50-200 MB

**Usage in PhishGuard AI:**
- Critical for CLIP training (fake vs. real logo detection)
- Label as "fake" or "impersonated"
- Pair with legitimate logos from LogoDet-3K/FlickrLogos

---

## 4. DATASET PREPARATION WORKFLOW

### 4.1 Phishing URL Dataset Preparation

**Step 1: Download**
- Download PhishTank CSV (or use API)
- Download Mendeley dataset
- Download Kaggle dataset (if approved)

**Step 2: Cleaning**
- Remove duplicates
- Validate URL format
- Remove dead/inactive URLs (optional)
- Check for data quality issues

**Step 3: Labeling**
- Ensure consistent labels (0=benign, 1=phishing or 0=safe, 1=suspicious, 2=malicious)
- Handle multi-class vs. binary classification

**Step 4: Benign URL Collection**
- Download Tranco top 50,000 domains
- Construct full URLs (http://domain.com, https://domain.com/login, etc.)
- Label as benign

**Step 5: Combining**
- Merge phishing + benign URLs
- Shuffle dataset
- Balance classes (optional oversampling/undersampling)

**Step 6: Splitting**
- Train: 70% (~28,000 URLs if 40,000 total)
- Validation: 15% (~6,000 URLs)
- Test: 15% (~6,000 URLs)
- **CRITICAL:** Ensure no URL domain overlap between splits

**Step 7: Saving**
- Save to `data/datasets/urls/processed/train.csv`
- Save to `data/datasets/urls/processed/val.csv`
- Save to `data/datasets/urls/processed/test.csv`

**Script:** `training/prepare_url_dataset.py`

---

### 4.2 Logo Dataset Preparation

**Step 1: Download**
- Download FlickrLogos-32 (200 MB - manageable)
- (Optional) Download LogoDet-3K (50 GB - ask first)

**Step 2: Legitimate Logos**
- Extract logo images
- Organize by brand
- Label as "legitimate"

**Step 3: Fake Logos**
- Manually collect from archived phishing sites
- Screenshot phishing login pages
- Extract fake logos
- Label as "fake"

**Step 4: Phishing Page Screenshots**
- Collect screenshots of phishing websites
- Label as "phishing_page"

**Step 5: Splitting**
- Train: 70%
- Validation: 15%
- Test: 15%
- **CRITICAL:** Ensure no brand overlap if testing brand recognition

**Step 6: Organization**
```
data/datasets/logos/processed/
├── train/
│   ├── legitimate/
│   ├── fake/
│   └── phishing_page/
├── val/
│   ├── legitimate/
│   ├── fake/
│   └── phishing_page/
└── test/
    ├── legitimate/
    ├── fake/
    └── phishing_page/
```

**Script:** `training/prepare_logo_dataset.py`

---

### 4.3 Data Validation

**Validation Checks:**
1. No duplicate URLs in train/val/test
2. No domain overlap between splits (URL dataset)
3. Balanced class distribution (or document imbalance)
4. No corrupted images (logo dataset)
5. Consistent labeling format
6. No data leakage

**Script:** `training/validate_dataset.py`

---

## 5. DATASET STATISTICS

### 5.1 Target Dataset Sizes

| Dataset | Train | Val | Test | Total |
|---------|-------|-----|------|-------|
| **URLs** | 28,000 | 6,000 | 6,000 | 40,000 |
| **Logos** | 7,000 | 1,500 | 1,500 | 10,000 |

### 5.2 Class Distribution (Target)

**URLs:**
- Benign: 50% (20,000)
- Phishing: 50% (20,000)

(Or 3-class: Safe 40%, Suspicious 30%, Malicious 30%)

**Logos:**
- Legitimate: 60% (6,000)
- Fake: 30% (3,000)
- Phishing Pages: 10% (1,000)

---

## 6. LICENSES AND CITATIONS

### 6.1 Required Citations

**PhishTank:**
```
PhishTank data provided by OpenDNS.
https://www.phishtank.com/
License: CC BY-SA 2.5
```

**Mendeley Phishing Dataset:**
```
Vrbančič, G., Fister Jr., I., & Podgorelec, V. (2020). 
Datasets for phishing websites detection. 
Mendeley Data, V1. https://doi.org/10.17632/72ptz43s9v.1
License: CC BY 4.0
```

**Tranco List:**
```
Le Pochat, V., Van Goethem, T., Tajalizadehkhoob, S., Korczyński, M., & Joosen, W. (2019).
Tranco: A Research-Oriented Top Sites Ranking Hardened Against Manipulation.
In NDSS 2019.
License: Public domain
```

**LogoDet-3K (if used):**
```
Wang, J., Min, W., Hou, S., Ma, S., Zheng, Y., Wang, H., & Jiang, S. (2022).
LogoDet-3K: A Large-Scale Image Dataset for Logo Detection.
ACM TOMM, 2022.
License: Research use only
```

**FlickrLogos-32:**
```
Romberg, S., Pueyo, L. G., Lienhart, R., & van Zwol, R. (2011).
Scalable logo recognition in real-world images.
In ACM ICMR 2011.
License: Research and non-commercial use
```

### 6.2 License Compliance

- ✅ All datasets selected are **free for academic/research use**
- ✅ Citations will be included in project documentation
- ✅ No commercial restrictions violated (academic project)
- ✅ Attribution provided in README and academic report

---

## 7. DATASET LIMITATIONS AND CONSIDERATIONS

### 7.1 Known Limitations

**Phishing URLs:**
- Phishing sites are short-lived (many URLs become inactive)
- Dataset may become outdated quickly
- Adversarial evolution (phishing techniques change)
- Language bias (mostly English-language sites)

**Benign URLs:**
- Top sites list may include some URL shorteners
- Domain-only data requires URL construction
- May not represent all legitimate site types

**Logos:**
- Limited fake logo samples (manual collection needed)
- Dataset imbalance (more legitimate than fake)
- May not cover all brands targeted by phishing
- Image quality varies

### 7.2 Data Quality Measures

**To Implement:**
- Remove duplicate URLs (exact match)
- Remove near-duplicate URLs (domain-level)
- Validate URL format (regex, urllib)
- Check for label consistency
- Remove corrupted images
- Verify no test set leakage

### 7.3 Ethical Considerations

**Safety:**
- Never visit live phishing sites directly
- Use archived/reported sites only
- No automatic clicking or interaction
- Use safe browsing APIs for validation

**Privacy:**
- URLs are public (reported as phishing)
- No PII collected
- No user tracking

**Responsible Use:**
- Academic/research purpose only
- Results will improve security
- No malicious use of collected data

---

## 8. RECOMMENDED DATASET COMBINATION

### For BERT URL Detection (40,000 URLs)

**Phishing URLs (20,000):**
1. **Mendeley Dataset** (5,000 phishing URLs) ✅
2. **PhishTank** (~10,000 URLs) ✅
3. **Kaggle Dataset** (supplement to 20,000) ⚠️ Large - ask first

**Benign URLs (20,000):**
1. **Tranco Top 50,000** (extract 20,000) ✅

**Total:** ~40,000 URLs (balanced)  
**Download Size:** ~60-70 MB (without Kaggle), ~150 MB (with Kaggle)

---

### For CLIP Logo Analysis (10,000 images)

**Legitimate Logos:**
1. **FlickrLogos-32** (8,240 images, 32 brands) ✅
2. **Supplement with manual collection** (2,000-3,000 images)

**Fake Logos:**
1. **Manual collection from PhishTank** (1,000-2,000 images)
2. **Phishing page screenshots** (500-1,000 images)

**Total:** ~10,000 images  
**Download Size:** ~200-500 MB

---

## 9. DOWNLOAD CONFIRMATION REQUIRED

The following datasets are **>50 MB** and will require your approval before downloading:

- ⚠️ **Kaggle Phishing URLs** (~50 MB compressed, ~150 MB uncompressed)
- ⚠️ **LogoDet-3K** (~50 GB) - Very large, consider skipping in favor of FlickrLogos-32

**Recommended Approach:**
1. Start with smaller datasets (Mendeley, PhishTank, FlickrLogos-32)
2. Evaluate if sufficient for training
3. Request approval for larger datasets only if needed

---

## 10. NEXT STEPS

**Phase 2 Tasks:**
1. ✅ Document available datasets (this file)
2. ⏳ Create dataset download scripts
3. ⏳ Create data cleaning scripts
4. ⏳ Create data splitting scripts
5. ⏳ Create data validation scripts
6. ⏳ Download approved small datasets
7. ⏳ Prepare initial datasets
8. ⏳ Document dataset statistics

**Awaiting Approval:**
- Download Kaggle dataset? (Yes/No)
- Download LogoDet-3K? (Yes/No) - Recommend: No (use FlickrLogos-32 instead)

---

**Last Updated:** December 11, 2024  
**Status:** Dataset research complete, awaiting download approval  
**Next Phase:** Phase 3 - BERT Model Training (after dataset preparation)

---

## 11. ENHANCED URL DATASET (IMPLEMENTED)

**Status:** Implemented via `training/enhance_url_dataset.py`  
**Output:** `data/datasets/urls/processed_enhanced/`

### Actual Statistics (verified run)

| Split | URLs | Phishing | Benign |
|-------|------|----------|--------|
| Train | 7,066 | 3,448 | 3,618 |
| Validation | 1,527 | 717 | 810 |
| Test | 1,495 | 685 | 810 |
| **Total** | **10,088** | **4,850** | **5,238** |

- **Deduplication:** normalized URL + registered-domain grouping; conflicting domains removed
- **Leakage control:** domain-level split grouping (same domain never crosses splits)
- **Sources merged:** existing processed/raw PhishGuard data, Tranco top-sites sample, OpenPhish feed, and Phishing Army public blocklist (sampled)
- **Reproducible:** `python training/enhance_url_dataset.py` rebuilds the dataset and prints `dataset_report.json`

### Notes

- The enhanced dataset is gitignored (`data/datasets/**/*.csv|json`) per repository policy; regenerate locally with the script.
- Baseline model trained on this dataset: see `models/baseline/baseline_metrics.json`.
- Logo/multimedia datasets remain as documented above; no large downloads were performed without approval.
