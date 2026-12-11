# PhishGuard AI - Manual Download Guide

**Status:** 1/4 datasets downloaded automatically  
**Action Required:** Please download 3 remaining datasets manually

---

## ✅ Already Downloaded

- **Tranco Top 1M** (15 MB, 1,000,000 domains) ✅

---

## ⏳ Manual Downloads Required (3 datasets)

### 1. MENDELEY PHISHING DATASET (3 MB) - REQUIRED

**Why Manual:** Requires free Mendeley account authentication

**Step-by-Step Instructions:**

1. **Go to the dataset page:**
   ```
   https://data.mendeley.com/datasets/72ptz43s9v/1
   ```

2. **Sign in to Mendeley:**
   - If you don't have an account, click "Sign Up" (free)
   - Enter your email and create password
   - Verify your email

3. **Download the dataset:**
   - Once logged in, return to: https://data.mendeley.com/datasets/72ptz43s9v/1
   - Click the **"Download All"** button
   - File will download as a ZIP archive

4. **Extract and prepare:**
   - Extract the ZIP file
   - Look for a CSV file (likely named `dataset_full.csv`, `phishing_dataset.csv`, or similar)
   - **Rename it to:** `mendeley_phishing.csv`

5. **Place in correct location:**
   - Save to: `data/datasets/urls/raw/mendeley_phishing.csv`
   - Full path: `C:\Users\shubh\OneDrive\Documents\PhishURL\PhishGuard-AI\data\datasets\urls\raw\mendeley_phishing.csv`

**Expected File Format:**
```csv
URL,Label
http://phishing-site.com,phishing
https://www.google.com,legitimate
```

**Verification:**
- File size: ~1-5 MB
- Should contain ~10,000 URLs
- Has two columns: URL and Label

---

### 2. PHISHTANK PHISHING URLS (2 MB) - REQUIRED

**Why Manual:** Requires ToS acceptance or manual download

**Step-by-Step Instructions:**

1. **Go to PhishTank data page:**
   ```
   https://data.phishtank.com/data/online-valid.csv.bz2
   ```

2. **Alternative if direct link doesn't work:**
   - Go to: https://www.phishtank.com/developer_info.php
   - Scroll to "Public Data Feed"
   - Click on the CSV download link
   - You may need to accept Terms of Service

3. **Download the file:**
   - File will be: `online-valid.csv.bz2` (compressed)
   - Size: ~2 MB

