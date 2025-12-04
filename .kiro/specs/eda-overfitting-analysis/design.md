# Design Document

## Overview

This design document outlines the technical approach for implementing comprehensive Exploratory Data Analysis (EDA) and overfitting diagnostics in a Jupyter notebook environment. The solution will add new cells to the existing `mental-health-prediction-with-machine-learning.ipynb` notebook, focusing on visual analysis, statistical testing, and model validation techniques.

The design follows a modular approach where each requirement is implemented as a separate notebook section with clear markdown headers, making it easy for the researcher to navigate and present findings to Professor Yamana.

## Architecture

### High-Level Structure

```
Jupyter Notebook (mental-health-prediction-with-machine-learning.ipynb)
│
├── Existing Sections (preserved)
│   ├── Data Loading
│   ├── Initial EDA (basic)
│   └── Baseline Model Training
│
└── New Sections (to be added)
    ├── Section A: Comprehensive Data Quality Assessment
    ├── Section B: Target Variable Analysis
    ├── Section C: Feature Distribution Analysis
    ├── Section D: Correlation Analysis
    ├── Section E: Feature Recommendations
    ├── Section F: Overfitting Detection
    ├── Section G: Cross-Validation Analysis
    ├── Section H: Confusion Matrix Analysis
    ├── Section I: Classification Reports
    └── Section J: Final Summary (Markdown)
```

### Data Flow

```
CSV Dataset → Pandas DataFrame → Preprocessing → Analysis & Visualization
                                                          ↓
                                                   Model Retraining
                                                          ↓
                                              Performance Comparison
                                                          ↓
                                                  Summary Report
```

## Components and Interfaces

### Component 1: Data Quality Analyzer

**Purpose:** Assess dataset completeness and structure

**Inputs:**
- `df`: Pandas DataFrame (loaded dataset)

**Outputs:**
- Missing value summary table
- Data type summary
- Statistical summary for numeric features
- Categorical feature list

**Key Functions:**
```python
def analyze_data_quality(df):
    """
    Analyzes data quality metrics
    Returns: dict with missing_values, dtypes, stats, categorical_features
    """
    pass

def display_missing_values(df):
    """
    Creates visualization of missing values
    Returns: matplotlib figure
    """
    pass
```

**Libraries:**
- pandas (data manipulation)
- matplotlib/seaborn (visualization)

### Component 2: Target Distribution Analyzer

**Purpose:** Analyze class balance in target variable

**Inputs:**
- `y`: Target variable series (high_risk_flag)

**Outputs:**
- Count plot
- Pie chart
- Class distribution statistics
- Imbalance warning (if applicable)

**Key Functions:**
```python
def analyze_target_distribution(y):
    """
    Analyzes target variable distribution
    Returns: dict with counts, percentages, imbalance_ratio
    """
    pass

def plot_target_distribution(y):
    """
    Creates count plot and pie chart
    Returns: matplotlib figure with subplots
    """
    pass
```

**Libraries:**
- pandas
- matplotlib
- seaborn

### Component 3: Feature Distribution Analyzer

**Purpose:** Visualize and analyze numeric feature distributions

**Inputs:**
- `df`: DataFrame with numeric features
- `numeric_cols`: List of numeric column names

**Outputs:**
- Grid of histograms with KDE
- Grid of boxplots
- Skewness and kurtosis table

**Key Functions:**
```python
def plot_feature_distributions(df, numeric_cols):
    """
    Creates histogram grid with KDE overlays
    Returns: matplotlib figure
    """
    pass

def plot_feature_boxplots(df, numeric_cols):
    """
    Creates boxplot grid for outlier detection
    Returns: matplotlib figure
    """
    pass

def calculate_distribution_stats(df, numeric_cols):
    """
    Calculates skewness and kurtosis
    Returns: pandas DataFrame with stats
    """
    pass
```

**Libraries:**
- pandas
- matplotlib
- seaborn
- scipy.stats (for skewness, kurtosis)

### Component 4: Correlation Analyzer

**Purpose:** Identify feature relationships and multicollinearity

**Inputs:**
- `df`: DataFrame with numeric features
- `target_col`: Name of target column

**Outputs:**
- Correlation heatmap
- High correlation pairs list
- Target correlation ranking

