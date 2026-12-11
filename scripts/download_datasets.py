#!/usr/bin/env python3
"""
PhishGuard AI - Dataset Download Helper Script

This script provides download links and verification for datasets.
Some datasets require manual download due to authentication requirements.

Usage:
    python scripts/download_datasets.py

Author: PhishGuard AI Team
Date: December 2024
"""

import os
import sys
from pathlib import Path
import hashlib

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class DatasetDownloader:
    """
    Dataset download helper and verification.
    """
    
    def __init__(self):
        """Initialize the downloader."""
        self.raw_urls_dir = Path('data/datasets/urls/raw')
        self.raw_logos_dir = Path('data/datasets/logos/raw')
        
        # Create directories
        self.raw_urls_dir.mkdir(parents=True, exist_ok=True)
        self.raw_logos_dir.mkdir(parents=True, exist_ok=True)
    
    def print_download_instructions(self):
        """
        Print download instructions for all required datasets.
        """
        print("\n" + "="*70)
        print("PhishGuard AI - Dataset Download Instructions")
        print("="*70)
        
        print("\n📋 Approved Datasets to Download:")
        print("   1. Mendeley Phishing URLs (3 MB)")
        print("   2. PhishTank URLs (2 MB)")
        print("   3. Tranco Top Sites (15 MB)")
        print("   4. FlickrLogos-32 (200 MB)")
        print("   Total: ~220 MB")
        
        print("\n" + "="*70)
        
        # Mendeley
        self.print_mendeley_instructions()
        
        # PhishTank
        self.print_phishtank_instructions()
        
        # Tranco
        self.print_tranco_instructions()
        
        # FlickrLogos-32
        self.print_flickrlogos_instructions()
        
        # Summary
        self.print_download_summary()
    
    def print_mendeley_instructions(self):
        """Print Mendeley download instructions."""
        print("\n" + "="*70)
        print("1. MENDELEY PHISHING DATASET (3 MB)")
        print("="*70)
        
        print("\n⚠️  REQUIRES MANUAL DOWNLOAD (Free Mendeley account)")
        
        print("\n📥 Download Steps:")
        print("   1. Go to: https://data.mendeley.com/datasets/72ptz43s9v/1")
        print("   2. Click 'Sign In' (create free account if needed)")
        print("   3. Click 'Download All' button")
        print("   4. Extract the ZIP file")
        print("   5. Find the CSV file (likely named 'dataset_full.csv' or similar)")
        print("   6. Rename to: mendeley_phishing.csv")
        print("   7. Save to: data/datasets/urls/raw/mendeley_phishing.csv")
        
        print("\n📊 Expected Content:")
        print("   - Columns: URL, Label")
        print("   - ~10,000 URLs (5,000 phishing + 5,000 legitimate)")
        
        print("\n📄 Citation:")
        print("   Vrbančič, G., Fister Jr., I., & Podgorelec, V. (2020).")
        print("   Datasets for phishing websites detection. Mendeley Data, V1.")
        print("   https://doi.org/10.17632/72ptz43s9v.1")
        
        # Check if already downloaded
        mendeley_file = self.raw_urls_dir / 'mendeley_phishing.csv'
        if mendeley_file.exists():
            print(f"\n✅ STATUS: File already exists at {mendeley_file}")
            print(f"   Size: {mendeley_file.stat().st_size / 1024:.1f} KB")
        else:
            print(f"\n❌ STATUS: Not downloaded yet")
    
    def print_phishtank_instructions(self):
        """Print PhishTank download instructions."""
        print("\n" + "="*70)
        print("2. PHISHTANK PHISHING URLS (2 MB)")
        print("="*70)
        
        print("\n✅ NO REGISTRATION REQUIRED (but API key recommended)")
        
        print("\n📥 Option A: Direct Download (Simple)")
        print("   1. Go to: https://data.phishtank.com/data/online-valid.csv.bz2")
        print("   2. Download will start automatically")
        print("   3. Extract the .bz2 file (use 7-Zip on Windows)")
        print("   4. Rename to: phishtank.csv")
        print("   5. Save to: data/datasets/urls/raw/phishtank.csv")
        
        print("\n📥 Option B: Register for API (Recommended for updates)")
        print("   1. Go to: https://www.phishtank.com/register.php")
        print("   2. Create free account")
        print("   3. Get API key from: https://www.phishtank.com/api_info.php")
        print("   4. Use API for future automated downloads")
        
        print("\n📊 Expected Content:")
        print("   - Columns: phish_id, url, submission_time, verified, online, target")
        print("   - ~15,000-20,000 active phishing URLs")
        
        print("\n📄 Citation:")
        print("   PhishTank data provided by OpenDNS.")
        print("   https://www.phishtank.com/")
        print("   License: CC BY-SA 2.5")
        
        # Check if already downloaded
        phishtank_file = self.raw_urls_dir / 'phishtank.csv'
        if phishtank_file.exists():
            print(f"\n✅ STATUS: File already exists at {phishtank_file}")
            print(f"   Size: {phishtank_file.stat().st_size / 1024:.1f} KB")
        else:
            print(f"\n❌ STATUS: Not downloaded yet")
    
    def print_tranco_instructions(self):
        """Print Tranco download instructions."""
        print("\n" + "="*70)
        print("3. TRANCO TOP SITES (15 MB)")
        print("="*70)
        
        print("\n✅ NO REGISTRATION REQUIRED")
        
        print("\n📥 Download Steps:")
        print("   1. Go to: https://tranco-list.eu/top-1m.csv.zip")
        print("   2. Download will start automatically")
        print("   3. Extract the ZIP file")
        print("   4. Rename CSV to: tranco_top1m.csv")
        print("   5. Save to: data/datasets/urls/raw/tranco_top1m.csv")
        
        print("\n📊 Expected Content:")
        print("   - Columns: rank, domain")
        print("   - 1,000,000 domains")
        print("   - We'll use top 50,000 for benign URLs")
        
        print("\n📄 Citation:")
        print("   Le Pochat, V., et al. (2019).")
        print("   Tranco: A Research-Oriented Top Sites Ranking.")
        print("   NDSS 2019.")
        
        # Check if already downloaded
        tranco_file = self.raw_urls_dir / 'tranco_top1m.csv'
        if tranco_file.exists():
            print(f"\n✅ STATUS: File already exists at {tranco_file}")
            print(f"   Size: {tranco_file.stat().st_size / 1024 / 1024:.1f} MB")
        else:
            print(f"\n❌ STATUS: Not downloaded yet")
    
    def print_flickrlogos_instructions(self):
        """Print FlickrLogos-32 download instructions."""
        print("\n" + "="*70)
        print("4. FLICKRLOGOS-32 DATASET (200 MB)")
        print("="*70)
        
        print("\n✅ NO REGISTRATION REQUIRED")
        
        print("\n📥 Download Steps:")
        print("   1. Go to: http://www.multimedia-computing.de/flickrlogos/")
        print("   2. Scroll to 'Download' section")
        print("   3. Click: FlickrLogos-v2.zip (~200 MB)")
        print("   4. Or use direct link:")
        print("      http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip")
        print("   5. Extract the ZIP file")
        print("   6. Place extracted folder at:")
        print("      data/datasets/logos/raw/FlickrLogos-v2/")
        
        print("\n📊 Expected Content:")
        print("   - 32 logo classes (Adidas, Apple, BMW, etc.)")
        print("   - 8,240 logo images")
        print("   - Structure: FlickrLogos-v2/classes/jpg/[brand]/")
        
        print("\n📄 Citation:")
        print("   Romberg, S., et al. (2011).")
        print("   Scalable logo recognition in real-world images.")
        print("   ACM ICMR 2011.")
        
        # Check if already downloaded
        flickr_dir = self.raw_logos_dir / 'FlickrLogos-v2'
        if flickr_dir.exists():
            print(f"\n✅ STATUS: Directory exists at {flickr_dir}")
            # Count images
            jpg_dir = flickr_dir / 'classes' / 'jpg'
            if jpg_dir.exists():
                image_count = len(list(jpg_dir.rglob('*.jpg')))
                print(f"   Images found: {image_count}")
        else:
            print(f"\n❌ STATUS: Not downloaded yet")
    
    def print_download_summary(self):
        """Print download summary and next steps."""
        print("\n" + "="*70)
        print("DOWNLOAD SUMMARY")
        print("="*70)
        
        # Check status
        mendeley_exists = (self.raw_urls_dir / 'mendeley_phishing.csv').exists()
        phishtank_exists = (self.raw_urls_dir / 'phishtank.csv').exists()
        tranco_exists = (self.raw_urls_dir / 'tranco_top1m.csv').exists()
        flickr_exists = (self.raw_logos_dir / 'FlickrLogos-v2').exists()
        
        print("\n📋 Download Checklist:")
        print(f"   {'✅' if mendeley_exists else '❌'} Mendeley Phishing (3 MB)")
        print(f"   {'✅' if phishtank_exists else '❌'} PhishTank URLs (2 MB)")
        print(f"   {'✅' if tranco_exists else '❌'} Tranco Top Sites (15 MB)")
        print(f"   {'✅' if flickr_exists else '❌'} FlickrLogos-32 (200 MB)")
        
        total_downloaded = sum([mendeley_exists, phishtank_exists, tranco_exists, flickr_exists])
        
        print(f"\n📊 Status: {total_downloaded}/4 datasets downloaded")
        
        if total_downloaded == 4:
            print("\n✅ All datasets downloaded! Ready for preparation.")
            print("\n🚀 Next Steps:")
            print("   1. Run: python training/prepare_url_dataset.py")
            print("   2. Run: python training/prepare_logo_dataset.py")
            print("   3. Run: python training/validate_dataset.py --type all")
        else:
            print("\n⏳ Please download the missing datasets following the instructions above.")
            print("\n❗ Manual downloads required due to:")
            print("   - Mendeley: Account authentication")
            print("   - PhishTank: Terms of service acceptance")
            print("   - Tranco: Direct download (simple)")
            print("   - FlickrLogos: Direct download (simple)")
        
        print("\n" + "="*70)
    
    def verify_downloads(self):
        """
        Verify downloaded files.
        """
        print("\n" + "="*70)
        print("Verifying Downloaded Datasets")
        print("="*70)
        
        all_good = True
        
        # Mendeley
        mendeley_file = self.raw_urls_dir / 'mendeley_phishing.csv'
        if mendeley_file.exists():
            size_kb = mendeley_file.stat().st_size / 1024
            print(f"\n✅ Mendeley: Found ({size_kb:.1f} KB)")
            
            # Basic validation
            try:
                with open(mendeley_file, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                    print(f"   Lines: {len(lines)}")
                    if len(lines) > 1:
                        print(f"   Header: {lines[0].strip()}")
            except Exception as e:
                print(f"   ⚠️  Error reading file: {e}")
                all_good = False
        else:
            print(f"\n❌ Mendeley: Not found")
            all_good = False
        
        # PhishTank
        phishtank_file = self.raw_urls_dir / 'phishtank.csv'
        if phishtank_file.exists():
            size_kb = phishtank_file.stat().st_size / 1024
            print(f"\n✅ PhishTank: Found ({size_kb:.1f} KB)")
            
            try:
                with open(phishtank_file, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                    print(f"   Lines: {len(lines)}")
                    if len(lines) > 1:
                        print(f"   Header: {lines[0].strip()}")
            except Exception as e:
                print(f"   ⚠️  Error reading file: {e}")
                all_good = False
        else:
            print(f"\n❌ PhishTank: Not found")
            all_good = False
        
        # Tranco
        tranco_file = self.raw_urls_dir / 'tranco_top1m.csv'
        if tranco_file.exists():
            size_mb = tranco_file.stat().st_size / 1024 / 1024
            print(f"\n✅ Tranco: Found ({size_mb:.1f} MB)")
            
            try:
                with open(tranco_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    print(f"   Lines: {len(lines):,}")
            except Exception as e:
                print(f"   ⚠️  Error reading file: {e}")
                all_good = False
        else:
            print(f"\n❌ Tranco: Not found")
            all_good = False
        
        # FlickrLogos
        flickr_dir = self.raw_logos_dir / 'FlickrLogos-v2'
        if flickr_dir.exists():
            print(f"\n✅ FlickrLogos-32: Found")
            
            jpg_dir = flickr_dir / 'classes' / 'jpg'
            if jpg_dir.exists():
                brands = list(jpg_dir.iterdir())
                print(f"   Brands: {len([b for b in brands if b.is_dir()])}")
                
                image_count = len(list(jpg_dir.rglob('*.jpg')))
                print(f"   Images: {image_count}")
                
                if image_count < 1000:
                    print(f"   ⚠️  Warning: Expected ~8,240 images, found {image_count}")
                    all_good = False
            else:
                print(f"   ⚠️  Warning: Expected structure not found")
                all_good = False
        else:
            print(f"\n❌ FlickrLogos-32: Not found")
            all_good = False
        
        print("\n" + "="*70)
        
        if all_good:
            print("✅ All datasets verified! Ready for preparation.")
            return True
        else:
            print("⚠️  Some datasets missing or incomplete.")
            return False


def main():
    """
    Main entry point.
    """
    downloader = DatasetDownloader()
    
    # Print instructions
    downloader.print_download_instructions()
    
    print("\n\n")
    
    # Verify what's downloaded
    downloader.verify_downloads()
    
    print("\n" + "="*70)
    print("IMPORTANT NOTES")
    print("="*70)
    print("\n⚠️  Some datasets require MANUAL download:")
    print("   - Mendeley: Account required (free)")
    print("   - PhishTank: ToS acceptance")
    print("   - Tranco: Direct download")
    print("   - FlickrLogos: Direct download")
    
    print("\n🔒 SAFETY REMINDER:")
    print("   - Only download from official sources")
    print("   - Verify URLs before clicking")
    print("   - Do not visit live phishing sites")
    
    print("\n📞 If you need help with downloads:")
    print("   - Follow the detailed instructions above")
    print("   - Check data/datasets/DOWNLOAD_INSTRUCTIONS.md")
    print("   - Report any issues")
    
    print("\n" + "="*70)


if __name__ == '__main__':
    main()
