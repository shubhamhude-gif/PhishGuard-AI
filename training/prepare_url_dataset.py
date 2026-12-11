#!/usr/bin/env python3
"""
PhishGuard AI - URL Dataset Preparation Script

This script downloads, cleans, and prepares URL datasets for BERT training.

Datasets processed:
- PhishTank phishing URLs
- Mendeley phishing dataset
- Tranco legitimate domains
- (Optional) Kaggle phishing dataset

Output:
- data/datasets/urls/processed/train.csv
- data/datasets/urls/processed/val.csv
- data/datasets/urls/processed/test.csv

Usage:
    python training/prepare_url_dataset.py [--download] [--clean] [--split]

Author: PhishGuard AI Team
Date: December 2024
"""

import argparse
import csv
import os
import re
import sys
from pathlib import Path
from typing import List, Tuple, Dict
from urllib.parse import urlparse
import hashlib

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class URLDatasetPreparator:
    """
    URL dataset preparation and processing.
    """
    
    def __init__(self, raw_dir='data/datasets/urls/raw', 
                 processed_dir='data/datasets/urls/processed'):
        """
        Initialize the dataset preparator.
        
        Args:
            raw_dir: Directory for raw downloaded datasets
            processed_dir: Directory for processed datasets
        """
        self.raw_dir = Path(raw_dir)
        self.processed_dir = Path(processed_dir)
        
        # Create directories if they don't exist
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        self.phishing_urls = []
        self.benign_urls = []
        self.all_urls = []
    
    def download_phishtank(self, api_key=None):
        """
        Download PhishTank dataset.
        
        Note: This is a placeholder. Actual implementation requires:
        1. PhishTank API key (register at https://www.phishtank.com/)
        2. requests library for HTTP downloads
        3. Rate limiting respect
        
        Args:
            api_key: PhishTank API key (optional for public feed)
        """
        print("\n" + "="*70)
        print("PhishTank Dataset Download")
        print("="*70)
        
        print("\n⚠️  PhishTank download requires:")
        print("   1. Register at https://www.phishtank.com/")
        print("   2. Obtain API key (free)")
        print("   3. Use API or download CSV manually")
        
        print("\n📥 Manual Download:")
        print("   URL: https://data.phishtank.com/data/online-valid.csv")
        print("   Save to: data/datasets/urls/raw/phishtank.csv")
        
        # Check if already downloaded
        phishtank_file = self.raw_dir / 'phishtank.csv'
        if phishtank_file.exists():
            print(f"\n✅ PhishTank data already exists: {phishtank_file}")
            return True
        else:
            print(f"\n❌ PhishTank data not found: {phishtank_file}")
            print("   Please download manually and re-run this script.")
            return False
    
    def download_mendeley(self):
        """
        Download Mendeley phishing dataset.
        
        Note: Requires manual download from:
        https://data.mendeley.com/datasets/72ptz43s9v/1
        """
        print("\n" + "="*70)
        print("Mendeley Phishing Dataset Download")
        print("="*70)
        
        print("\n📥 Manual Download:")
        print("   URL: https://data.mendeley.com/datasets/72ptz43s9v/1")
        print("   Registration required (free)")
        print("   Save CSV file to: data/datasets/urls/raw/mendeley_phishing.csv")
        
        mendeley_file = self.raw_dir / 'mendeley_phishing.csv'
        if mendeley_file.exists():
            print(f"\n✅ Mendeley data already exists: {mendeley_file}")
            return True
        else:
            print(f"\n❌ Mendeley data not found: {mendeley_file}")
            print("   Please download manually and re-run this script.")
            return False
    
    def download_tranco(self):
        """
        Download Tranco top sites list.
        
        Note: Can be automated with requests library.
        """
        print("\n" + "="*70)
        print("Tranco Top Sites Download")
        print("="*70)
        
        print("\n📥 Manual Download:")
        print("   URL: https://tranco-list.eu/top-1m.csv.zip")
        print("   Extract and save to: data/datasets/urls/raw/tranco_top1m.csv")
        
        tranco_file = self.raw_dir / 'tranco_top1m.csv'
        if tranco_file.exists():
            print(f"\n✅ Tranco data already exists: {tranco_file}")
            return True
        else:
            print(f"\n❌ Tranco data not found: {tranco_file}")
            print("   Please download manually and re-run this script.")
            return False
    
    def load_phishtank(self):
        """
        Load PhishTank CSV data.
        
        Returns:
            List of phishing URLs
        """
        phishtank_file = self.raw_dir / 'phishtank.csv'
        
        if not phishtank_file.exists():
            print(f"❌ PhishTank file not found: {phishtank_file}")
            return []
        
        print(f"\n📂 Loading PhishTank data...")
        urls = []
        
        try:
            with open(phishtank_file, 'r', encoding='utf-8', errors='ignore') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # PhishTank CSV columns: phish_id, url, phish_detail_url, 
                    # submission_time, verified, verification_time, online, target
                    url = row.get('url', '').strip()
                    if url and self.is_valid_url(url):
                        urls.append(url)
        
        except Exception as e:
            print(f"❌ Error loading PhishTank: {e}")
            return []
        
        print(f"✅ Loaded {len(urls)} phishing URLs from PhishTank")
        return urls
    
    def load_mendeley(self):
        """
        Load Mendeley phishing dataset.
        
        Returns:
            Tuple of (phishing_urls, benign_urls)
        """
        mendeley_file = self.raw_dir / 'mendeley_phishing.csv'
        
        if not mendeley_file.exists():
            print(f"❌ Mendeley file not found: {mendeley_file}")
            return [], []
        
        print(f"\n📂 Loading Mendeley data...")
        phishing = []
        benign = []
        
        try:
            with open(mendeley_file, 'r', encoding='utf-8', errors='ignore') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    url = row.get('URL', row.get('url', '')).strip()
                    label = row.get('Label', row.get('label', '')).strip().lower()
                    
                    if url and self.is_valid_url(url):
                        if label in ['phishing', 'phish', 'malicious', 'bad']:
                            phishing.append(url)
                        elif label in ['legitimate', 'benign', 'good', 'safe']:
                            benign.append(url)
        
        except Exception as e:
            print(f"❌ Error loading Mendeley: {e}")
            return [], []
        
        print(f"✅ Loaded {len(phishing)} phishing URLs from Mendeley")
        print(f"✅ Loaded {len(benign)} benign URLs from Mendeley")
        return phishing, benign
    
    def load_tranco(self, top_n=50000):
        """
        Load Tranco top sites and construct URLs.
        
        Args:
            top_n: Number of top domains to load
        
        Returns:
            List of benign URLs
        """
        tranco_file = self.raw_dir / 'tranco_top1m.csv'
        
        if not tranco_file.exists():
            print(f"❌ Tranco file not found: {tranco_file}")
            return []
        
        print(f"\n📂 Loading Tranco top {top_n} domains...")
        urls = []
        
        try:
            with open(tranco_file, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                for i, row in enumerate(reader):
                    if i >= top_n:
                        break
                    
                    if len(row) >= 2:
                        # Tranco format: rank,domain
                        domain = row[1].strip()
                        
                        # Construct URLs with common patterns
                        constructed_urls = [
                            f"https://{domain}",
                            f"https://www.{domain}",
                            f"http://{domain}",
                        ]
                        
                        for url in constructed_urls:
                            if self.is_valid_url(url):
                                urls.append(url)
                                
                        # Limit to avoid too many URLs from same domain
                        if len(urls) >= top_n * 2:
                            break
        
        except Exception as e:
            print(f"❌ Error loading Tranco: {e}")
            return []
        
        print(f"✅ Constructed {len(urls)} benign URLs from Tranco")
        return urls
    
    def is_valid_url(self, url: str) -> bool:
        """
        Validate URL format.
        
        Args:
            url: URL string
        
        Returns:
            True if valid, False otherwise
        """
        if not url or len(url) < 10 or len(url) > 2048:
            return False
        
        try:
            result = urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except:
            return False
    
    def clean_url(self, url: str) -> str:
        """
        Clean and normalize URL.
        
        Args:
            url: Raw URL
        
        Returns:
            Cleaned URL
        """
        # Convert to lowercase
        url = url.lower().strip()
        
        # Remove trailing slash
        url = url.rstrip('/')
        
        # Remove fragments
        url = url.split('#')[0]
        
        # Limit length
        if len(url) > 2048:
            url = url[:2048]
        
        return url
    
    def remove_duplicates(self, urls: List[str]) -> List[str]:
        """
        Remove duplicate URLs.
        
        Args:
            urls: List of URLs
        
        Returns:
            List of unique URLs
        """
        # Use set for exact duplicates
        unique_urls = list(set(urls))
        
        print(f"   Removed {len(urls) - len(unique_urls)} exact duplicates")
        
        # Check for domain-level duplicates (keep first occurrence)
        domain_seen = set()
        filtered_urls = []
        
        for url in unique_urls:
            try:
                domain = urlparse(url).netloc
                if domain not in domain_seen:
                    domain_seen.add(domain)
                    filtered_urls.append(url)
            except:
                continue
        
        print(f"   Removed {len(unique_urls) - len(filtered_urls)} domain duplicates")
        
        return filtered_urls
    
    def balance_dataset(self, phishing: List[str], benign: List[str]) -> Tuple[List[str], List[str]]:
        """
        Balance phishing and benign URLs.
        
        Args:
            phishing: List of phishing URLs
            benign: List of benign URLs
        
        Returns:
            Tuple of (balanced_phishing, balanced_benign)
        """
        phishing_count = len(phishing)
        benign_count = len(benign)
        
        print(f"\n📊 Dataset Balance:")
        print(f"   Phishing: {phishing_count}")
        print(f"   Benign: {benign_count}")
        
        # Balance to smaller class
        min_count = min(phishing_count, benign_count)
        
        # Sample to balance
        import random
        random.seed(42)  # Reproducibility
        
        if phishing_count > min_count:
            phishing = random.sample(phishing, min_count)
        
        if benign_count > min_count:
            benign = random.sample(benign, min_count)
        
        print(f"   Balanced to {len(phishing)} URLs per class")
        
        return phishing, benign
    
    def split_dataset(self, urls: List[Tuple[str, int]], 
                     train_ratio=0.7, val_ratio=0.15, test_ratio=0.15,
                     random_seed=42):
        """
        Split dataset into train/val/test sets.
        
        Args:
            urls: List of (url, label) tuples
            train_ratio: Training set ratio
            val_ratio: Validation set ratio
            test_ratio: Test set ratio
            random_seed: Random seed for reproducibility
        
        Returns:
            Tuple of (train, val, test)
        """
        import random
        
        # Shuffle with fixed seed
        random.seed(random_seed)
        urls_shuffled = urls.copy()
        random.shuffle(urls_shuffled)
        
        total = len(urls_shuffled)
        train_end = int(total * train_ratio)
        val_end = train_end + int(total * val_ratio)
        
        train = urls_shuffled[:train_end]
        val = urls_shuffled[train_end:val_end]
        test = urls_shuffled[val_end:]
        
        print(f"\n📊 Dataset Split:")
        print(f"   Total: {total}")
        print(f"   Train: {len(train)} ({len(train)/total*100:.1f}%)")
        print(f"   Val: {len(val)} ({len(val)/total*100:.1f}%)")
        print(f"   Test: {len(test)} ({len(test)/total*100:.1f}%)")
        
        return train, val, test
    
    def save_dataset(self, data: List[Tuple[str, int]], filename: str):
        """
        Save dataset to CSV file.
        
        Args:
            data: List of (url, label) tuples
            filename: Output filename
        """
        output_path = self.processed_dir / filename
        
        try:
            with open(output_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['url', 'label'])
                writer.writerows(data)
            
            print(f"✅ Saved {len(data)} URLs to {output_path}")
        
        except Exception as e:
            print(f"❌ Error saving {filename}: {e}")
    
    def prepare(self, balance=True):
        """
        Main preparation pipeline.
        
        Args:
            balance: Whether to balance classes
        """
        print("\n" + "="*70)
        print("PhishGuard AI - URL Dataset Preparation")
        print("="*70)
        
        # Load phishing URLs
        print("\n🔴 Loading Phishing URLs...")
        phishtank_phishing = self.load_phishtank()
        mendeley_phishing, mendeley_benign = self.load_mendeley()
        
        all_phishing = phishtank_phishing + mendeley_phishing
        
        # Load benign URLs
        print("\n🟢 Loading Benign URLs...")
        tranco_benign = self.load_tranco(top_n=50000)
        all_benign = tranco_benign + mendeley_benign
        
        if not all_phishing or not all_benign:
            print("\n❌ Error: Failed to load datasets. Please download required files.")
            return False
        
        # Clean URLs
        print("\n🧹 Cleaning URLs...")
        all_phishing = [self.clean_url(url) for url in all_phishing]
        all_benign = [self.clean_url(url) for url in all_benign]
        
        # Remove duplicates
        print("\n🔍 Removing Duplicates...")
        all_phishing = self.remove_duplicates(all_phishing)
        all_benign = self.remove_duplicates(all_benign)
        
        # Balance dataset
        if balance:
            print("\n⚖️  Balancing Dataset...")
            all_phishing, all_benign = self.balance_dataset(all_phishing, all_benign)
        
        # Combine with labels (0 = benign, 1 = phishing)
        combined = [(url, 1) for url in all_phishing] + [(url, 0) for url in all_benign]
        
        print(f"\n📦 Total URLs: {len(combined)}")
        
        # Split dataset
        train, val, test = self.split_dataset(combined)
        
        # Save datasets
        print("\n💾 Saving Datasets...")
        self.save_dataset(train, 'train.csv')
        self.save_dataset(val, 'val.csv')
        self.save_dataset(test, 'test.csv')
        
        print("\n" + "="*70)
        print("✅ Dataset Preparation Complete!")
        print("="*70)
        
        return True


def main():
    """
    Main entry point.
    """
    parser = argparse.ArgumentParser(description='Prepare URL dataset for PhishGuard AI')
    parser.add_argument('--no-balance', action='store_true', help='Do not balance classes')
    args = parser.parse_args()
    
    preparator = URLDatasetPreparator()
    
    # Check for required files
    print("\n" + "="*70)
    print("Checking for Required Dataset Files")
    print("="*70)
    
    has_phishtank = preparator.download_phishtank()
    has_mendeley = preparator.download_mendeley()
    has_tranco = preparator.download_tranco()
    
    if not (has_phishtank or has_mendeley):
        print("\n❌ At least one phishing dataset (PhishTank or Mendeley) is required.")
        print("   Please download manually and re-run this script.")
        sys.exit(1)
    
    if not has_tranco:
        print("\n❌ Tranco dataset is required for benign URLs.")
        print("   Please download manually and re-run this script.")
        sys.exit(1)
    
    # Prepare dataset
    success = preparator.prepare(balance=not args.no_balance)
    
    if success:
        print("\n✅ Dataset ready for BERT training!")
        print("\nNext steps:")
        print("  1. Validate dataset: python training/validate_dataset.py")
        print("  2. Train BERT model: python training/train_bert.py")
        sys.exit(0)
    else:
        print("\n❌ Dataset preparation failed.")
        sys.exit(1)


if __name__ == '__main__':
    main()