**Key Functions:**
```python
def plot_correlation_heatmap(df):
    """
    Creates annotated correlation heatmap
    Returns: matplotlib figure
    """
    pass

def find_high_correlations(corr_matrix, threshold=0.8):
    """
    Identifies highly correlated feature pairs
    Returns: list of tuples (feature1, feature2, correlation)
    """
    pass

def rank_features_by_target_correlation(df, target_col):
    """
    Ranks features by correlation with target
    Returns: pandas DataFrame sorted by absolute correlation
    """
    pass
```

**Libraries:**
- pandas
- numpy
- seaborn
- matplotlib

### Component 5: Feature Recommender

**Purpose:** Provide actionable feature engineering recommendations

**Inputs:**
- `df`: DataFrame
- `corr_matrix`: Correlation matrix
- `target_col`: Target column name

**Outputs:**
- Recommendation table (feature, action, reason)

**Key Functions:**
```python
def generate_feature_recommendations(df, corr_matrix, target_col):
    """
    Analyzes features and generates recommendations
    Returns: pandas DataFrame with columns [feature, action, reason]
    """
    pass

def identify_redundant_features(corr_matrix, threshold=0.95):
    """
    Finds redundant features based on correlation
    Returns: list of features to drop
    """
    pass

def identify_low_variance_features(df, threshold=0.01):
    """
    Finds features with near-zero variance
    Returns: list of features to drop
    """
    pass
```

**Libraries:**
- pandas
- numpy

### Component 6: Overfitting Detector

**Purpose:** Compare train vs test performance to detect overfitting

**Inputs:**
- `X_train`, `X_test`: Feature matrices
- `y_train`, `y_test`: Target vectors
- `models`: Dictionary of trained models

**Outputs:**
- Train vs test comparison table
- Bar chart visualization
- Overfitting gap metrics

**Key Functions:**
```python
def evaluate_train_test_performance(model, X_train, X_test, y_train, y_test):
    """
    Calculates metrics on both train and test sets
    Returns: dict with train_acc, test_acc, train_f1, test_f1, gap
    """
    pass

def plot_train_test_comparison(results_dict):
    """
    Creates grouped bar chart comparing train vs test
    Returns: matplotlib figure
    """
    pass

def detect_overfitting(results_dict, threshold=0.05):
    """
    Flags models with overfitting based on threshold
    Returns: list of overfitting models
    """
    pass
```

**Libraries:**
- sklearn.metrics
- matplotlib
- pandas

### Component 7: Cross-Validation Analyzer

**Purpose:** Perform k-fold cross-validation for robust evaluation

**Inputs:**
- `models`: Dictionary of models
- `X`: Feature matrix
- `y`: Target vector
- `cv`: Number of folds (default=5)

**Outputs:**
- Cross-validation scores table
- Box plots of score distributions
- Variance analysis

**Key Functions:**
```python
def perform_cross_validation(model, X, y, cv=5):
    """
    Performs k-fold cross-validation
    Returns: dict with scores, mean, std
    """
    pass

def plot_cv_scores(cv_results_dict):
    """
    Creates box plots for CV score distributions
    Returns: matplotlib figure
    """
    pass

def analyze_cv_variance(cv_results_dict, threshold=0.05):
    """
    Identifies models with high variance
    Returns: list of high-variance models
    """
    pass
```

**Libraries:**
- sklearn.model_selection (cross_val_score)
- matplotlib
- seaborn
- pandas

### Component 8: Confusion Matrix Analyzer

**Purpose:** Analyze per-class prediction errors

**Inputs:**
- `models`: Dictionary of models
- `X_test`: Test features
- `y_test`: Test labels

**Outputs:**
- Confusion matrix heatmaps
- Per-class metrics
- Misclassification analysis

**Key Functions:**
```python
def generate_confusion_matrices(models, X_test, y_test):
    """
    Generates confusion matrices for all models
    Returns: dict of confusion matrices
    """
    pass

def plot_confusion_matrix(cm, model_name):
    """
    Creates annotated heatmap of confusion matrix
    Returns: matplotlib figure
    """
    pass

def analyze_misclassifications(cm):
    """
    Analyzes false positives and false negatives
    Returns: dict with FP, FN, bias_flag
    """
    pass
```

