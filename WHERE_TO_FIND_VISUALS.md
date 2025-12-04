# 📍 Where to Find Each Visual in Your Notebook

## How to Navigate Your Notebook

Open `mental-health-prediction-with-machine-learning.ipynb` in Jupyter and use **Ctrl+F** (or Cmd+F on Mac) to search for these section titles.

---

## 🎯 The 5 Key Visuals & Where They Are

### 1. **Class Distribution Pie Chart** 
**Search for:** `"3.1 CREATE TARGET DISTRIBUTION VISUALIZATIONS"`

**What it shows:** A pie chart showing ~80% low-risk (blue) and ~20% high-risk (orange)

**Location in notebook:** 
- Section: **"3. Implement target variable analysis"**
- Cell output shows: Count plot + Pie chart side by side
- Look for: Two circular charts with percentages

**What to say:** "This shows the target is imbalanced: ~80% low-risk and ~20% high-risk. We need class weights/SMOTE to protect recall on the minority class."

---

### 2. **Correlation Heatmap**
**Search for:** `"5.1 CREATE CORRELATION HEATMAP"` or `"Correlation Heatmap of Numeric Features"`

**What it shows:** A colorful grid showing relationships between all features (red = positive correlation, blue = negative)

**Location in notebook:**
- Section: **"5. Implement correlation analysis"**
- Large square heatmap with numbers in each cell
- Colors range from blue (-1) to red (+1)

**What to say:** "This heatmap reveals which features are related. Mental health scores correlate with digital behavior patterns, confirming our hypothesis."

---

### 3. **Train vs Test Performance Bar Chart** ⭐ MOST IMPORTANT
**Search for:** `"7.4 TRAIN VS TEST PERFORMANCE VISUALIZATION"` or `"Train vs Test Accuracy"`

**What it shows:** Side-by-side bars comparing training (blue) vs test (orange) performance for each model

**Location in notebook:**
- Section: **"7. Implement overfitting detection"**
- Two charts: One for Accuracy, one for F1-Score
- Look for: Grouped bar charts with blue and orange bars

**What to say:** "This is the key finding - Random Forest's blue bar (100%) is much higher than its orange bar (88.57%), showing an 11.43% overfitting gap. Gradient Boosting has the smallest gap (91.64% vs 88.00%, 3.64%), while CatBoost is around 5.29%."

---

### 4. **Confusion Matrices** (3 heatmaps)
**Search for:** `"9.2 CONFUSION MATRIX VISUALIZATIONS"`

**What it shows:** Three 2x2 grids (one for each model) showing correct vs incorrect predictions

**Location in notebook:**
- Section: **"9. Implement confusion matrix analysis"**
- Three heatmaps side by side
- Each shows: True Negatives, False Positives, False Negatives, True Positives

**What to say:** "These matrices show each model is very strong on low-risk but misses many high-risk cases (FN >> FP). We need to raise high-risk recall."

**How to read them:**
- **Top-left (TN):** Correctly predicted low-risk (~540+)
- **Top-right (FP):** Incorrectly predicted high-risk (teens)
- **Bottom-left (FN):** Incorrectly predicted low-risk (mid-60s)
- **Bottom-right (TP):** Correctly predicted high-risk (70s)

---

### 5. **Cross-Validation Box Plots**
**Search for:** `"8.3 VISUALIZING CROSS-VALIDATION RESULTS"` or `"5-Fold Cross-Validation Score Distribution"`

**What it shows:** Box plots showing how stable each model is across different data splits

**Location in notebook:**
- Section: **"8. Implement cross-validation analysis"**
- Three box plots (one per model)
- Shows median line, quartiles, and outliers

**What to say:** "These box plots confirm our models are stable. The narrow boxes mean consistent performance across different data splits. All standard deviations are below 5%, which is excellent."

---

## 📊 Additional Helpful Visuals

### 6. **Feature Distribution Histograms**
**Search for:** `"4.1 CREATE HISTOGRAM VISUALIZATIONS"`

**What it shows:** Multiple small histograms showing the distribution of each feature

