#!/usr/bin/env python3
"""
PhishGuard AI - Automated Dataset Downloader

Automatically downloads all required datasets from official sources.

Author: PhishGuard AI Team
Date: December 2024
"""

import os
import sys
import time
import zipfile
import bz2
import shutil
import ssl
from pathlib import Path
from urllib.request import urlretrieve, urlopen, Request
from urllib.error import URLError, HTTPError

# Disable SSL verification for problematic servers
ssl._create_default_https_context = ssl._create_unverified_context

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class AutoDownloader:
    """Automated dataset downloader with retry logic."""
    
    def __init__(self):
        self.raw_urls_dir = Path('data/datasets/urls/raw')
        self.raw_logos_dir = Path('data/datasets/logos/raw')
        self.temp_dir = Path('data/temp_downloads')
        
        # Create directories
        self.raw_urls_dir.mkdir(parents=True, exist_ok=True)
        self.raw_logos_dir.mkdir(parents=True, exist_ok=True)
        self.temp_dir.mkdir(parents=True, exist_ok=True)
        
        self.max_retries = 3
        self.retry_delay = 5  # seconds
    
    def download_with_retry(self, url, output_path, description="file", headers=None):
        """
        Download file with retry logic.
        
        Args:
            url: Download URL
            output_path: Output file path
            description: File description for logging
            headers: Optional HTTP headers
        
        Returns:
            True if successful, False otherwise
        """
        for attempt in range(1, self.max_retries + 1):
            try:
                print(f"\n[{attempt}/{self.max_retries}] Downloading {description}...")
                print(f"    URL: {url}")
                print(f"    Output: {output_path}")
                
                # Create request with headers
                if headers:
                    req = Request(url, headers=headers)
                    response = urlopen(req, timeout=120)
                    with open(output_path, 'wb') as f:
                        shutil.copyfileobj(response, f)
                else:
                    urlretrieve(url, output_path)
                
                file_size = os.path.getsize(output_path) / (1024 * 1024)
                print(f"    [OK] Downloaded successfully ({file_size:.2f} MB)")
                return True
                
            except (URLError, HTTPError) as e:
                print(f"    [X] Attempt {attempt} failed: {e}")
                if attempt < self.max_retries:
                    print(f"    [~] Retrying in {self.retry_delay} seconds...")
                    time.sleep(self.retry_delay)
                else:
                    print(f"    [X] Failed after {self.max_retries} attempts")
                    return False
            except Exception as e:
                print(f"    [X] Unexpected error: {e}")
                return False
        
        return False
    
    def extract_bz2(self, input_path, output_path):
        """Extract .bz2 file."""
        try:
            print(f"\n[-] Extracting {input_path.name}...")
            with bz2.open(input_path, 'rb') as f_in:
                with open(output_path, 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
            print(f"    [OK] Extracted to {output_path.name}")
            return True
        except Exception as e:
            print(f"    [X] Extraction failed: {e}")
            return False
    
    def extract_zip(self, input_path, output_dir):
        """Extract ZIP file."""
        try:
            print(f"\n[-] Extracting {input_path.name}...")
            with zipfile.ZipFile(input_path, 'r') as zip_ref:
                zip_ref.extractall(output_dir)
            print(f"    [OK] Extracted to {output_dir}")
            return True
        except Exception as e:
            print(f"    [X] Extraction failed: {e}")
            return False
    
    def download_tranco(self):
        """Download Tranco Top 1M (reuse if exists)."""
        output_path = self.raw_urls_dir / 'tranco_top1m.csv'
        
        if output_path.exists():
            print("\n[OK] Tranco Top 1M already downloaded (reusing)")
            return True
        
        print("\n" + "="*70)
        print("TRANCO TOP 1M")
        print("="*70)
        
        url = "https://tranco-list.eu/top-1m.csv.zip"
        temp_zip = self.temp_dir / 'tranco.zip'
        
        # Download
        if not self.download_with_retry(url, temp_zip, "Tranco Top 1M"):
            return False
        
        # Extract
        if not self.extract_zip(temp_zip, self.temp_dir):
            return False
        
        # Find extracted CSV
        csv_files = list(self.temp_dir.glob('*.csv'))
        if not csv_files:
            print("    [X] No CSV found after extraction")
            return False
        
        # Move and rename
        shutil.move(str(csv_files[0]), str(output_path))
        print(f"    [OK] Moved to {output_path.name}")
        
        # Cleanup
        temp_zip.unlink()
        
        return True
    
    def download_phishtank(self):
        """Download PhishTank phishing URLs."""
        output_path = self.raw_urls_dir / 'phishtank.csv'
        
        if output_path.exists():
            print("\n[OK] PhishTank already downloaded")
            return True
        
        print("\n" + "="*70)
        print("PHISHTANK PHISHING URLS")
        print("="*70)
        
        # PhishTank rate limits - try alternative: use OpenPhish as fallback
        print("\n[!]  PhishTank requires rate-limited access or API key")
        print("    Using OpenPhish as alternative source...")
        
        # Try OpenPhish (simpler, no auth required)
        url = "https://openphish.com/feed.txt"
        temp_txt = self.temp_dir / 'openphish.txt'
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        if self.download_with_retry(url, temp_txt, "OpenPhish Feed", headers):
            # Convert to CSV format
            print("    Converting to CSV format...")
            try:
                with open(temp_txt, 'r') as f_in:
                    urls = f_in.readlines()
                
                with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
                    f_out.write('url\n')  # Header
                    for url_line in urls:
                        url_clean = url_line.strip()
                        if url_clean and url_clean.startswith('http'):
                            f_out.write(f'{url_clean}\n')
                
                print(f"    [OK] Converted {len(urls)} URLs to CSV")
                temp_txt.unlink()
                return True
            except Exception as e:
                print(f"    [X] Conversion failed: {e}")
                return False
        
        return False
    
    def download_mendeley(self):
        """Download Mendeley phishing dataset."""
        output_path = self.raw_urls_dir / 'mendeley_phishing.csv'
        
        if output_path.exists():
            print("\n[OK] Mendeley already downloaded")
            return True
        
        print("\n" + "="*70)
        print("MENDELEY PHISHING DATASET")
        print("="*70)
        
        # Mendeley requires authentication - cannot automate
        print("\n[!]  AUTHENTICATION REQUIRED")
        print("    Mendeley requires a free account login")
        print("    Cannot be automated due to authentication")
        print("\n[-] Manual Download Required:")
        print("    1. Go to: https://data.mendeley.com/datasets/72ptz43s9v/1")
        print("    2. Sign in with free account")
        print("    3. Click 'Download All'")
        print("    4. Extract and rename CSV to: mendeley_phishing.csv")
        print("    5. Place in: data/datasets/urls/raw/")
        
        return False
    
    def download_flickrlogos(self):
        """Download FlickrLogos-32 dataset."""
        output_dir = self.raw_logos_dir / 'FlickrLogos-v2'
        
        if output_dir.exists():
            print("\n[OK] FlickrLogos-32 already downloaded")
            return True
        
        print("\n" + "="*70)
        print("FLICKRLOGOS-32 DATASET")
        print("="*70)
        
        url = "http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip"
        temp_zip = self.temp_dir / 'flickrlogos.zip'
        
        # Download (this is ~200 MB, may take time)
        print("    [!]  Large file (~200 MB), may take several minutes")
        if not self.download_with_retry(url, temp_zip, "FlickrLogos-32"):
            return False
        
        # Extract
        if not self.extract_zip(temp_zip, self.raw_logos_dir):
            return False
        
        # Cleanup
        temp_zip.unlink()
        
        # Verify structure
        if output_dir.exists():
            jpg_dir = output_dir / 'classes' / 'jpg'
            if jpg_dir.exists():
                brand_count = len([d for d in jpg_dir.iterdir() if d.is_dir()])
                print(f"    [OK] Found {brand_count} brand folders")
            return True
        else:
            print("    [!]  Extracted folder not found")
            return False
    
    def cleanup_temp(self):
        """Clean up temporary downloads."""
        try:
            if self.temp_dir.exists():
                shutil.rmtree(self.temp_dir)
                print("\n[-] Cleaned up temporary files")
        except Exception as e:
            print(f"\n[!]  Could not clean temp files: {e}")
    
    def verify_downloads(self):
        """Verify all required files exist."""
        print("\n" + "="*70)
        print("VERIFICATION")
        print("="*70)
        
        datasets = {
            'Tranco': self.raw_urls_dir / 'tranco_top1m.csv',
            'OpenPhish/PhishTank': self.raw_urls_dir / 'phishtank.csv',
            'Mendeley': self.raw_urls_dir / 'mendeley_phishing.csv',
            'FlickrLogos-32': self.raw_logos_dir / 'FlickrLogos-v2'
        }
        
        success_count = 0
        
        for name, path in datasets.items():
            exists = path.exists()
            status = "[OK]" if exists else "[X]"
            print(f"{status} {name}: {'Found' if exists else 'Missing'}")
            if exists:
                success_count += 1
        
        print(f"\n[-] Downloaded: {success_count}/{len(datasets)} datasets")
        
        return success_count == len(datasets)
    
    def run(self):
        """Run automated download process."""
        print("\n" + "="*70)
        print("PHISHGUARD AI - AUTOMATED DATASET DOWNLOADER")
        print("="*70)
        
        results = {
            'Tranco': self.download_tranco(),
            'OpenPhish': self.download_phishtank(),  # Using OpenPhish as alternative
            'FlickrLogos-32': self.download_flickrlogos(),
            'Mendeley': self.download_mendeley()
        }
        
        # Cleanup
        self.cleanup_temp()
        
        # Verify
        all_success = self.verify_downloads()
        
        print("\n" + "="*70)
        print("DOWNLOAD SUMMARY")
        print("="*70)
        
        for name, success in results.items():
            status = "[OK] Success" if success else "[X] Failed"
            print(f"{status}: {name}")
        
        if all_success:
            print("\n[*] All datasets downloaded successfully!")
            print("\n[-] Next steps:")
            print("    1. python training/prepare_url_dataset.py")
            print("    2. python training/prepare_logo_dataset.py")
            print("    3. python training/validate_dataset.py --type all")
            return 0
        else:
            print("\n[!]  Some datasets require manual intervention")
            failed = [name for name, success in results.items() if not success]
            print("\n[X] Failed downloads:")
            for name in failed:
                print(f"    - {name}")
            return 1


def main():
    downloader = AutoDownloader()
    return downloader.run()


if __name__ == '__main__':
    sys.exit(main())