**Libraries:**
- sklearn.metrics (confusion_matrix)
- seaborn
- matplotlib
- numpy

### Component 9: Classification Report Generator

**Purpose:** Generate detailed per-class performance metrics

**Inputs:**
- `models`: Dictionary of models
- `X_test`: Test features
- `y_test`: Test labels

**Outputs:**
- Classification reports
- Comparison table
- Best model highlights

**Key Functions:**
```python
def generate_classification_reports(models, X_test, y_test):
    """
    Generates classification reports for all models
    Returns: dict of report dictionaries
    """
    pass

def create_comparison_table(reports_dict):
    """
    Creates side-by-side comparison of all metrics
    Returns: pandas DataFrame
    """
    pass

def highlight_best_performers(comparison_df):
    """
    Identifies best model for each metric
    Returns: dict with metric: best_model pairs
    """
    pass
```

**Libraries:**
- sklearn.metrics (classification_report)
- pandas

### Component 10: Summary Generator

**Purpose:** Create comprehensive markdown summary

**Inputs:**
- All analysis results from previous components

**Outputs:**
- Markdown-formatted summary cell

**Key Functions:**
```python
def generate_summary_markdown(analysis_results):
    """
    Creates formatted markdown summary
    Returns: string with markdown content
    """
    pass
```

**Libraries:**
- None (pure string formatting)

## Data Models

### Analysis Results Structure

```python
{
    'data_quality': {
        'missing_values': pd.DataFrame,
        'dtypes': pd.Series,
        'stats': pd.DataFrame,
        'categorical_features': list
    },
    'target_analysis': {
        'counts': dict,
        'percentages': dict,
        'imbalance_ratio': float,
        'warning': bool
    },
    'feature_distributions': {
        'skewness': pd.DataFrame,
        'kurtosis': pd.DataFrame,
        'extreme_skew_features': list
    },
    'correlations': {
        'matrix': pd.DataFrame,
        'high_pairs': list,
        'target_ranking': pd.DataFrame
    },
    'recommendations': pd.DataFrame,
    'overfitting': {
        'train_test_comparison': pd.DataFrame,
        'overfitting_models': list
    },
    'cross_validation': {
        'scores': dict,
        'high_variance_models': list
    },
    'confusion_matrices': dict,
    'classification_reports': dict,
    'summary': str
}
```

### Model Performance Structure

```python
{
    'model_name': {
        'train_accuracy': float,
        'test_accuracy': float,
        'train_f1': float,
        'test_f1': float,
        'overfitting_gap': float,
        'cv_scores': np.array,
        'cv_mean': float,
        'cv_std': float,
        'confusion_matrix': np.array,
        'classification_report': dict
    }
}
```

## Error Handling

### Data Loading Errors

```python
try:
    df = pd.read_csv('digitalHabitsAndMentalHealth.csv')
except FileNotFoundError:
    print("Error: Dataset file not found. Please check the file path.")
    # Provide alternative path suggestions
except pd.errors.EmptyDataError:
    print("Error: Dataset file is empty.")
except Exception as e:
    print(f"Unexpected error loading data: {e}")
```

### Missing Data Handling

```python
# Check for missing values before analysis
if df.isnull().sum().sum() > 0:
    print("Warning: Missing values detected. Proceeding with available data.")
    # Document which features have missing values
```

### Model Training Errors

```python
try:
    model.fit(X_train, y_train)
except ValueError as e:
    print(f"Error training {model_name}: {e}")
    # Skip this model and continue with others
except Exception as e:
    print(f"Unexpected error with {model_name}: {e}")
```

### Visualization Errors

```python
try:
    plt.figure(figsize=(12, 8))
    # plotting code
    plt.show()
except Exception as e:
    print(f"Error creating visualization: {e}")
    # Continue with analysis even if visualization fails
```

## Testing Strategy

### Unit Testing Approach

Since this is a Jupyter notebook analysis (not production code), testing will be done through:

1. **Visual Inspection**: Each visualization will be manually reviewed for correctness
2. **Sanity Checks**: Add assertion statements to verify expected data ranges
3. **Incremental Execution**: Run cells one at a time to catch errors early

