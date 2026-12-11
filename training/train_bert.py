#!/usr/bin/env python3
"""
PhishGuard AI - BERT Model Training Script

Fine-tunes BERT for phishing URL classification.

Usage:
    python training/train_bert.py

Author: PhishGuard AI Team
Date: December 2024
"""

import os
import sys
import time
import json
import numpy as np
import pandas as pd
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

print("Loading libraries...")
print("This may take a minute on first run (downloading models)...")

try:
    import torch
    from torch.utils.data import Dataset, DataLoader
    from torch.optim import AdamW
    from transformers import (
        BertTokenizer, 
        BertForSequenceClassification,
        get_linear_schedule_with_warmup
    )
    from sklearn.metrics import (
        accuracy_score, 
        precision_recall_fscore_support,
        confusion_matrix,
        classification_report
    )
except ImportError as e:
    print(f"\nError: Required library not installed: {e}")
    print("\nPlease install required packages:")
    print("  pip install torch transformers scikit-learn pandas")
    sys.exit(1)


class URLDataset(Dataset):
    """Dataset class for URL classification."""
    
    def __init__(self, texts, labels, tokenizer, max_length=128):
        """
        Initialize dataset.
        
        Args:
            texts: List of URL strings
            labels: List of labels (0=benign, 1=phishing)
            tokenizer: BERT tokenizer
            max_length: Maximum sequence length
        """
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = int(self.labels[idx])
        
        # Tokenize
        encoding = self.tokenizer(
            text,
            add_special_tokens=True,
            max_length=self.max_length,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }


