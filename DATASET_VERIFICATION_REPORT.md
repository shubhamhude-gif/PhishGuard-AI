# PhishGuard AI - Dataset Verification Report

**Date:** December 11, 2024  
**Status:** ⚠️ Manual downloads not yet completed  
**Action Required:** Download 3 remaining datasets

---

## 📊 Verification Results

### ✅ Downloaded (1/4)

**1. Tranco Top 1M**
- **Status:** ✅ **FOUND**
- **Location:** `data/datasets/urls/raw/tranco_top1m.csv`
- **Size:** 21.65 MB
- **Records:** 1,000,000 domains
- **Format:** Verified (rank,domain)
- **Ready:** ✅ Yes

---

### ❌ Not Yet Downloaded (3/4)

**2. Mendeley Phishing Dataset**
- **Status:** ❌ **NOT FOUND**
- **Expected Location:** `data/datasets/urls/raw/mendeley_phishing.csv`
- **Required:** Yes (phishing URLs)
- **Action:** Download from https://data.mendeley.com/datasets/72ptz43s9v/1

**3. PhishTank Dataset**
- **Status:** ❌ **NOT FOUND**
- **Expected Location:** `data/datasets/urls/raw/phishtank.csv`
- **Required:** Yes (phishing URLs)
- **Action:** Download from https://data.phishtank.com/data/online-valid.csv.bz2

**4. FlickrLogos-32 Dataset**
- **Status:** ❌ **NOT FOUND**
- **Expected Location:** `data/datasets/logos/raw/FlickrLogos-v2/` (directory)
- **Required:** Yes (logo images)
- **Action:** Download from http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip

---

## 🎯 Impact on Dataset Preparation

### Current Situation
With only Tranco downloaded, we can prepare:
- ✅ Benign URLs: ~20,000-50,000 (from Tranco)
- ❌ Phishing URLs: 0 (need Mendeley + PhishTank)
- ❌ Logo images: 0 (need FlickrLogos-32)

### Dataset Cannot Be Prepared Yet
- **URL Dataset:** ⚠️ Cannot balance (no phishing URLs)
- **Logo Dataset:** ❌ Cannot prepare (no images)

---

## 📋 Next Steps

### Option 1: Complete Manual Downloads (Recommended)

Please download the 3 remaining datasets:

**1. Mendeley Phishing (5-10 minutes)**
   ```
   URL: https://data.mendeley.com/datasets/72ptz43s9v/1
   Steps:
   1. Create free Mendeley account / Sign in
   2. Click "Download All"
   3. Extract ZIP file
   4. Rename CSV to: mendeley_phishing.csv
   5. Place in: data/datasets/urls/raw/
   ```

**2. PhishTank (5 minutes)**
   ```
   URL: https://data.phishtank.com/data/online-valid.csv.bz2
   Steps:
   1. Download .bz2 file
   2. Extract using 7-Zip
   3. Rename to: phishtank.csv
   4. Place in: data/datasets/urls/raw/
   ```

**3. FlickrLogos-32 (10-15 minutes)**
   ```
   URL: http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip
   Steps:
   1. Download ZIP file (~200 MB)
   2. Extract ZIP
   3. Place FlickrLogos-v2 folder in: data/datasets/logos/raw/
   ```

**Detailed Instructions:** See `MANUAL_DOWNLOAD_GUIDE.md`

---

### Option 2: Proceed with Partial Dataset (Not Recommended)

We could proceed with only Tranco, but this would result in:
- ❌ No phishing URLs for training
- ❌ No logo analysis possible
- ❌ Cannot train BERT (need phishing examples)
- ❌ Cannot evaluate CLIP

**This option is NOT viable for the project.**

---

## 🔍 Verification Commands

After downloading, run this to verify:

```powershell
# Check if files exist
Test-Path data/datasets/urls/raw/mendeley_phishing.csv
Test-Path data/datasets/urls/raw/phishtank.csv  
Test-Path data/datasets/urls/raw/tranco_top1m.csv
Test-Path data/datasets/logos/raw/FlickrLogos-v2
```

Expected output: `True` for all 4

---

## 📞 Once Downloads Complete

After placing all files, notify me and I will:

1. **Verify all downloads**
2. **Run URL dataset preparation:**
   - Load Mendeley, PhishTank, Tranco
   - Clean and deduplicate
   - Balance classes
   - Split train/val/test
   - Report actual statistics

3. **Run logo dataset preparation:**
   - Load FlickrLogos-32
   - Organize by category
   - Split train/val/test
   - Report actual statistics

4. **Run validation:**
   - Check for duplicates
   - Check for domain overlap
   - Verify data quality
   - Report errors/warnings

5. **Generate final report:**
   - Actual dataset sizes
   - Class distributions
   - Quality assessment

---

## ⚠️ Important Notes

### File Locations Must Be Exact

**URLs:**
- ✅ `data/datasets/urls/raw/mendeley_phishing.csv`
- ✅ `data/datasets/urls/raw/phishtank.csv`
- ✅ `data/datasets/urls/raw/tranco_top1m.csv` (already done)

**Logos:**
- ✅ `data/datasets/logos/raw/FlickrLogos-v2/` (folder with subdirectories)

### File Naming Must Be Exact

- Mendeley: Must be named `mendeley_phishing.csv` (not dataset.csv or phishing.csv)
- PhishTank: Must be named `phishtank.csv`
- FlickrLogos: Folder must be named `FlickrLogos-v2`

---

## 📊 Current Progress

| Dataset | Downloaded | Verified | Prepared | Validated |
|---------|------------|----------|----------|-----------|
| Tranco | ✅ | ✅ | ⏳ | ⏳ |
| Mendeley | ❌ | ❌ | ❌ | ❌ |
| PhishTank | ❌ | ❌ | ❌ | ❌ |
| FlickrLogos-32 | ❌ | ❌ | ❌ | ❌ |

**Overall:** 25% complete (1/4 datasets)

---

## 🎯 Waiting For

- [ ] Mendeley Phishing dataset
- [ ] PhishTank dataset
- [ ] FlickrLogos-32 dataset

**Once all 3 are downloaded and placed correctly, we can proceed with dataset preparation and validation.**

---

**Status:** Awaiting manual dataset downloads  
**Next:** User to download 3 datasets (~20-30 minutes)  
**Then:** Run preparation and validation scripts

