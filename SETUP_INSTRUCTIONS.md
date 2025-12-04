# Setup Instructions

## Environment Setup for Mental Health Prediction Project

### Current Status
✅ Baseline models successfully executed  
✅ Dataset loaded and preprocessed  
✅ Results generated and saved  

### Installed Dependencies
The following packages are already available:
- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn

### Missing Dependencies (Optional for Advanced Models)

To run the complete notebook with XGBoost and CatBoost, install:

```bash
# Install XGBoost
pip install xgboost

# Install CatBoost
pip install catboost
```

Or install all at once:
```bash
pip install xgboost catboost
```

### Running the Baseline Script

```bash
python3 run_baseline.py
```

This will:
1. Load the dataset (`digitalHabitsAndMentalHealth.csv`)
2. Preprocess features (encoding + scaling)
3. Train 8 baseline models
4. Generate performance metrics
5. Save results to `baseline_results.csv`

### Running the Original Notebook

```bash
jupyter notebook mental-health-prediction-with-machine-learning.ipynb
```

**Note:** The notebook path references `/kaggle/input/` which needs to be updated to:
```python
df = pd.read_csv("digitalHabitsAndMentalHealth.csv")
```

### Files Generated
- `baseline_results.csv` - Model performance metrics
- `BASELINE_SUMMARY.md` - Comprehensive results summary
- `run_baseline.py` - Standalone execution script

### Next Steps
1. Review `BASELINE_SUMMARY.md` for detailed results
2. Install XGBoost and CatBoost (optional)
3. Proceed with EDA (Exploratory Data Analysis)
4. Hyperparameter tuning for top models
5. Feature importance analysis

### Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'xgboost'`  
**Solution:** Run `pip install xgboost catboost`

**Issue:** Dataset path error in notebook  
**Solution:** Update the path from `/kaggle/input/...` to `digitalHabitsAndMentalHealth.csv`

**Issue:** Python command not found  
**Solution:** Use `python3` instead of `python`
