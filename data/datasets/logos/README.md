# Logo Datasets

This directory contains logo and phishing page image datasets for CLIP-based visual analysis.

## Directory Structure

```
logos/
├── raw/                    # Raw downloaded datasets
│   ├── FlickrLogos-v2/     # FlickrLogos-32 dataset
│   ├── fake_logos/         # Manually collected fake logos
│   └── phishing_pages/     # Phishing page screenshots
│
└── processed/              # Processed and split datasets
    ├── train/
    │   ├── legitimate/     # Real brand logos
    │   ├── fake/           # Fake/impersonated logos
    │   └── phishing_page/  # Phishing page screenshots
    ├── val/
    │   ├── legitimate/
    │   ├── fake/
    │   └── phishing_page/
    └── test/
        ├── legitimate/
        ├── fake/
        └── phishing_page/
```

## Raw Datasets

### FlickrLogos-32 (Required)
- **Size:** ~200 MB
- **Content:** 8,240 images, 32 logo classes
- **Download:** http://www.multimedia-computing.de/flickrlogos/
- **Save to:** `raw/FlickrLogos-v2/`

### Fake Logos (Manual Collection)
- **Size:** ~50-200 MB (varies)
- **Content:** Manually collected fake brand logos
- **Sources:** PhishTank screenshots, security awareness sites
- **Save to:** `raw/fake_logos/`

### Phishing Pages (Manual Collection)
- **Size:** ~50-200 MB (varies)
- **Content:** Screenshots of phishing websites
- **Sources:** Archived phishing sites, educational resources
- **Save to:** `raw/phishing_pages/`

## Processed Datasets

After running `python training/prepare_logo_dataset.py`, images are organized into:

- **train/** - Training set (70%)
- **val/** - Validation set (15%)
- **test/** - Test set (15%)

Each split contains three categories:
1. **legitimate/** - Real brand logos
2. **fake/** - Fake/impersonated logos
3. **phishing_page/** - Phishing page screenshots

## Target Dataset Size

- **Total:** ~10,000 images
- **Legitimate:** ~6,000 images (60%)
- **Fake:** ~3,000 images (30%)
- **Phishing Pages:** ~1,000 images (10%)

**Split:**
- Train: ~7,000 images (70%)
- Val: ~1,500 images (15%)
- Test: ~1,500 images (15%)

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- WebP (.webp)

## Data Collection Guidelines

### Safety (CRITICAL)
- ❌ **NEVER** visit live phishing sites
- ✅ Use archived/reported sites only
- ✅ Use PhishTank archived links
- ✅ No executable downloads

### Fake Logo Collection
1. Use PhishTank screenshots of reported sites
2. Search Google Images: "fake [brand] logo" (educational content)
3. Security awareness campaigns
4. Educational blogs

### Phishing Page Screenshots
1. Use Wayback Machine for archived phishing sites
2. PhishTank reported sites (archived snapshots)
3. Security training materials

## Data Quality

Datasets are validated to ensure:
- No duplicate images across splits (by filename)
- Supported file formats
- No corrupted images
- Proper organization

Run `python training/validate_dataset.py --type logo` to verify.

## Citation

**FlickrLogos-32:**
```
S. Romberg, L. G. Pueyo, R. Lienhart, and R. van Zwol.
"Scalable logo recognition in real-world images."
In ACM International Conference on Multimedia Retrieval (ICMR), 2011.
```

## Usage

These datasets are used for:
1. CLIP zero-shot evaluation
2. Brand logo identification
3. Fake logo detection
4. Phishing page visual analysis

See `../../training/evaluate_clip.py` for CLIP evaluation script.