### Validation Checks

```python
# Example validation checks to include in notebook

# Check 1: Verify data loaded correctly
assert df.shape[0] == 3500, "Expected 3500 samples"
assert df.shape[1] == 24, "Expected 24 features"

# Check 2: Verify target variable exists
assert 'high_risk_flag' in df.columns, "Target variable missing"

# Check 3: Verify train-test split
assert len(X_train) + len(X_test) == len(df), "Train-test split mismatch"

# Check 4: Verify model predictions
assert len(y_pred) == len(y_test), "Prediction length mismatch"

# Check 5: Verify metric ranges
assert 0 <= accuracy <= 1, "Accuracy out of valid range"
```

### Expected Outputs Verification

For each component, document expected output characteristics:

- **Data Quality**: Should show 0 missing values (based on baseline summary)
- **Target Distribution**: Should show binary classes (0 and 1)
- **Correlations**: Should produce symmetric matrix with diagonal = 1.0
- **Confusion Matrix**: Should be 2x2 for binary classification
- **Metrics**: All should be between 0 and 1

### Performance Benchmarks

- **Execution Time**: Each section should complete within 30 seconds
- **Memory Usage**: Should not exceed 2GB RAM
- **Visualization Quality**: All plots should be readable at 1920x1080 resolution

## Implementation Notes

### Notebook Cell Organization

Each major section will be implemented as:
1. **Markdown Header Cell**: Section title and brief description
2. **Code Cell(s)**: Implementation with inline comments
3. **Output Cell**: Automatic display of results
4. **Markdown Summary Cell**: Key findings from that section

### Code Style Guidelines

- Use descriptive variable names
- Add comments for complex logic
- Keep functions focused (single responsibility)
- Use consistent naming conventions (snake_case)
- Limit line length to 88 characters (Black formatter standard)

### Visualization Standards

- **Figure Size**: (12, 8) for single plots, (15, 10) for grids
- **Color Scheme**: Use seaborn default palette for consistency
- **Font Sizes**: Title=16, Labels=12, Ticks=10
- **DPI**: 100 for notebook display
- **Grid**: Enable for better readability

### Library Versions

Ensure compatibility with:
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- scikit-learn >= 1.0.0
- scipy >= 1.7.0

### Reproducibility

- Set random seeds: `np.random.seed(42)`, `random_state=42`
- Document library versions in first cell
- Use fixed train-test split (80/20) matching baseline
- Save all figures with consistent naming convention

## Design Decisions and Rationales

### Decision 1: Notebook vs Separate Scripts

**Choice**: Implement in Jupyter notebook

**Rationale**:
- Professor expects notebook format for academic presentation
- Interactive exploration is valuable for EDA
- Easy to share visualizations and findings
- Matches existing project structure

### Decision 2: Minimal vs Comprehensive EDA

**Choice**: Comprehensive EDA with all requested analyses

**Rationale**:
- Professor specifically requested thorough EDA
- Need to identify all potential issues before advanced modeling
- Academic rigor requires complete documentation
- Better to have too much information than too little

### Decision 3: Reuse Baseline Models vs Retrain

**Choice**: Retrain models for overfitting analysis

**Rationale**:
- Need access to training set predictions (not saved in baseline)
- Ensures consistency with current data preprocessing
- Allows for cross-validation which requires retraining
- Minimal computational cost (models train quickly)

### Decision 4: Statistical Tests vs Visual Analysis

**Choice**: Prioritize visual analysis with supporting statistics

**Rationale**:
- Visualizations are more intuitive for presentation
- Professor can quickly grasp patterns from plots
- Statistics provide quantitative backup
- Aligns with typical EDA best practices

### Decision 5: Feature Recommendations Automation Level

**Choice**: Semi-automated recommendations with manual review

**Rationale**:
- Automated rules catch obvious issues (high correlation, zero variance)
- Domain knowledge still needed for final decisions
- Researcher maintains control over feature selection
- Reduces risk of removing important features

## Next Steps After Design Approval

1. Create detailed task breakdown in tasks.md
2. Implement each component incrementally
3. Test each section before moving to next
4. Generate final summary for professor review
5. Prepare presentation materials based on findings
