#!/usr/bin/env python3
"""
PhishGuard AI - BERT Model Evaluation Script

Evaluates the trained BERT model on the test set.

Usage:
    python training/evaluate_bert.py

Author: PhishGuard AI Team
Date: December 2024
"""

import os
import sys
import json
import numpy as np
import pandas as pd
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

print("Loading libraries...")

try:
    import torch
    from torch.utils.data import Dataset, DataLoader
    from transformers import BertTokenizer, BertForSequenceClassification
    from sklearn.metrics import (
        accuracy_score, 
        precision_recall_fscore_support,
        confusion_matrix,
        classification_report
    )
except ImportError as e:
    print(f"\nError: Required library not installed: {e}")
    sys.exit(1)

class URLDataset(Dataset):
    """Dataset for URL classification."""
    
    def __init__(self, texts, labels, tokenizer, max_length=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        encoding = self.tokenizer(
            text,
            add_special_tokens=True,
            max_length=self.max_length,
            padding='max_length',
            truncation=True,
            return_attention_mask=True,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def evaluate_model(model, data_loader, device):
    """Evaluate model on dataset."""
    model.eval()
    all_preds = []
    all_labels = []
    
    print("\nEvaluating model...")
    with torch.no_grad():
        for batch in data_loader:
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels = batch['labels'].to(device)
            
            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask
            )
            
            preds = torch.argmax(outputs.logits, dim=1)
            all_preds.extend(preds.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())
    
    # Calculate metrics
    accuracy = accuracy_score(all_labels, all_preds)
    precision, recall, f1, _ = precision_recall_fscore_support(
        all_labels, all_preds, average='weighted'
    )
    
    # Confusion matrix
    cm = confusion_matrix(all_labels, all_preds)
    
    # Classification report
    report = classification_report(
        all_labels, all_preds,
        target_names=['Benign', 'Phishing'],
        digits=4
    )
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'confusion_matrix': cm.tolist(),
        'predictions': all_preds,
        'labels': all_labels,
        'report': report
    }

def main():
    print("=" * 70)
    print("PHISHGUARD AI - BERT MODEL EVALUATION")
    print("=" * 70)
    
    # Paths
    model_dir = project_root / "models" / "bert"
    test_data_path = project_root / "data" / "datasets" / "urls" / "processed" / "test.csv"
    results_dir = project_root / "results" / "bert"
    results_dir.mkdir(parents=True, exist_ok=True)
    
    # Check if model exists
    if not model_dir.exists():
        print(f"\nError: Model not found at {model_dir}")
        print("Please train the model first: python training/train_bert.py")
        sys.exit(1)
    
    # Check if test data exists
    if not test_data_path.exists():
        print(f"\nError: Test data not found at {test_data_path}")
        sys.exit(1)
    
    # Device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}\n")
    
    # Load model and tokenizer
    print(f"Loading model from {model_dir}...")
    tokenizer = BertTokenizer.from_pretrained(str(model_dir))
    model = BertForSequenceClassification.from_pretrained(str(model_dir))
    model.to(device)
    
    # Load test data
    print(f"Loading test data from {test_data_path}...")
    test_df = pd.read_csv(test_data_path)
    print(f"  Test: {len(test_df)} URLs")
    
    # Create dataset and dataloader
    test_dataset = URLDataset(
        texts=test_df['url'].values,
        labels=test_df['label'].values,
        tokenizer=tokenizer,
        max_length=128
    )
    
    test_loader = DataLoader(
        test_dataset,
        batch_size=8,
        shuffle=False
    )
    
    # Evaluate
    results = evaluate_model(model, test_loader, device)
    
    # Print results
    print("\n" + "=" * 70)
    print("TEST SET RESULTS")
    print("=" * 70)
    print(f"Accuracy:  {results['accuracy']:.4f}")
    print(f"Precision: {results['precision']:.4f}")
    print(f"Recall:    {results['recall']:.4f}")
    print(f"F1 Score:  {results['f1']:.4f}")
    print("\n" + "-" * 70)
    print("Confusion Matrix:")
    print("-" * 70)
    cm = np.array(results['confusion_matrix'])
    print(f"              Predicted")
    print(f"              Benign  Phishing")
    print(f"Actual Benign    {cm[0][0]:3d}      {cm[0][1]:3d}")
    print(f"       Phishing  {cm[1][0]:3d}      {cm[1][1]:3d}")
    print("\n" + "-" * 70)
    print("Classification Report:")
    print("-" * 70)
    print(results['report'])
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_file = results_dir / f"test_results_{timestamp}.json"
    
    # Prepare results for JSON (convert numpy types)
    json_results = {
        'timestamp': timestamp,
        'test_samples': len(test_df),
        'accuracy': float(results['accuracy']),
        'precision': float(results['precision']),
        'recall': float(results['recall']),
        'f1': float(results['f1']),
        'confusion_matrix': results['confusion_matrix'],
        'classification_report': results['report']
    }
    
    with open(results_file, 'w') as f:
        json.dump(json_results, f, indent=2)
    
    print(f"\nResults saved to: {results_file}")
    print("\n" + "=" * 70)
    print("EVALUATION COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    main()
