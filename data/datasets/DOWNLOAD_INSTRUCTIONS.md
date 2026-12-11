# PhishGuard AI - Dataset Download Instructions

**Phase 2: Data Preparation**

This document provides step-by-step instructions for downloading all required datasets.

---

## ⚠️ IMPORTANT: Download Size Considerations

Before downloading, review the estimated sizes:

| Dataset | Size | Required | Approval Needed |
|---------|------|----------|-----------------|
| Mendeley Phishing URLs | ~3 MB | ✅ Yes | ❌ No |
| PhishTank URLs | ~2 MB | ✅ Yes | ❌ No |
| Tranco Top Sites | ~15 MB | ✅ Yes | ❌ No |
| FlickrLogos-32 | ~200 MB | ✅ Yes | ⚠️ Medium size |
| Kaggle Phishing URLs | ~50-150 MB | ⚠️ Optional | ✅ **YES** |
| LogoDet-3K | ~50 GB | ⚠️ Optional | ✅ **YES** |

**Recommendation:** Start with required small datasets first. Only download optional large datasets if explicitly needed.

---

## 1. PHISHING URL DATASETS

### 1.1 Mendeley Phishing URL Dataset (REQUIRED)

**Size:** ~3 MB  
**Registration:** Required (free)  
**Approval:** ❌ Not needed (small size)

**Steps:**
1. Go to: https://data.mendeley.com/datasets/72ptz43s9v/1
2. Click "Sign in" (create free Mendeley account if needed)
3. Click "Download All" button
4. Extract the CSV file
5. Rename to: `mendeley_phishing.csv`
6. Save to: `data/datasets/urls/raw/mendeley_phishing.csv`

**Expected Format:**
```csv
URL,Label
http://example-phishing.com,phishing
https://www.google.com,legitimate
```

---

### 1.2 PhishTank URLs (REQUIRED)

**Size:** ~2-3 MB  
**Registration:** Optional (for API key)  
**Approval:** ❌ Not needed

**Option A: Direct Download (No Registration)**
1. Go to: https://data.phishtank.com/data/online-valid.csv.bz2
2. Download compressed file
3. Extract CSV
4. Save to: `data/datasets/urls/raw/phishtank.csv`

**Option B: Register for API (Recommended)**
1. Go to: https://www.phishtank.com/register.php
2. Create free account
3. Get API key from: https://www.phishtank.com/api_info.php
4. Use API for automated downloads (future feature)

**Expected Format:**
```csv
phish_id,url,phish_detail_url,submission_time,verified,verification_time,online,target
12345,http://phishing-site.com,...
```

---

### 1.3 Kaggle Phishing URLs (OPTIONAL - Large)

**Size:** ~50-150 MB compressed  
**Registration:** Required (free Kaggle account)  
**Approval:** ✅ **USER APPROVAL REQUIRED**

**❌ DO NOT DOWNLOAD WITHOUT APPROVAL**

**If Approved, Follow These Steps:**
1. Create free Kaggle account: https://www.kaggle.com/
2. Go to: https://www.kaggle.com/datasets/taruntiwarihp/phishing-site-urls
3. Click "Download" button
4. Extract CSV
5. Save to: `data/datasets/urls/raw/kaggle_phishing.csv`

**Expected Format:**
```csv
URL,Label
http://phishing-site.com,bad
https://www.google.com,good
```

**Note:** This dataset is OPTIONAL. Only download if:
- Smaller datasets (Mendeley + PhishTank) are insufficient (~15,000 URLs combined)
- You need >40,000 URLs for training
- Storage space available

---

## 2. BENIGN URL DATASETS

### 2.1 Tranco Top Sites (REQUIRED)

**Size:** ~10-15 MB  
**Registration:** ❌ Not required  
**Approval:** ❌ Not needed

**Steps:**
1. Go to: https://tranco-list.eu/top-1m.csv.zip
2. Download ZIP file
3. Extract CSV
4. Save to: `data/datasets/urls/raw/tranco_top1m.csv`

**Expected Format:**
```csv
1,google.com
2,youtube.com
3,facebook.com
...
```

**Note:** Contains 1 million domains. The preparation script will extract top 50,000.

---

## 3. LOGO DATASETS

### 3.1 FlickrLogos-32 (REQUIRED)

**Size:** ~200 MB  
**Registration:** ❌ Not required  
**Approval:** ⚠️ Recommended (medium size)

**Steps:**
1. Go to: http://www.multimedia-computing.de/flickrlogos/
2. Click "Download" or use direct link: http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip
3. Download ZIP file (~200 MB)
4. Extract to: `data/datasets/logos/raw/FlickrLogos-v2/`

**Expected Structure:**
```
FlickrLogos-v2/
├── classes/
│   └── jpg/
│       ├── Adidas/
│       ├── Apple/
│       ├── BMW/
│       └── ... (32 brands)
├── flickr_logos_27_dataset_images/
└── ...
```

**Citation:**
```
S. Romberg, L. G. Pueyo, R. Lienhart, and R. van Zwol. 
"Scalable logo recognition in real-world images." 
In ACM ICMR 2011.
```

---

### 3.2 LogoDet-3K (OPTIONAL - Very Large)

**Size:** ~50 GB  
**Registration:** ❌ Not required (GitHub)  
**Approval:** ✅ **USER APPROVAL REQUIRED**

**❌ DO NOT DOWNLOAD WITHOUT EXPLICIT APPROVAL**

**Recommendation:** Skip this dataset. FlickrLogos-32 is sufficient for initial development.

**If Approved:**
1. Go to: https://github.com/Wangjing1551/LogoDet-3K
2. Follow download instructions (Google Drive links)
3. Download may take several hours
4. Extract to: `data/datasets/logos/raw/LogoDet-3K/`