4. **Extract the .bz2 file:**
   - **Windows:** Use 7-Zip (download from https://www.7-zip.org/ if not installed)
   - Right-click file → 7-Zip → Extract Here
   - Or use: `7z e online-valid.csv.bz2`

5. **Rename and place:**
   - Rename extracted CSV to: `phishtank.csv`
   - Save to: `data/datasets/urls/raw/phishtank.csv`
   - Full path: `C:\Users\shubh\OneDrive\Documents\PhishURL\PhishGuard-AI\data\datasets\urls\raw\phishtank.csv`

**Expected File Format:**
```csv
phish_id,url,phish_detail_url,submission_time,verified,verification_time,online,target
12345,http://phishing-site.com,...
```

**Verification:**
- File size: ~2-5 MB
- Should contain ~15,000-20,000 URLs
- Has multiple columns including `url`

---

### 3. FLICKRLOGOS-32 DATASET (200 MB) - REQUIRED

**Why Manual:** Large file, direct download required

**Step-by-Step Instructions:**

1. **Go to the dataset webpage:**
   ```
   http://www.multimedia-computing.de/flickrlogos/
   ```

2. **Alternative direct download link:**
   ```
   http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip
   ```

3. **Download the ZIP file:**
   - File: `FlickrLogos-v2.zip`
   - Size: ~200 MB
   - **This may take 5-10 minutes depending on your internet speed**

4. **Extract the ZIP file:**
   - Extract to a temporary location first
   - You should get a folder named `FlickrLogos-v2`

5. **Place in correct location:**
   - Move the entire `FlickrLogos-v2` folder to:
   - `data/datasets/logos/raw/FlickrLogos-v2/`
   - Full path: `C:\Users\shubh\OneDrive\Documents\PhishURL\PhishGuard-AI\data\datasets\logos\raw\FlickrLogos-v2\`

**Expected Directory Structure:**
```
FlickrLogos-v2/
├── classes/
│   └── jpg/
│       ├── Adidas/
│       │   ├── image001.jpg
│       │   └── ...
│       ├── Apple/
│       ├── BMW/
│       └── ... (32 brand folders)
├── flickr_logos_27_dataset_images/
└── ...
```

**Verification:**
- Folder contains subdirectories: `classes/jpg/`
- 32 brand folders inside `classes/jpg/`
- Total images: ~8,240 JPG files
- Each brand folder contains multiple logo images

---

## 📋 Download Checklist

Please check off as you complete each download:

- [ ] **Mendeley Phishing** (3 MB)
  - File: `data/datasets/urls/raw/mendeley_phishing.csv`
  
- [ ] **PhishTank** (2 MB)
  - File: `data/datasets/urls/raw/phishtank.csv`
  
- [x] **Tranco** (15 MB) ✅ Already downloaded
  - File: `data/datasets/urls/raw/tranco_top1m.csv`
  
- [ ] **FlickrLogos-32** (200 MB)
  - Folder: `data/datasets/logos/raw/FlickrLogos-v2/`

---

## 🔍 Verification Script

After downloading all datasets, run this command to verify:

```powershell
python scripts/download_datasets.py
```

This will check:
- All files exist in correct locations
- File sizes are reasonable
- Basic file format validation

---

## ⏰ Estimated Time

- **Mendeley:** 5-10 minutes (account creation + download)
- **PhishTank:** 5 minutes (download + extract)
- **FlickrLogos-32:** 10-15 minutes (large download)
- **Total:** ~20-30 minutes

---

## 🔒 Safety Reminders

1. **Only download from official sources** (URLs listed above)
2. **Verify URLs before clicking** (match exactly with this guide)
3. **Do not visit live phishing sites** (all datasets contain URLs only, not live sites)
4. **Scan files if concerned** (optional: run antivirus scan on downloads)

---

## ❓ Troubleshooting

### Mendeley Account Issues
- **Problem:** Can't create account
- **Solution:** Use institutional email if available, or personal email
- **Alternative:** Try different browser

### PhishTank Download Fails
- **Problem:** 403 Forbidden error
- **Solution:** Try alternative link from phishtank.com/developer_info.php
- **Alternative:** May need to register for free account

### FlickrLogos Download Slow
- **Problem:** 200 MB is taking too long
- **Solution:** This is normal for large files, be patient
- **Alternative:** Try download during off-peak hours

### .bz2 Extraction Issues
- **Problem:** Can't extract .bz2 file
- **Solution:** Install 7-Zip from https://www.7-zip.org/
- **Alternative:** Use online .bz2 extractor (verify trustworthy source first)

---

## 🚀 Next Steps After Download

Once all 4 datasets are downloaded:

1. **Verify downloads:**
   ```powershell
   python scripts/download_datasets.py
   ```

2. **Prepare URL dataset:**
   ```powershell
   python training/prepare_url_dataset.py
   ```

3. **Prepare logo dataset:**
   ```powershell
   python training/prepare_logo_dataset.py
   ```

4. **Validate datasets:**
   ```powershell
   python training/validate_dataset.py --type all
   ```

5. **Review results** and confirm ready for Phase 3

---

## 📞 Need Help?

If you encounter issues:
1. Check the error message carefully
2. Verify file paths match exactly
3. Ensure files are not corrupted (re-download if needed)
4. Report specific error messages for assistance

---

**Current Status:** 1/4 downloaded  
**Action Required:** Download 3 remaining datasets following instructions above  
**Estimated Time:** 20-30 minutes  

---

Good luck with the downloads! Let me know when complete, and I'll run the preparation scripts.