**Location:** Section 4 - Feature distribution analysis

**What to say:** "These show all features have reasonable distributions with no extreme outliers."

---

### 7. **Boxplots for Outlier Detection**
**Search for:** `"4.2 CREATE BOXPLOT VISUALIZATIONS"`

**What it shows:** Box plots for each feature to identify outliers

**Location:** Section 4 - Feature distribution analysis

**What to say:** "These confirm our data quality - minimal outliers across all features."

---

### 8. **CV vs Test Set Comparison**
**Search for:** `"8.5 CROSS-VALIDATION VS TEST SET COMPARISON"`

**What it shows:** Bar chart comparing cross-validation scores with test set scores

**Location:** Section 8 - Cross-validation analysis

**What to say:** "This validates our test results - CV scores match test scores, confirming our models generalize well."

---

## 🎯 Quick Navigation Tips

### Method 1: Search by Section Number
- **Section 3:** Target variable analysis (pie chart)
- **Section 5:** Correlation analysis (heatmap)
- **Section 7:** Overfitting detection (train vs test bars) ⭐
- **Section 8:** Cross-validation (box plots)
- **Section 9:** Confusion matrices

### Method 2: Search by Keywords
- Type `"='*80}"` to jump between major sections
- Type `"plt.title"` to find all charts
- Type `"VISUALIZATION"` to find visualization sections

### Method 3: Use Notebook Outline
- In Jupyter, click the "Table of Contents" icon (left sidebar)
- Navigate to markdown headers starting with `##`

---

## 📱 For Your Presentation

### **Minimum Visuals to Show (Top 3):**

1. **Train vs Test Bar Chart** (Section 7.4)
   - Shows the overfitting problem clearly
   - Most important finding

2. **Confusion Matrices** (Section 9.2)
   - Highlights strong low-risk recall and weaker high-risk recall
   - Easy to understand

3. **Correlation Heatmap** (Section 5.1)
   - Shows feature relationships
   - Looks professional

### **If You Have More Time (Add These):**

4. **Class Distribution Pie Chart** (Section 3.1)
   - Shows ~80/20 imbalance
   - Quick and clear

5. **Cross-Validation Box Plots** (Section 8.3)
   - Shows model stability
   - Validates findings

---

## 🖼️ Screenshot Tips

If you need to save images for a presentation:

1. **Right-click on any chart** in Jupyter
2. Select **"Save Image As..."**
3. Name it clearly (e.g., `train_vs_test_comparison.png`)

Or:

1. **Run the notebook** to generate all outputs
2. **Take screenshots** of the key visuals
3. Paste into PowerPoint/Google Slides

---

## 🎤 Presentation Order

Show visuals in this order for maximum impact:

1. **Start:** Class distribution pie chart
   - "Our target is imbalanced (~80/20), so we need class weights/SMOTE"

2. **Middle:** Correlation heatmap
   - "Features are related to mental health"

3. **Climax:** Train vs test bar chart ⭐
   - "But we found overfitting in Random Forest"

4. **Evidence:** Confusion matrices
   - "Models are strong on low-risk but miss many high-risk cases — we need to lift minority recall"

5. **Validation:** Cross-validation box plots
   - "These findings are stable and reliable"

---

## 💡 Pro Tip

**Before your presentation:**
1. Open the notebook
2. Run all cells (Cell → Run All)
3. Scroll through to make sure all visuals loaded
4. Bookmark the 5 key sections with browser bookmarks
5. Practice navigating between them

**During presentation:**
- Keep the notebook open
- Use Ctrl+F to jump to sections quickly
- Zoom in on charts (Ctrl/Cmd + Plus)
- Don't scroll too fast - let mentors see the visuals

---

## ✅ Checklist Before Presenting

- [ ] Notebook opens without errors
- [ ] All cells have been run (no `[*]` indicators)
- [ ] All 5 key visuals are visible
- [ ] You can navigate to each visual in <10 seconds
- [ ] You've practiced explaining each visual once

---

**You've got this! The visuals tell the story - you just need to guide your mentors through them.** 🚀
