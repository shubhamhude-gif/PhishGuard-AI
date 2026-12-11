#!/usr/bin/env python3
"""
PhishGuard AI - Logo Dataset Preparation Script

This script organizes and prepares logo datasets for CLIP evaluation.

Datasets processed:
- FlickrLogos-32 (legitimate logos)
- Manual fake logo collection
- Phishing page screenshots

Output:
- data/datasets/logos/processed/train/
- data/datasets/logos/processed/val/
- data/datasets/logos/processed/test/

Usage:
    python training/prepare_logo_dataset.py [--source SOURCE_DIR]

Author: PhishGuard AI Team
Date: December 2024
"""

import argparse
import os
import shutil
import sys
from pathlib import Path
from typing import List, Tuple
import random

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class LogoDatasetPreparator:
    """
    Logo dataset preparation and organization.
    """
    
    def __init__(self, raw_dir='data/datasets/logos/raw',
                 processed_dir='data/datasets/logos/processed'):
        """
        Initialize the logo dataset preparator.
        
        Args:
            raw_dir: Directory for raw logo datasets
            processed_dir: Directory for processed datasets
        """
        self.raw_dir = Path(raw_dir)
        self.processed_dir = Path(processed_dir)
        
        # Create directories
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        # Create split directories
        for split in ['train', 'val', 'test']:
            for category in ['legitimate', 'fake', 'phishing_page']:
                split_dir = self.processed_dir / split / category
                split_dir.mkdir(parents=True, exist_ok=True)
        
        self.legitimate_images = []
        self.fake_images = []
        self.phishing_pages = []
    
    def download_flickrlogos32(self):
        """
        Instructions for downloading FlickrLogos-32.
        
        Note: Manual download required.
        """
        print("\n" + "="*70)
        print("FlickrLogos-32 Dataset Download")
        print("="*70)
        
        print("\n📥 Manual Download:")
        print("   URL: http://www.multimedia-computing.de/flickrlogos/")
        print("   Direct: http://www.multimedia-computing.de/flickrlogos/data/FlickrLogos-v2.zip")
        print("   Size: ~200 MB")
        print("   Extract to: data/datasets/logos/raw/FlickrLogos-v2/")
        
        flickr_dir = self.raw_dir / 'FlickrLogos-v2'
        if flickr_dir.exists():
            print(f"\n✅ FlickrLogos-32 directory exists: {flickr_dir}")
            return True
        else:
            print(f"\n❌ FlickrLogos-32 not found: {flickr_dir}")
            print("   Please download and extract manually.")
            return False
    
    def load_flickrlogos32(self):
        """
        Load FlickrLogos-32 dataset.
        
        Returns:
            List of image paths
        """
        flickr_dir = self.raw_dir / 'FlickrLogos-v2'
        
        if not flickr_dir.exists():
            print(f"❌ FlickrLogos-32 not found: {flickr_dir}")
            return []
        
        print(f"\n📂 Loading FlickrLogos-32...")
        images = []
        
        # FlickrLogos-32 structure:
        # FlickrLogos-v2/
        # ├── classes/
        # │   ├── jpg/
        # │   │   ├── Adidas/
        # │   │   ├── Apple/
        # │   │   └── ...
        
        classes_dir = flickr_dir / 'classes' / 'jpg'
        
        if classes_dir.exists():
            for brand_dir in classes_dir.iterdir():
                if brand_dir.is_dir():
                    for img_file in brand_dir.glob('*.jpg'):
                        images.append(img_file)
        
        print(f"✅ Found {len(images)} legitimate logo images")
        return images
    
    def load_fake_logos(self):
        """
        Load manually collected fake logos.
        
        Returns:
            List of image paths
        """
        fake_dir = self.raw_dir / 'fake_logos'
        
        if not fake_dir.exists():
            print(f"\n⚠️  Fake logos directory not found: {fake_dir}")
            print("   Please manually collect fake logos and place in this directory.")
            print("   Sources: PhishTank screenshots, archived phishing sites")
            return []
        
        print(f"\n📂 Loading fake logos...")
        images = []
        
        for img_file in fake_dir.glob('*'):
            if img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
                images.append(img_file)
        
        print(f"✅ Found {len(images)} fake logo images")
        return images
    
    def load_phishing_pages(self):
        """
        Load phishing page screenshots.
        
        Returns:
            List of image paths
        """
        phishing_dir = self.raw_dir / 'phishing_pages'
        
        if not phishing_dir.exists():
            print(f"\n⚠️  Phishing pages directory not found: {phishing_dir}")
            print("   Please manually collect phishing page screenshots.")
            return []
        
        print(f"\n📂 Loading phishing page screenshots...")
        images = []
        
        for img_file in phishing_dir.glob('*'):
            if img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
                images.append(img_file)
        
        print(f"✅ Found {len(images)} phishing page images")
        return images
    
    def split_dataset(self, images: List[Path], train_ratio=0.7, val_ratio=0.15, 
                     test_ratio=0.15, random_seed=42):
        """
        Split images into train/val/test sets.
        
        Args:
            images: List of image paths
            train_ratio: Training set ratio
            val_ratio: Validation set ratio
            test_ratio: Test set ratio
            random_seed: Random seed for reproducibility
        
        Returns:
            Tuple of (train, val, test)
        """
        random.seed(random_seed)
        images_shuffled = images.copy()
        random.shuffle(images_shuffled)
        
        total = len(images_shuffled)
        train_end = int(total * train_ratio)
        val_end = train_end + int(total * val_ratio)
        
        train = images_shuffled[:train_end]
        val = images_shuffled[train_end:val_end]
        test = images_shuffled[val_end:]
        
        return train, val, test
    
    def copy_images(self, images: List[Path], split: str, category: str):
        """
        Copy images to processed directory.
        
        Args:
            images: List of image paths
            split: 'train', 'val', or 'test'
            category: 'legitimate', 'fake', or 'phishing_page'
        """
        dest_dir = self.processed_dir / split / category
        
        copied = 0
        for img_path in images:
            try:
                dest_path = dest_dir / img_path.name
                shutil.copy2(img_path, dest_path)
                copied += 1
            except Exception as e:
                print(f"⚠️  Error copying {img_path.name}: {e}")
        
        print(f"   ✅ Copied {copied}/{len(images)} images to {split}/{category}/")
    
    def prepare(self):
        """
        Main preparation pipeline.
        """
        print("\n" + "="*70)
        print("PhishGuard AI - Logo Dataset Preparation")
        print("="*70)
        
        # Load datasets
        legitimate = self.load_flickrlogos32()
        fake = self.load_fake_logos()
        phishing = self.load_phishing_pages()
        
        if not legitimate:
            print("\n❌ No legitimate logos found. FlickrLogos-32 required.")
            return False
        
        # Split datasets
        print("\n📊 Splitting Datasets...")
        
        # Legitimate logos
        if legitimate:
            leg_train, leg_val, leg_test = self.split_dataset(legitimate)
            print(f"\nLegitimate logos:")
            print(f"   Train: {len(leg_train)}")
            print(f"   Val: {len(leg_val)}")
            print(f"   Test: {len(leg_test)}")
            
            print("\n📋 Copying legitimate logos...")
            self.copy_images(leg_train, 'train', 'legitimate')
            self.copy_images(leg_val, 'val', 'legitimate')
            self.copy_images(leg_test, 'test', 'legitimate')
        
        # Fake logos
        if fake:
            fake_train, fake_val, fake_test = self.split_dataset(fake)
            print(f"\nFake logos:")
            print(f"   Train: {len(fake_train)}")
            print(f"   Val: {len(fake_val)}")
            print(f"   Test: {len(fake_test)}")
            
            print("\n📋 Copying fake logos...")
            self.copy_images(fake_train, 'train', 'fake')
            self.copy_images(fake_val, 'val', 'fake')
            self.copy_images(fake_test, 'test', 'fake')
        else:
            print("\n⚠️  No fake logos found. Manual collection recommended.")
        
        # Phishing pages
        if phishing:
            ph_train, ph_val, ph_test = self.split_dataset(phishing)
            print(f"\nPhishing pages:")
            print(f"   Train: {len(ph_train)}")
            print(f"   Val: {len(ph_val)}")
            print(f"   Test: {len(ph_test)}")
            
            print("\n📋 Copying phishing pages...")
            self.copy_images(ph_train, 'train', 'phishing_page')
            self.copy_images(ph_val, 'val', 'phishing_page')
            self.copy_images(ph_test, 'test', 'phishing_page')
        else:
            print("\n⚠️  No phishing page screenshots found. Manual collection recommended.")
        
        print("\n" + "="*70)
        print("✅ Logo Dataset Preparation Complete!")
        print("="*70)
        
        print("\n📊 Dataset Statistics:")
        for split in ['train', 'val', 'test']:
            print(f"\n{split.upper()}:")
            for category in ['legitimate', 'fake', 'phishing_page']:
                count = len(list((self.processed_dir / split / category).glob('*')))
                print(f"   {category}: {count} images")
        
        return True


def main():
    """
    Main entry point.
    """
    parser = argparse.ArgumentParser(description='Prepare logo dataset for PhishGuard AI')
    args = parser.parse_args()
    
    preparator = LogoDatasetPreparator()
    
    # Check for FlickrLogos-32
    print("\n" + "="*70)
    print("Checking for Logo Datasets")
    print("="*70)
    
    has_flickr = preparator.download_flickrlogos32()
    
    if not has_flickr:
        print("\n❌ FlickrLogos-32 is required.")
        print("   Please download and extract, then re-run this script.")
        sys.exit(1)
    
    # Prepare dataset
    success = preparator.prepare()
    
    if success:
        print("\n✅ Logo dataset ready for CLIP evaluation!")
        print("\nNext steps:")
        print("  1. Collect fake logos manually (optional but recommended)")
        print("  2. Collect phishing page screenshots (optional)")
        print("  3. Re-run this script after adding fake logos")
        print("  4. Evaluate CLIP: python training/evaluate_clip.py")
        sys.exit(0)
    else:
        print("\n❌ Logo dataset preparation failed.")
        sys.exit(1)


if __name__ == '__main__':
    main()
