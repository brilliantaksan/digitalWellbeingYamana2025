# Requirements Document

## Introduction

This specification defines the requirements for conducting Exploratory Data Analysis (EDA) and overfitting diagnostics on the Mental Health Prediction from Digital Behavior Data project. Following the November 13, 2025 meeting with Professor Yamana, this phase focuses on understanding data quality, feature relationships, class balance, and model generalization before proceeding with advanced modeling techniques.

## Glossary

- **System**: The Jupyter notebook analysis environment containing EDA visualizations and overfitting diagnostics
- **Dataset**: Digital Health and Mental Wellness dataset with 3,500 samples and 24 features
- **Target Variable**: high_risk_flag (binary classification: 0 = low risk, 1 = high risk)
- **Baseline Models**: Previously trained machine learning models (Random Forest achieved 88.57% accuracy)
- **Class Imbalance**: Unequal distribution of target variable classes
- **Overfitting**: Model performs well on training data but poorly on test data
- **Feature Distribution**: Statistical spread and shape of feature values
- **Correlation**: Statistical relationship between two variables

## Requirements

### Requirement 1: Data Quality Assessment

**User Story:** As a researcher, I want to understand the quality and structure of my dataset, so that I can identify potential data issues before advanced modeling.

#### Acceptance Criteria

1. WHEN the System loads the dataset, THE System SHALL display the first 10 rows with all 24 columns
2. WHEN the System checks for missing values, THE System SHALL generate a summary table showing count and percentage of missing values per column
3. WHEN the System analyzes data types, THE System SHALL display a table showing feature names, data types, and unique value counts
4. THE System SHALL display basic statistical summaries (mean, median, std, min, max) for all numeric features
5. THE System SHALL identify and list all categorical features with their unique values

### Requirement 2: Target Variable Analysis

**User Story:** As a researcher, I want to analyze the distribution of the target variable, so that I can identify class imbalance issues that may affect model performance.

#### Acceptance Criteria

1. THE System SHALL generate a count plot showing the distribution of high_risk_flag values
2. THE System SHALL calculate and display the exact count and percentage for each class (0 and 1)
3. WHEN class imbalance exceeds 60:40 ratio, THE System SHALL display a warning message
4. THE System SHALL generate a pie chart visualizing the class distribution with percentage labels
5. THE System SHALL calculate the imbalance ratio (majority class / minority class)

### Requirement 3: Numeric Feature Distribution Analysis

**User Story:** As a researcher, I want to visualize the distribution of all numeric features, so that I can identify skewness, outliers, and potential data quality issues.

#### Acceptance Criteria

1. THE System SHALL generate histograms with KDE (Kernel Density Estimation) overlays for all numeric features
2. THE System SHALL generate boxplots for all numeric features to identify outliers
3. THE System SHALL calculate and display skewness and kurtosis values for each numeric feature
4. THE System SHALL arrange visualizations in a grid layout with maximum 3 plots per row
5. WHEN a feature shows extreme skewness (absolute value > 2), THE System SHALL highlight it in the summary

### Requirement 4: Correlation Analysis

**User Story:** As a researcher, I want to understand relationships between features, so that I can identify multicollinearity and feature redundancy.

#### Acceptance Criteria

1. THE System SHALL generate a correlation heatmap for all numeric features using a diverging color scheme
2. THE System SHALL annotate the heatmap with correlation coefficient values
3. THE System SHALL identify and list feature pairs with correlation coefficients above 0.8 or below -0.8
4. THE System SHALL generate a correlation matrix specifically between features and the target variable
5. THE System SHALL rank features by their absolute correlation with the target variable

### Requirement 5: Feature Recommendation Analysis

**User Story:** As a researcher, I want recommendations on which features to keep, drop, or merge, so that I can optimize my feature set for modeling.

#### Acceptance Criteria

1. WHEN features have correlation above 0.95, THE System SHALL recommend dropping one of the redundant features
2. WHEN features have zero or near-zero variance (std < 0.01), THE System SHALL recommend dropping those features
3. WHEN features have more than 50% missing values, THE System SHALL recommend dropping those features
4. WHEN features have absolute correlation with target below 0.05, THE System SHALL flag them as potentially uninformative
5. THE System SHALL generate a summary table with feature names and recommended actions (keep, drop, investigate)

### Requirement 6: Overfitting Detection via Train-Test Comparison

**User Story:** As a researcher, I want to compare model performance on training and test sets, so that I can detect overfitting in my baseline models.

#### Acceptance Criteria

1. THE System SHALL retrain the top 3 baseline models (Random Forest, CatBoost, Gradient Boosting) on the training set
2. THE System SHALL calculate accuracy and F1-score for both training and test sets
3. THE System SHALL generate a bar chart comparing train vs test performance for each model
4. WHEN the training accuracy exceeds test accuracy by more than 5%, THE System SHALL flag the model as potentially overfitting
5. THE System SHALL calculate and display the overfitting gap (train_score - test_score) for each model

### Requirement 7: Cross-Validation Analysis

**User Story:** As a researcher, I want to perform k-fold cross-validation on my models, so that I can assess their generalization capability more robustly.

#### Acceptance Criteria

1. THE System SHALL perform 5-fold cross-validation on the top 3 baseline models
2. THE System SHALL calculate mean and standard deviation of accuracy scores across folds
3. THE System SHALL generate box plots showing score distribution across folds for each model
4. WHEN standard deviation exceeds 0.05, THE System SHALL flag the model as having high variance
5. THE System SHALL compare cross-validation mean scores with original test scores

### Requirement 8: Confusion Matrix Analysis

**User Story:** As a researcher, I want to analyze confusion matrices for my models, so that I can understand which classes are being misclassified.

#### Acceptance Criteria

1. THE System SHALL generate confusion matrices for the top 3 baseline models on the test set
2. THE System SHALL display confusion matrices as heatmaps with count annotations
3. THE System SHALL calculate and display precision, recall, and F1-score for each class
4. THE System SHALL identify which class has higher misclassification rate
5. WHEN false negatives exceed false positives by more than 20%, THE System SHALL flag potential class bias

### Requirement 9: Classification Report Generation

**User Story:** As a researcher, I want detailed classification reports for my models, so that I can understand per-class performance metrics.

#### Acceptance Criteria

1. THE System SHALL generate classification reports for the top 3 baseline models
2. THE System SHALL display precision, recall, F1-score, and support for each class
3. THE System SHALL calculate macro and weighted averages for all metrics
4. THE System SHALL generate a comparison table showing all metrics side-by-side for the 3 models
5. THE System SHALL highlight the best performing model for each metric

### Requirement 10: Summary Documentation

**User Story:** As a researcher, I want a comprehensive markdown summary of all findings, so that I can present results to my professor and document my analysis.

#### Acceptance Criteria

1. THE System SHALL generate a markdown cell titled "EDA & Overfitting Summary"
2. THE System SHALL document data imbalance findings with specific percentages
3. THE System SHALL list features recommended for removal or investigation
4. THE System SHALL document overfitting analysis results with specific metrics
5. THE System SHALL provide 3-5 concrete next improvement ideas based on the analysis
