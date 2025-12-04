#!/usr/bin/env python3
"""
Validation script for the EDA and Overfitting Analysis notebook.
This script performs final validation checks on the notebook.
"""

import json
import sys

def validate_notebook(notebook_path):
    """Validate the notebook structure and content."""
    
    print("=" * 80)
    print("FINAL VALIDATION AND CLEANUP")
    print("=" * 80)
    print()
    
    # Load the notebook
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            notebook = json.load(f)
    except Exception as e:
        print(f"❌ ERROR: Could not load notebook: {e}")
        return False
    
    print("✓ Notebook loaded successfully")
    
    # Check notebook structure
    if 'cells' not in notebook:
        print("❌ ERROR: Notebook has no cells")
        return False
    
    cells = notebook['cells']
    print(f"✓ Notebook contains {len(cells)} cells")
    print()
    
    # Analyze cell types
    markdown_cells = [c for c in cells if c.get('cell_type') == 'markdown']
    code_cells = [c for c in cells if c.get('cell_type') == 'code']
    
    print(f"  - Markdown cells: {len(markdown_cells)}")
    print(f"  - Code cells: {len(code_cells)}")
    print()
    
    # Check for key sections
    print("Checking for required sections...")
    required_sections = [
        ("Comprehensive EDA and Overfitting Analysis", ["Comprehensive EDA", "Overfitting Analysis"]),
        ("Data Quality Assessment", ["Missing Value Analysis", "Data Quality"]),
        ("Target Variable Analysis", ["Target Variable Analysis", "Target Distribution"]),
        ("Feature Distribution Analysis", ["Feature Distribution", "Distribution Analysis"]),
        ("Correlation Analysis", ["Correlation Analysis", "Correlation Heatmap"]),
        ("Feature Recommendations", ["Feature Recommendations", "Feature Engineering"]),
        ("Overfitting Detection", ["Overfitting Detection", "Train-Test Comparison"]),
        ("Cross-Validation Analysis", ["Cross-Validation", "CV Analysis"]),
        ("Confusion Matrix Analysis", ["Confusion Matrix", "Misclassification"]),
        ("Classification Reports", ["Classification Report", "Per-class Metrics"]),
        ("EDA & Overfitting Summary", ["EDA & Overfitting Summary", "Summary"])
    ]
    
    found_sections = []
    for section_name, search_terms in required_sections:
        found = False
        for cell in markdown_cells:
            content = ''.join(cell.get('source', []))
            if any(term in content for term in search_terms):
                found_sections.append(section_name)
                print(f"  ✓ Found: {section_name}")
                found = True
                break
        if not found:
            print(f"  ⚠ Missing: {section_name}")
    
    print()
    print(f"Found {len(found_sections)}/{len(required_sections)} required sections")
    print()
    
    # Check for executed cells (cells with outputs)
    executed_code_cells = [c for c in code_cells if c.get('outputs')]
    print(f"Code cells with outputs: {executed_code_cells.__len__()}/{len(code_cells)}")
    
    if len(executed_code_cells) < len(code_cells):
        print("  ⚠ WARNING: Not all code cells have been executed")
        print(f"    {len(code_cells) - len(executed_code_cells)} cells without outputs")
    else:
        print("  ✓ All code cells have been executed")
    
    print()
    
    # Check for errors in outputs
    print("Checking for errors in cell outputs...")
    errors_found = []
    for i, cell in enumerate(code_cells):
        outputs = cell.get('outputs', [])
        for output in outputs:
            if output.get('output_type') == 'error':
                errors_found.append((i, output.get('ename', 'Unknown'), output.get('evalue', '')))
    
    if errors_found:
        print(f"  ❌ Found {len(errors_found)} error(s):")
        for cell_idx, error_name, error_value in errors_found:
            print(f"    - Cell {cell_idx}: {error_name}: {error_value}")
    else:
        print("  ✓ No errors found in cell outputs")
    
    print()
    
    # Summary
    print("=" * 80)
    print("VALIDATION SUMMARY")
    print("=" * 80)
    
    all_checks_passed = (
        len(found_sections) == len(required_sections) and
        len(errors_found) == 0
    )
    
    if all_checks_passed:
        print("✓ All validation checks passed!")
        print()
        print("The notebook is ready for:")
        print("  - Presentation to Professor Yamana")
        print("  - Final review and commit")
        print("  - Further analysis based on findings")
    else:
        print("⚠ Some validation checks did not pass:")
        if len(found_sections) < len(required_sections):
            print(f"  - Missing {len(required_sections) - len(found_sections)} required sections")
        if errors_found:
            print(f"  - {len(errors_found)} error(s) in cell outputs")
    
    print()
    return all_checks_passed

if __name__ == "__main__":
    notebook_path = "mental-health-prediction-with-machine-learning.ipynb"
    success = validate_notebook(notebook_path)
    sys.exit(0 if success else 1)
