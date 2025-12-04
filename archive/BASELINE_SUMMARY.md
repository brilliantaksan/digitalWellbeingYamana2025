# Baseline Model Results Summary

**Project:** Mental Health Prediction from Digital Behavior Data  
**Institution:** Waseda University - Yamana Lab  
**Dataset:** Digital Health and Mental Wellness (3,500 samples, 24 features)  
**Date:** November 13, 2025

---

## Executive Summary

Successfully executed baseline machine learning models on the mental health prediction dataset. The models predict the `high_risk_flag` target variable based on digital behavior patterns including screen time, sleep quality, stress levels, and other lifestyle indicators.

---

## Dataset Overview

- **Total Samples:** 3,500
- **Features:** 24 (including demographics, digital behavior, and mental health scores)
- **Target Variable:** `high_risk_flag` (binary classification)
- **Train/Test Split:** 80/20 (2,800 train / 700 test samples)
- **Preprocessing:**
  - Categorical encoding (Label Encoding)
  - Feature scaling (MinMax Normalization)
  - Stratified sampling to maintain class balance

---

## Baseline Model Performance

| Rank | Model | Accuracy | F1-Score (Weighted) |
|------|-------|----------|---------------------|
| 1 | **Random Forest** | **0.8857** | **0.8743** |
| 2 | **CatBoost** | **0.8814** | **0.8709** |
| 3 | Gradient Boosting | 0.8800 | 0.8707 |
| 4 | XGBoost | 0.8686 | 0.8589 |
| 5 | AdaBoost | 0.8614 | 0.8438 |
| 6 | SVM | 0.8586 | 0.8382 |
| 7 | Logistic Regression | 0.8414 | 0.8128 |
| 8 | KNN | 0.8186 | 0.7914 |
| 9 | Naive Bayes | 0.8129 | 0.8094 |
| 10 | Decision Tree | 0.7857 | 0.7909 |

---

## Key Findings

### Best Performing Model
**Random Forest Classifier**
- Accuracy: 88.57%
- F1-Score: 87.43%
- Configuration: 200 estimators, random_state=42

### Top 3 Models
1. **Random Forest** - Best overall performance with strong generalization (88.57%)
2. **CatBoost** - Excellent performance, handles categorical features natively (88.14%)
3. **Gradient Boosting** - Very close third, excellent for sequential learning (88.00%)

### Model Insights
- **Ensemble methods** (Random Forest, CatBoost, Gradient Boosting, XGBoost) significantly outperform single models
- **Tree-based models** show superior performance for this dataset
- **Advanced boosting** (CatBoost, XGBoost) perform exceptionally well, nearly matching Random Forest
- **Linear models** (Logistic Regression) achieve respectable 84% accuracy
- **Simple models** (Decision Tree, KNN) show lower performance, suggesting complex feature interactions
- **Top 4 models** all achieve >86.5% accuracy, showing strong predictive capability

---

## Next Steps for Optimization

### 1. Hyperparameter Tuning
- Grid Search / Random Search for top 3 models
- Focus on Random Forest parameters: n_estimators, max_depth, min_samples_split
- Optimize Gradient Boosting learning rate and tree depth

### 2. Feature Engineering
- Analyze feature importance from Random Forest
- Create interaction features between digital habits and mental health scores
- Consider polynomial features for non-linear relationships

### 3. Advanced Models
- Install and test XGBoost (expected high performance)
- Test CatBoost for categorical feature handling
- Explore Neural Networks for deep learning approach

### 4. Model Evaluation
- Detailed confusion matrix analysis
- ROC-AUC curves for all models
- Cross-validation for robust performance estimates
- Feature importance visualization

### 5. Exploratory Data Analysis (EDA)
- Correlation analysis between features
- Distribution analysis of key variables
- Identify potential outliers
- Class imbalance investigation

---

## Technical Notes

### Dependencies Used
```python
- pandas
- numpy
- scikit-learn (LogisticRegression, RandomForest, GradientBoosting, etc.)
- Standard preprocessing tools (LabelEncoder, MinMaxScaler)
```

### All Dependencies Installed ✅
```python
- xgboost ✓
- catboost ✓
```

### Reproducibility
- Random seed: 42
- Train/test split: stratified 80/20
- All results saved to `baseline_results.csv`

---

## Conclusion

The baseline models demonstrate strong predictive capability for mental health risk assessment based on digital behavior data. Random Forest achieves 88.57% accuracy, providing a solid foundation for further optimization. The next phase should focus on hyperparameter tuning, advanced ensemble methods (XGBoost, CatBoost), and comprehensive EDA to understand feature relationships.

---

**Status:** ✅ Baseline Complete  
**Next Action:** Proceed with EDA and hyperparameter optimization