**Note:** This dataset is NOT recommended unless:
- FlickrLogos-32 proves insufficient
- You have 50+ GB free disk space
- You have high-speed internet connection

---

### 3.3 Fake Logos (MANUAL COLLECTION)

**Size:** ~50-200 MB (varies)  
**Registration:** ❌ Not required  
**Approval:** ❌ Not needed

**Manual Collection Required:**

This dataset must be manually created. Sources:

1. **PhishTank Archived Screenshots**
   - Use PhishTank phish_id to find archived phishing sites
   - Take screenshots of logo areas
   - **SAFETY:** Only use archived/inactive sites

2. **Google Image Search**
   - Search: "fake [brand] logo", "phishing [brand] logo"
   - Save educational/awareness examples

3. **Security Research Repositories**
   - Look for phishing awareness campaigns
   - Educational security blogs

**Steps:**
1. Create directory: `data/datasets/logos/raw/fake_logos/`
2. Collect 100-500 fake logo images
3. Save as: `fake_logo_001.jpg`, `fake_logo_002.png`, etc.

**Safety Guidelines:**
- ❌ Never visit live phishing sites
- ✅ Use archived/reported sites only
- ✅ Use Safe Browsing APIs if available
- ✅ No executable file downloads

---

### 3.4 Phishing Page Screenshots (MANUAL COLLECTION)

**Size:** ~50-200 MB (varies)  
**Registration:** ❌ Not required  
**Approval:** ❌ Not needed

**Manual Collection Required:**

**Steps:**
1. Create directory: `data/datasets/logos/raw/phishing_pages/`
2. Collect screenshots of phishing websites (500-1000 images)
3. Sources:
   - PhishTank reported sites (archived)
   - Security awareness materials
   - Educational resources

**Safety:** Same as fake logos (archived sites only)

---

## 4. DOWNLOAD VERIFICATION CHECKLIST

After downloading, verify you have:

### URL Datasets
- [ ] `data/datasets/urls/raw/mendeley_phishing.csv` (3 MB)
- [ ] `data/datasets/urls/raw/phishtank.csv` (2 MB)
- [ ] `data/datasets/urls/raw/tranco_top1m.csv` (15 MB)
- [ ] (Optional) `data/datasets/urls/raw/kaggle_phishing.csv` (50-150 MB)

### Logo Datasets
- [ ] `data/datasets/logos/raw/FlickrLogos-v2/` directory (~200 MB)
- [ ] (Optional) `data/datasets/logos/raw/fake_logos/` (manual collection)
- [ ] (Optional) `data/datasets/logos/raw/phishing_pages/` (manual collection)

---

## 5. RUNNING PREPARATION SCRIPTS

After downloading required datasets:

### URL Dataset Preparation
```bash
# Activate virtual environment
venv\Scripts\Activate.ps1  # Windows

# Run URL dataset preparation
python training/prepare_url_dataset.py
```

**Expected Output:**
- `data/datasets/urls/processed/train.csv`
- `data/datasets/urls/processed/val.csv`
- `data/datasets/urls/processed/test.csv`

### Logo Dataset Preparation
```bash
# Run logo dataset preparation
python training/prepare_logo_dataset.py
```

**Expected Output:**
- `data/datasets/logos/processed/train/` (legitimate, fake, phishing_page subdirs)
- `data/datasets/logos/processed/val/` (legitimate, fake, phishing_page subdirs)
- `data/datasets/logos/processed/test/` (legitimate, fake, phishing_page subdirs)

### Dataset Validation
```bash
# Validate prepared datasets
python training/validate_dataset.py --type all
```

---

## 6. ESTIMATED TIME AND SPACE

### Download Time (100 Mbps Connection)
- Required datasets (~220 MB): ~20-30 minutes
- Optional Kaggle (~150 MB): ~15 minutes
- Optional LogoDet-3K (~50 GB): ~1-2 hours

### Disk Space Required
- Minimum (required only): ~500 MB
- Recommended (with fake logos): ~1-2 GB
- Maximum (all datasets): ~55 GB

---

## 7. TROUBLESHOOTING

### Issue: Download Link Not Working
- Check if dataset moved to new URL
- Search for dataset name + "download"
- Contact dataset maintainers

### Issue: Registration Required
- Create free account (all datasets offer free research access)
- Use institutional email if available

### Issue: File Format Different
- Check dataset documentation
- Adjust loading script if needed
- Report issue to PhishGuard AI team

---

## 8. CITATIONS AND LICENSES

Remember to cite all datasets used:

**Mendeley:**
```
Vrbančič, G., Fister Jr., I., & Podgorelec, V. (2020).
Datasets for phishing websites detection.
Mendeley Data, V1. https://doi.org/10.17632/72ptz43s9v.1
```

**PhishTank:**
```
PhishTank data provided by OpenDNS.
https://www.phishtank.com/
```

**Tranco:**
```
Le Pochat, V., et al. (2019).
Tranco: A Research-Oriented Top Sites Ranking.
In NDSS 2019.
```

**FlickrLogos-32:**
```
Romberg, S., et al. (2011).
Scalable logo recognition in real-world images.
In ACM ICMR 2011.
```

---

## 9. NEXT STEPS

After downloading and preparing datasets:

1. ✅ Validate datasets: `python training/validate_dataset.py`
2. ✅ Check dataset statistics in validation output
3. ✅ Confirm no data leakage
4. ✅ Proceed to Phase 3: BERT Model Training

---

**Last Updated:** December 11, 2024  
**Status:** Phase 2 - Ready for dataset download  
**Next Phase:** Phase 3 - BERT Model Training (after dataset preparation complete)
