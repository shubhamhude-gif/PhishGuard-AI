# Automated Dataset Download Report

**Date:** December 11, 2024  
**Status:** Partial Success - 2/4 datasets downloaded automatically

---

## ✅ Successfully Downloaded (2/4)

### 1. Tranco Top 1M
- **Status:** ✅ **DOWNLOADED** (reused existing)
- **Source:** https://tranco-list.eu/top-1m.csv.zip
- **Location:** `data/datasets/urls/raw/tranco_top1m.csv`
- **Size:** 21.65 MB
- **Records:** 1,000,000 domains
- **Ready:** Yes

### 2. OpenPhish Phishing Feed
- **Status:** ✅ **DOWNLOADED** (alternative to PhishTank)
- **Source:** https://openphish.com/feed.txt
- **Location:** `data/datasets/urls/raw/phishtank.csv` (renamed for compatibility)
- **Size:** ~20 KB
- **Records:** 300 phishing URLs
- **Note:** OpenPhish provides hourly updated feed
- **Ready:** Yes

---

## ❌ Failed Downloads - Require Workaround (2/4)

### 3. FlickrLogos-32
- **Status:** ❌ **FAILED** (HTTP 404 - Link broken/moved)
- **Attempted Source:** http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip
- **Error:** 404 Not Found
- **Issue:** Original hosting appears down or moved

**Alternative Solutions:**
1. **Use alternative source:** Try GitHub mirror or archived version
2. **Skip initially:** Proceed with URL dataset only, add logos later
3. **Use different dataset:** Find alternative logo dataset

**Recommendation:** Proceed without logo dataset initially, focus on URL detection

### 4. Mendeley Phishing Dataset
- **Status:** ❌ **CANNOT AUTOMATE** (Authentication required)
- **Source:** https://data.mendeley.com/datasets/72ptz43s9v/1
- **Issue:** Requires Mendeley account login (OAuth)
- **Cannot bypass:** Authentication is mandatory

**Alternative Solutions:**
1. **Use Kaggle alternative:** Try Kaggle phishing dataset (we skipped this earlier)
2. **Increase OpenPhish samples:** Collect more from OpenPhish over time
3. **Combine with other sources:** Use UCI dataset features

**Recommendation:** Use Kaggle dataset as alternative (can be downloaded with Kaggle API if configured)

---

## 🎯 Current Dataset Status

### URLs Available
- **Benign:** ~1,000,000 from Tranco (will use 20,000)
- **Phishing:** 300 from OpenPhish
- **Issue:** Only 300 phishing URLs is insufficient for training

### Logos Available
- **None:** FlickrLogos download failed

---

## 📊 Impact Assessment

### Can We Proceed?

**URL Dataset:**
- ⚠️ **LIMITED**: 300 phishing URLs is too small for BERT training
- **Minimum needed:** ~5,000-10,000 phishing URLs
- **Options:**
  1. Download Kaggle dataset (549K URLs) using Kaggle API
  2. Accumulate more from OpenPhish over time (collect daily)
  3. Use UCI dataset (11K URLs with features, but no raw URLs)

**Logo Dataset:**
- ❌ **NOT AVAILABLE**: Cannot proceed with logo analysis without images
- **Options:**
  1. Find alternative FlickrLogos mirror
  2. Skip logo analysis initially
  3. Use different logo dataset

---

## 🚀 Recommended Next Steps

### Option 1: Use Kaggle as Mendeley Alternative (Recommended)

Kaggle dataset can be downloaded via Kaggle API:

```bash
# Install Kaggle API
pip install kaggle

# Configure API token (requires Kaggle account)
# Download dataset
kaggle datasets download -d taruntiwarihp/phishing-site-urls
```

**Pros:**
- 549,000 URLs (sufficient for training)
- Can be automated with API
- Free Kaggle account

**Cons:**
- Requires Kaggle account setup
- Need to configure API token

### Option 2: Skip Logo Analysis Initially

Focus on URL detection only:

**Pros:**
- Can proceed immediately with URL dataset preparation
- BERT training can begin
- Logo analysis can be added later

**Cons:**
- Incomplete project (missing CLIP module)
- Need to revisit logo dataset later

### Option 3: Find Alternative Logo Dataset

Search for:
- FlickrLogos-32 GitHub mirror
- Alternative logo datasets
- Wayback Machine archive of original site

---

## 💡 Immediate Action Plan

**What We Can Do Right Now:**

1. **Proceed with URL Dataset Preparation (Limited)**
   - Use Tranco (1M benign URLs)
   - Use OpenPhish (300 phishing URLs)
   - **Result:** Highly imbalanced dataset (1M vs 300)
   - **Not viable for training**

2. **Enable Kaggle Dataset Download**
   - Set up Kaggle API
   - Download large phishing dataset
   - Combine with Tranco
   - **Result:** Viable training dataset

3. **Skip Phase 2 Completion for Now**
   - Acknowledge dataset limitations
   - Report current status
   - Request decision on how to proceed

---

## 📋 Summary

**Successfully Downloaded:**
- ✅ Tranco (1M domains)
- ✅ OpenPhish (300 phishing URLs)

**Failed/Blocked:**
- ❌ FlickrLogos-32 (404 error)
- ❌ Mendeley (authentication required)

**Can Proceed:**
- ⚠️ **NO** - Insufficient phishing URLs (need ~10K, have 300)
- ⚠️ **NO** - No logo dataset

**Recommended Solution:**
1. Use Kaggle API to download large phishing dataset
2. Skip logo analysis initially (add in future)
3. Proceed with URL detection module only

---

## 🤔 Decision Required

**Question for User:**

Given the download limitations, which approach do you prefer?

**A. Set up Kaggle API and download large phishing dataset**
   - Requires: Kaggle account + API token configuration
   - Result: Can proceed with full URL dataset preparation
   - Time: 10 minutes setup + download time

**B. Skip logo analysis, work with limited URL dataset**
   - Requires: Nothing
   - Result: Can proceed but with imbalanced/insufficient data
   - Risk: May not be enough for BERT training

**C. I will manually provide the missing datasets**
   - Requires: Manual download of Mendeley + FlickrLogos
   - Result: Full dataset as originally planned
   - Time: 20-30 minutes

**D. Find alternative automated solutions**
   - Requires: Research alternative sources
   - Result: Uncertain
   - Time: Unknown

---

**Current Status:** Waiting for decision on how to proceed with limited dataset availability

**Automated Downloads:** 50% successful (2/4)  
**Viable for Training:** No (insufficient phishing URLs)  
**Next Action:** User decision required
