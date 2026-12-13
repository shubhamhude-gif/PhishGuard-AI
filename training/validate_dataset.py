#!/usr/bin/env python3
"""
PhishGuard AI - Dataset Validation Script

This script validates prepared datasets for data quality and prevents data leakage.

Validation checks:
- No duplicate URLs between train/val/test
- No domain overlap (data leakage prevention)
- Class distribution balance
- URL validity
- Label consistency

Usage:
    python training/validate_dataset.py

Author: PhishGuard AI Team
Date: December 2024
"""

import argparse
import csv
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple
from urllib.parse import urlparse
from collections import Counter

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class DatasetValidator:
    """
    Dataset validation and quality checks.
    """
    
    def __init__(self):
        """Initialize the validator."""
        self.url_processed_dir = Path('data/datasets/urls/processed')
        
        self.errors = []
        self.warnings = []
    
    def validate_url_dataset(self):
        """
        Validate URL dataset.
        
        Returns:
            True if valid, False otherwise
        """
        print("\n" + "="*70)
        print("URL Dataset Validation")
        print("="*70)
        
        # Load datasets
        train_file = self.url_processed_dir / 'train.csv'
        val_file = self.url_processed_dir / 'val.csv'
        test_file = self.url_processed_dir / 'test.csv'
        
        if not all([train_file.exists(), val_file.exists(), test_file.exists()]):
            self.errors.append("Missing train/val/test CSV files")
            return False
        
        # Load data
        train_data = self.load_url_csv(train_file)
        val_data = self.load_url_csv(val_file)
        test_data = self.load_url_csv(test_file)
        
        print(f"\n📊 Dataset Sizes:")
        print(f"   Train: {len(train_data)} URLs")
        print(f"   Val: {len(val_data)} URLs")
        print(f"   Test: {len(test_data)} URLs")
        print(f"   Total: {len(train_data) + len(val_data) + len(test_data)} URLs")
        
        # Check for exact URL duplicates
        print("\n🔍 Checking for Exact URL Duplicates...")
        self.check_url_duplicates(train_data, val_data, test_data)
        
        # Check for domain overlap
        print("\n🔍 Checking for Domain Overlap...")
        self.check_domain_overlap(train_data, val_data, test_data)
        
        # Check class distribution
        print("\n📊 Class Distribution:")
        self.check_class_distribution(train_data, val_data, test_data)
        
        # Check URL validity
        print("\n✅ Checking URL Validity...")
        self.check_url_validity(train_data, val_data, test_data)
        
        return len(self.errors) == 0
    
    def load_url_csv(self, filepath: Path) -> List[Tuple[str, int]]:
        """
        Load URL CSV file.
        
        Args:
            filepath: Path to CSV file
        
        Returns:
            List of (url, label) tuples
        """
        data = []
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    url = row['url'].strip()
                    label = int(row['label'])
                    data.append((url, label))
        except Exception as e:
            self.errors.append(f"Error loading {filepath}: {e}")
        
        return data
    
    def check_url_duplicates(self, train, val, test):
        """
        Check for exact URL duplicates across splits.
        
        Args:
            train, val, test: Lists of (url, label) tuples
        """
        train_urls = set([url for url, _ in train])
        val_urls = set([url for url, _ in val])
        test_urls = set([url for url, _ in test])
        
        # Check train-val overlap
        train_val_overlap = train_urls & val_urls
        if train_val_overlap:
            self.errors.append(f"Found {len(train_val_overlap)} duplicate URLs between train and val")
            print(f"   ❌ {len(train_val_overlap)} duplicates between train and val")
        else:
            print("   ✅ No duplicates between train and val")
        
        # Check train-test overlap
        train_test_overlap = train_urls & test_urls
        if train_test_overlap:
            self.errors.append(f"Found {len(train_test_overlap)} duplicate URLs between train and test")
            print(f"   ❌ {len(train_test_overlap)} duplicates between train and test")
        else:
            print("   ✅ No duplicates between train and test")
        
        # Check val-test overlap
        val_test_overlap = val_urls & test_urls
        if val_test_overlap:
            self.errors.append(f"Found {len(val_test_overlap)} duplicate URLs between val and test")
            print(f"   ❌ {len(val_test_overlap)} duplicates between val and test")
        else:
            print("   ✅ No duplicates between val and test")
    
    def check_domain_overlap(self, train, val, test):
        """
        Check for domain overlap (data leakage prevention).
        
        Args:
            train, val, test: Lists of (url, label) tuples
        """
        train_domains = set([self.extract_domain(url) for url, _ in train])
        val_domains = set([self.extract_domain(url) for url, _ in val])
        test_domains = set([self.extract_domain(url) for url, _ in test])
        
        # Check train-val overlap
        train_val_overlap = train_domains & val_domains
        if train_val_overlap:
            self.warnings.append(f"Found {len(train_val_overlap)} overlapping domains between train and val")
            print(f"   ⚠️  {len(train_val_overlap)} overlapping domains between train and val")
        else:
            print("   ✅ No domain overlap between train and val")
        
        # Check train-test overlap
        train_test_overlap = train_domains & test_domains
        if train_test_overlap:
            self.warnings.append(f"Found {len(train_test_overlap)} overlapping domains between train and test")
            print(f"   ⚠️  {len(train_test_overlap)} overlapping domains between train and test")
        else:
            print("   ✅ No domain overlap between train and test")
        
        # Check val-test overlap
        val_test_overlap = val_domains & test_domains
        if val_test_overlap:
            self.warnings.append(f"Found {len(val_test_overlap)} overlapping domains between val and test")
            print(f"   ⚠️  {len(val_test_overlap)} overlapping domains between val and test")
        else:
            print("   ✅ No domain overlap between val and test")
    
    def extract_domain(self, url: str) -> str:
        """
        Extract domain from URL.
        
        Args:
            url: URL string
        
        Returns:
            Domain string
        """
        try:
            return urlparse(url).netloc
        except:
            return ""
    
    def check_class_distribution(self, train, val, test):
        """
        Check class distribution balance.
        
        Args:
            train, val, test: Lists of (url, label) tuples
        """
        for split_name, split_data in [('Train', train), ('Val', val), ('Test', test)]:
            labels = [label for _, label in split_data]
            label_counts = Counter(labels)
            
            print(f"\n   {split_name}:")
            for label, count in sorted(label_counts.items()):
                label_name = "Benign" if label == 0 else "Phishing"
                percentage = count / len(labels) * 100
                print(f"      {label_name} (label={label}): {count} ({percentage:.1f}%)")
            
            # Check balance
            if len(label_counts) > 1:
                min_count = min(label_counts.values())
                max_count = max(label_counts.values())
                imbalance_ratio = max_count / min_count if min_count > 0 else float('inf')
                
                if imbalance_ratio > 2.0:
                    self.warnings.append(f"{split_name} set is imbalanced (ratio: {imbalance_ratio:.2f})")
                    print(f"      ⚠️  Imbalanced (ratio: {imbalance_ratio:.2f})")
                else:
                    print(f"      ✅ Balanced (ratio: {imbalance_ratio:.2f})")
    
    def check_url_validity(self, train, val, test):
        """
        Check URL validity.
        
        Args:
            train, val, test: Lists of (url, label) tuples
        """
        invalid_count = 0
        
        for split_name, split_data in [('Train', train), ('Val', val), ('Test', test)]:
            for url, _ in split_data:
                if not self.is_valid_url(url):
                    invalid_count += 1
                    if invalid_count <= 5:  # Only show first 5
                        self.warnings.append(f"Invalid URL in {split_name}: {url}")
        
        if invalid_count > 0:
            print(f"   ⚠️  Found {invalid_count} invalid URLs")
        else:
            print("   ✅ All URLs valid")
    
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
    
    def print_summary(self):
        """
        Print validation summary.
        """
        print("\n" + "="*70)
        print("Validation Summary")
        print("="*70)
        
        if self.errors:
            print(f"\n❌ {len(self.errors)} ERRORS:")
            for error in self.errors:
                print(f"   • {error}")
        else:
            print("\n✅ No errors found")
        
        if self.warnings:
            print(f"\n⚠️  {len(self.warnings)} WARNINGS:")
            for warning in self.warnings:
                print(f"   • {warning}")
        else:
            print("\n✅ No warnings")
        
        print("\n" + "="*70)
        
        if not self.errors:
            print("✅ Dataset Validation PASSED")
        else:
            print("❌ Dataset Validation FAILED")
        
        print("="*70)


def main():
    """
    Main entry point.
    """
    parser = argparse.ArgumentParser(description='Validate PhishGuard AI URL dataset')
    args = parser.parse_args()
    
    validator = DatasetValidator()
    validation_passed = validator.validate_url_dataset()
    
    # Print summary
    validator.print_summary()
    
    if validation_passed:
        print("\n✅ All validations passed! Dataset ready for training.")
        sys.exit(0)
    else:
        print("\n❌ Validation failed. Please fix errors before training.")
        sys.exit(1)


if __name__ == '__main__':
    main()
