#!/usr/bin/env python3
"""
PhishGuard AI - Dataset Download Helper Script

This script provides download links and verification for URL datasets.
Some datasets require manual download due to authentication requirements.

Usage:
    python scripts/download_datasets.py

Author: PhishGuard AI Team
Date: December 2024
"""

import sys
from pathlib import Path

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

        # Create directories
        self.raw_urls_dir.mkdir(parents=True, exist_ok=True)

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
        print("   Total: ~20 MB")

        print("\n" + "="*70)

        # Mendeley
        self.print_mendeley_instructions()

        # PhishTank
        self.print_phishtank_instructions()

        # Tranco
        self.print_tranco_instructions()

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

    def print_download_summary(self):
        """Print download summary and next steps."""
        print("\n" + "="*70)
        print("DOWNLOAD SUMMARY")
        print("="*70)

        # Check status
        mendeley_exists = (self.raw_urls_dir / 'mendeley_phishing.csv').exists()
        phishtank_exists = (self.raw_urls_dir / 'phishtank.csv').exists()
        tranco_exists = (self.raw_urls_dir / 'tranco_top1m.csv').exists()

        print("\n📋 Download Checklist:")
        print(f"   {'✅' if mendeley_exists else '❌'} Mendeley Phishing (3 MB)")
        print(f"   {'✅' if phishtank_exists else '❌'} PhishTank URLs (2 MB)")
        print(f"   {'✅' if tranco_exists else '❌'} Tranco Top Sites (15 MB)")

        total_downloaded = sum([mendeley_exists, phishtank_exists, tranco_exists])

        print(f"\n📊 Status: {total_downloaded}/3 datasets downloaded")

        if total_downloaded == 3:
            print("\n✅ All datasets downloaded! Ready for preparation.")
            print("\n🚀 Next Steps:")
            print("   1. Run: python training/prepare_url_dataset.py")
            print("   2. Run: python training/validate_dataset.py")
        else:
            print("\n⏳ Please download the missing datasets following the instructions above.")
            print("\n❗ Manual downloads required due to:")
            print("   - Mendeley: Account authentication")
            print("   - PhishTank: Terms of service acceptance")
            print("   - Tranco: Direct download (simple)")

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

    print("\n🔒 SAFETY REMINDER:")
    print("   - Only download from official sources")
    print("   - Verify URLs before clicking")
    print("   - Do not visit live phishing sites")

    print("\n📞 If you need help with downloads:")
    print("   - Follow the detailed instructions above")
    print("   - Report any issues")

    print("\n" + "="*70)


if __name__ == '__main__':
    main()
