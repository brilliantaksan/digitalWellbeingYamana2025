#!/usr/bin/env python3
"""
Metrics verification script for the EDA and Overfitting Analysis notebook.
Verifies that all metrics are within expected ranges.
"""

import json
import re

def extract_metrics_from_notebook(notebook_path):
    """Extract and verify metrics from notebook outputs."""
    
    print("=" * 80)
    print("METRICS VERIFICATION")
    print("=" * 80)
    print()
    
    # Load notebook
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    cells = notebook['cells']
    
    # Metrics to verify
    metrics_found = {
        'accuracies': [],
        'f1_scores': [],
        'precisions': [],
        'recalls': [],
        'correlations': [],
        'percentages': []
    }
    
    # Extract metrics from cell outputs and source
    for cell in cells:
        # Check cell source
        source = ''.join(cell.get('source', []))
        
        # Check outputs
        outputs = cell.get('outputs', [])
        for output in outputs:
            if output.get('output_type') == 'stream':
                text = ''.join(output.get('text', []))
                
                # Extract accuracy values
                acc_matches = re.findall(r'(?:Accuracy|accuracy)[:\s]+(\d+\.?\d*)%?', text)
                for match in acc_matches:
                    val = float(match)
                    if val > 1:  # Percentage
                        val = val / 100
                    metrics_found['accuracies'].append(val)
                
                # Extract F1 scores
                f1_matches = re.findall(r'(?:F1|f1)[:\s-]+(\d+\.?\d*)', text)
                for match in f1_matches:
                    val = float(match)
                    if val > 1:
                        val = val / 100
                    metrics_found['f1_scores'].append(val)
                
                # Extract precision
                prec_matches = re.findall(r'(?:Precision|precision)[:\s]+(\d+\.?\d*)', text)
                for match in prec_matches:
                    val = float(match)
                    if val > 1:
                        val = val / 100
                    metrics_found['precisions'].append(val)
                
                # Extract recall
                rec_matches = re.findall(r'(?:Recall|recall)[:\s]+(\d+\.?\d*)', text)
                for match in rec_matches:
                    val = float(match)
                    if val > 1:
                        val = val / 100
                    metrics_found['recalls'].append(val)
    
    # Verify metrics
    print("Verifying metric ranges...")
    print()
    
    all_valid = True
    
    # Check accuracies
    if metrics_found['accuracies']:
        print(f"✓ Found {len(metrics_found['accuracies'])} accuracy values")
        invalid_acc = [a for a in metrics_found['accuracies'] if a < 0 or a > 1]
        if invalid_acc:
            print(f"  ❌ Invalid accuracies found: {invalid_acc}")
            all_valid = False
        else:
            print(f"  ✓ All accuracies in valid range [0, 1]")
            print(f"    Range: {min(metrics_found['accuracies']):.4f} - {max(metrics_found['accuracies']):.4f}")
    
    # Check F1 scores
    if metrics_found['f1_scores']:
        print(f"✓ Found {len(metrics_found['f1_scores'])} F1 scores")
        invalid_f1 = [f for f in metrics_found['f1_scores'] if f < 0 or f > 1]
        if invalid_f1:
            print(f"  ❌ Invalid F1 scores found: {invalid_f1}")
            all_valid = False
        else:
            print(f"  ✓ All F1 scores in valid range [0, 1]")
            print(f"    Range: {min(metrics_found['f1_scores']):.4f} - {max(metrics_found['f1_scores']):.4f}")
    
    # Check precisions
    if metrics_found['precisions']:
        print(f"✓ Found {len(metrics_found['precisions'])} precision values")
        invalid_prec = [p for p in metrics_found['precisions'] if p < 0 or p > 1]
        if invalid_prec:
            print(f"  ❌ Invalid precisions found: {invalid_prec}")
            all_valid = False
        else:
            print(f"  ✓ All precisions in valid range [0, 1]")
            print(f"    Range: {min(metrics_found['precisions']):.4f} - {max(metrics_found['precisions']):.4f}")
    
    # Check recalls
    if metrics_found['recalls']:
        print(f"✓ Found {len(metrics_found['recalls'])} recall values")
        invalid_rec = [r for r in metrics_found['recalls'] if r < 0 or r > 1]
        if invalid_rec:
            print(f"  ❌ Invalid recalls found: {invalid_rec}")
            all_valid = False
        else:
            print(f"  ✓ All recalls in valid range [0, 1]")
            print(f"    Range: {min(metrics_found['recalls']):.4f} - {max(metrics_found['recalls']):.4f}")
    
    print()
    print("=" * 80)
    if all_valid:
        print("✅ All metrics are within expected ranges!")
    else:
        print("❌ Some metrics are outside expected ranges")
    print("=" * 80)
    
    return all_valid

if __name__ == "__main__":
    notebook_path = "mental-health-prediction-with-machine-learning.ipynb"
    extract_metrics_from_notebook(notebook_path)
