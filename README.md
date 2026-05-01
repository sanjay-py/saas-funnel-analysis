# 📊 Product Analytics & A/B Testing: Conversion Optimization

An end-to-end data analysis project identifying funnel bottlenecks and evaluating UI/UX experiments on **2M+ e-commerce events**.

## 🚨 Problem Statement
Current user conversion is hindered by a significant drop-off at the top of the funnel. The business goal is to identify exactly where users are leaving and validate if specific UI changes (A/B Test) can improve the bottom-line conversion.

## 📊 Key Findings (The Story)
* **Bottom-up Funnel**: Analyzed **1.94 Million** product views, revealing a staggering **98.6% drop-off** before cart addition.
* **Conversion Baseline**: Found a baseline conversion rate of **1.65%** from initial view to purchase.
* **A/B Test Outcome**: Tested a checkout variant which showed **non-significant results** (7.59% vs 7.64% Control). 
* **The Decision**: Recommended **rejecting the variant** and shifting focus to the "Product Detail Page" to fix the initial 98% engagement leak.

## ⚙️ Project Structure
- `data/`: Automated pipeline processing 5GB raw data into an analysis-ready format.
- `src/`: Custom Python modules for data cleaning, A/B significance testing, and automated chart generation.
- `sql/`: Complex CTE-based queries for Funnel and Cohort Analysis.
- `outputs/`: Pre-generated visual reports (`funnel_analysis.png`, `retention_heatmap.png`).

## 🚀 Impact & Recommendation
By shifting engineering resources from checkout optimization to product engagement (fixing the 98% drop), the business can theoretically increase conversion by X% compared to the failed checkout experiment.