class BERTTrainer:
    """BERT model trainer for URL classification."""
    
    def __init__(self, 
                 model_name='bert-base-uncased',
                 max_length=128,
                 batch_size=16,
                 learning_rate=2e-5,
                 num_epochs=5,
                 output_dir='models/bert'):
        """
        Initialize trainer.
        
        Args:
            model_name: Pretrained BERT model name
            max_length: Maximum sequence length
            batch_size: Training batch size
            learning_rate: Learning rate
            num_epochs: Number of training epochs
            output_dir: Output directory for model
        """
        self.model_name = model_name
        self.max_length = max_length
        self.batch_size = batch_size
        self.learning_rate = learning_rate
        self.num_epochs = num_epochs
        self.output_dir = Path(output_dir)
        
        # Create output directory
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Device
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"\nUsing device: {self.device}")
        
        # Initialize tokenizer and model
        print(f"Loading {model_name}...")
        self.tokenizer = BertTokenizer.from_pretrained(model_name)
        self.model = BertForSequenceClassification.from_pretrained(
            model_name,
            num_labels=2  # Binary classification
        )
        self.model.to(self.device)
        
        # Training history
        self.history = {
            'train_loss': [],
            'val_loss': [],
            'val_accuracy': [],
            'val_f1': []
        }
    
    def load_data(self, train_path, val_path, test_path):
        """
        Load datasets from CSV files.
        
        Args:
            train_path: Path to training CSV
            val_path: Path to validation CSV
            test_path: Path to test CSV
        
        Returns:
            Tuple of (train_loader, val_loader, test_loader)
        """
        print("\nLoading datasets...")
        
        # Load CSVs
        train_df = pd.read_csv(train_path)
        val_df = pd.read_csv(val_path)
        test_df = pd.read_csv(test_path)
        
        print(f"  Train: {len(train_df)} URLs")
        print(f"  Val: {len(val_df)} URLs")
        print(f"  Test: {len(test_df)} URLs")
        
        # Create datasets
        train_dataset = URLDataset(
            train_df['url'].values,
            train_df['label'].values,
            self.tokenizer,
            self.max_length
        )
        
        val_dataset = URLDataset(
            val_df['url'].values,
            val_df['label'].values,
            self.tokenizer,
            self.max_length
        )
        
        test_dataset = URLDataset(
            test_df['url'].values,
            test_df['label'].values,
            self.tokenizer,
            self.max_length
        )
        
        # Create dataloaders
        train_loader = DataLoader(
            train_dataset,
            batch_size=self.batch_size,
            shuffle=True
        )
        
        val_loader = DataLoader(
            val_dataset,
            batch_size=self.batch_size,
            shuffle=False
        )
        
        test_loader = DataLoader(
            test_dataset,
            batch_size=self.batch_size,
            shuffle=False
        )
        
        return train_loader, val_loader, test_loader
    
    def train_epoch(self, train_loader, optimizer, scheduler):
        """Train for one epoch."""
        self.model.train()
        total_loss = 0
        
        for batch in train_loader:
            # Move to device
            input_ids = batch['input_ids'].to(self.device)
            attention_mask = batch['attention_mask'].to(self.device)
            labels = batch['labels'].to(self.device)
            
            # Forward pass
            outputs = self.model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels
            )
            
            loss = outputs.loss
            total_loss += loss.item()
            
            # Backward pass
            optimizer.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(self.model.parameters(), 1.0)
            optimizer.step()
            scheduler.step()
        
        avg_loss = total_loss / len(train_loader)
        return avg_loss
    
    def evaluate(self, data_loader):
        """Evaluate model on dataset."""
        self.model.eval()
        total_loss = 0
        all_preds = []
        all_labels = []
        
        with torch.no_grad():
            for batch in data_loader:
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['labels'].to(self.device)
                
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels
                )
                
                loss = outputs.loss
                total_loss += loss.item()
                
                preds = torch.argmax(outputs.logits, dim=1)
                all_preds.extend(preds.cpu().numpy())
                all_labels.extend(labels.cpu().numpy())
        
        avg_loss = total_loss / len(data_loader)
        
        # Calculate metrics
        accuracy = accuracy_score(all_labels, all_preds)
        precision, recall, f1, _ = precision_recall_fscore_support(
            all_labels, all_preds, average='weighted'
        )
        
        return {
            'loss': avg_loss,
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1,
            'predictions': all_preds,
            'labels': all_labels
        }
    
    def train(self, train_loader, val_loader):
        """Train the model."""
        print("\n" + "="*70)
        print("STARTING BERT TRAINING")
        print("="*70)
        
        # Optimizer and scheduler
        optimizer = AdamW(self.model.parameters(), lr=self.learning_rate)
        
        total_steps = len(train_loader) * self.num_epochs
        scheduler = get_linear_schedule_with_warmup(
            optimizer,
            num_warmup_steps=0,
            num_training_steps=total_steps
        )
        
        best_val_f1 = 0
        
        # Training loop
        for epoch in range(self.num_epochs):
            epoch_start = time.time()
            
            print(f"\nEpoch {epoch + 1}/{self.num_epochs}")
            print("-" * 70)
            
            # Train
            train_loss = self.train_epoch(train_loader, optimizer, scheduler)
            
            # Validate
            val_metrics = self.evaluate(val_loader)
            
            # Save history
            self.history['train_loss'].append(train_loss)
            self.history['val_loss'].append(val_metrics['loss'])
            self.history['val_accuracy'].append(val_metrics['accuracy'])
            self.history['val_f1'].append(val_metrics['f1'])
            
            epoch_time = time.time() - epoch_start
            
            print(f"  Train Loss: {train_loss:.4f}")
            print(f"  Val Loss: {val_metrics['loss']:.4f}")
            print(f"  Val Accuracy: {val_metrics['accuracy']:.4f}")
            print(f"  Val Precision: {val_metrics['precision']:.4f}")
            print(f"  Val Recall: {val_metrics['recall']:.4f}")
            print(f"  Val F1: {val_metrics['f1']:.4f}")
            print(f"  Time: {epoch_time:.2f}s")
            
            # Save best model
            if val_metrics['f1'] > best_val_f1:
                best_val_f1 = val_metrics['f1']
                self.save_model()
                print(f"  [*] New best F1! Model saved.")
        
        print("\n" + "="*70)
        print("TRAINING COMPLETE")
        print("="*70)
        print(f"Best validation F1: {best_val_f1:.4f}")
    
    def test(self, test_loader):
        """Test the model."""
        print("\n" + "="*70)
        print("TESTING MODEL")
        print("="*70)
        
        test_metrics = self.evaluate(test_loader)
        
        print(f"\nTest Results:")
        print(f"  Accuracy: {test_metrics['accuracy']:.4f}")
        print(f"  Precision: {test_metrics['precision']:.4f}")
        print(f"  Recall: {test_metrics['recall']:.4f}")
        print(f"  F1-Score: {test_metrics['f1']:.4f}")
        
        # Confusion matrix
        cm = confusion_matrix(test_metrics['labels'], test_metrics['predictions'])
        print(f"\nConfusion Matrix:")
        print(f"  TN: {cm[0][0]}  FP: {cm[0][1]}")
        print(f"  FN: {cm[1][0]}  TP: {cm[1][1]}")
        
        # Classification report
        print(f"\nDetailed Classification Report:")
        report = classification_report(
            test_metrics['labels'],
            test_metrics['predictions'],
            target_names=['Benign', 'Phishing'],
            digits=4
        )
        print(report)
        
        return test_metrics
    
    def save_model(self):
        """Save model and tokenizer."""
        self.model.save_pretrained(self.output_dir)
        self.tokenizer.save_pretrained(self.output_dir)
    
    def save_training_history(self):
        """Save training history to JSON."""
        history_path = self.output_dir / 'training_history.json'
        with open(history_path, 'w') as f:
            json.dump(self.history, f, indent=2)
        print(f"\nTraining history saved to: {history_path}")


