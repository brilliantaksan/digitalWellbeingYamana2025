#!/usr/bin/env python3
"""
Baseline Model Execution Script
Waseda University - Yamana Lab
Mental Health Prediction from Digital Behavior Data
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, f1_score, classification_report
from xgboost import XGBClassifier
from catboost import CatBoostClassifier
import warnings
warnings.filterwarnings("ignore")

print("="*60)
print("BASELINE MODEL EXECUTION")
print("Mental Health Prediction with Machine Learning")
print("="*60)

# Load dataset
print("\n[1/4] Loading dataset...")
df = pd.read_csv("digitalHabitsAndMentalHealth.csv")
print(f"✓ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# Preprocessing
print("\n[2/4] Preprocessing data...")
X = df.drop(['id', 'high_risk_flag'], axis=1)
y = df['high_risk_flag']

# Encode categorical variables
categorical_cols = ['gender', 'region', 'income_level', 'education_level', 'daily_role', 'device_type']
le = LabelEncoder()
for col in categorical_cols:
    if col in X.columns:
        X[col] = le.fit_transform(X[col])

# Scale features
scaler = MinMaxScaler()
X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, stratify=y, random_state=42
)
print(f"✓ Train set: {X_train.shape[0]} samples")
print(f"✓ Test set: {X_test.shape[0]} samples")

# Define models
print("\n[3/4] Training baseline models...")
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000),
    'Random Forest': RandomForestClassifier(n_estimators=200, random_state=42),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=200, random_state=42),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'KNN': KNeighborsClassifier(n_neighbors=5),
    'SVM': SVC(probability=True, random_state=42),
    'Naive Bayes': GaussianNB(),
    'XGBoost': XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42),
    'AdaBoost': AdaBoostClassifier(n_estimators=200, random_state=42),
    'CatBoost': CatBoostClassifier(verbose=0, random_state=42)
}

# Train and evaluate
results = []
for name, model in models.items():
    print(f"  Training {name}...")
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average='weighted')
    
    results.append({
        'Model': name,
        'Accuracy': accuracy,
        'F1-Score': f1
    })

# Display results
print("\n[4/4] Results Summary")
print("="*60)
results_df = pd.DataFrame(results)
results_df = results_df.sort_values('Accuracy', ascending=False)

print("\n" + results_df.to_string(index=False))

# Best model
best_model = results_df.iloc[0]
print("\n" + "="*60)
print(f"BEST MODEL: {best_model['Model']}")
print(f"Accuracy: {best_model['Accuracy']:.4f}")
print(f"F1-Score: {best_model['F1-Score']:.4f}")
print("="*60)

# Save results
results_df.to_csv('baseline_results.csv', index=False)
print("\n✓ Results saved to 'baseline_results.csv'")
print("\nBaseline execution complete!")
