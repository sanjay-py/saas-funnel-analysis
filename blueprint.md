# 📊 Product Analytics & A/B Testing Project

## 🎯 Objective

Analyze user behavior across a product funnel, identify drop-offs, and design an A/B test to improve conversion rates.

---

Dataset:
```python
import kagglehub

# Download latest version
path = kagglehub.dataset_download("mkechinov/ecommerce-behavior-data-from-multi-category-store")

print("Path to dataset files:", path)
```

# 🏗️ Project Structure

```
product-analytics-project/
│
├── data/
│   ├── raw/                  # Original dataset (Kaggle)
│   ├── processed/            # Cleaned + transformed data
│
├── sql/
│   ├── funnel_analysis.sql
│   ├── retention_analysis.sql
│   ├── ab_test_analysis.sql
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_funnel_analysis.ipynb
│   ├── 03_retention_analysis.ipynb
│   ├── 04_ab_testing.ipynb
│
├── dashboard/
│   ├── powerbi_dashboard.pbix
│
├── src/
│   ├── data_processing.py
│   ├── ab_testing.py
│
├── outputs/
│   ├── charts/
│   ├── reports/
│
├── README.md
└── requirements.txt
```

---

# 📊 Step-by-Step Workflow

## Step 1: Data Cleaning & Preparation

* Handle missing values
* Convert `event_time` to datetime
* Remove duplicates
* Filter relevant events (view, cart, purchase)

---

## Step 2: Data Modeling (IMPORTANT)

Create derived dataset:

### Add Columns:

* `signup_date` (first event per user)
* `session_id` (optional)
* `experiment_group` (random assignment: control / variant)

---

## Step 3: Funnel Analysis

### Funnel Stages:

* View → Cart → Purchase

### Tasks:

* Calculate conversion rate at each step
* Identify drop-offs

---

## Step 4: Cohort & Retention Analysis

### Metrics:

* Day 1 retention
* Day 7 retention

### Output:

* Cohort table
* Retention heatmap

---

## Step 5: A/B Testing

### Hypothesis:

Changing UI/UX improves conversion rate

### Groups:

* Control
* Variant

### Metrics:

* Conversion rate (cart → purchase)

### Statistical Test:

* t-test or chi-square

---

## Step 6: Dashboard (Power BI)

### Include:

* Funnel visualization
* Conversion rates
* Retention heatmap
* A/B test comparison

---

# 📈 Key Business Insights

* Identify biggest drop-off stage
* Measure impact of experiment
* Provide actionable recommendations

---

# 🧠 Skills Demonstrated

* SQL (CTEs, aggregations, funnel queries)
* Python (Pandas, statistical testing)
* Product Analytics (funnel, retention)
* A/B Testing (hypothesis, testing, decision)
* Data Visualization (Power BI)

---

# 🚀 Outcome

Improved understanding of user behavior and identified data-driven strategies to increase conversion and retention.

---

# 📌 Future Improvements

* Add real-time pipeline
* Use PySpark for large-scale data
* Deploy dashboard online