def main():
    """Main training function."""
    print("\n" + "="*70)
    print("PHISHGUARD AI - BERT MODEL TRAINING")
    print("="*70)
    
    # Paths
    train_path = 'data/datasets/urls/processed/train.csv'
    val_path = 'data/datasets/urls/processed/val.csv'
    test_path = 'data/datasets/urls/processed/test.csv'
    
    # Check files exist
    for path in [train_path, val_path, test_path]:
        if not Path(path).exists():
            print(f"\nError: Dataset not found: {path}")
            print("Please run: python training/prepare_url_dataset.py")
            sys.exit(1)
    
    # Configuration for small dataset
    print("\nConfiguration:")
    print("  Model: bert-base-uncased")
    print("  Max Length: 128 tokens")
    print("  Batch Size: 8 (small for limited data)")
    print("  Learning Rate: 2e-5")
    print("  Epochs: 10 (more epochs for small data)")
    print("  Device: CPU/CUDA")
    print("\nNote: Small dataset (580 URLs) - overfitting expected")
    
    # Initialize trainer
    trainer = BERTTrainer(
        model_name='bert-base-uncased',
        max_length=128,
        batch_size=8,  # Small batch for small dataset
        learning_rate=2e-5,
        num_epochs=10,  # More epochs for small dataset
        output_dir='models/bert'
    )
    
    # Load data
    train_loader, val_loader, test_loader = trainer.load_data(
        train_path, val_path, test_path
    )
    
    # Train
    start_time = time.time()
    trainer.train(train_loader, val_loader)
    training_time = time.time() - start_time
    
    # Test
    test_metrics = trainer.test(test_loader)
    
    # Save history
    trainer.save_training_history()
    
    # Summary
    print("\n" + "="*70)
    print("TRAINING SUMMARY")
    print("="*70)
    print(f"Total Training Time: {training_time/60:.2f} minutes")
    print(f"Best Validation F1: {max(trainer.history['val_f1']):.4f}")
    print(f"Final Test F1: {test_metrics['f1']:.4f}")
    print(f"Model saved to: {trainer.output_dir}")
    print("="*70)
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
