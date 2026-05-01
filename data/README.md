# Data Directory

This folder is **not included in the repository** due to file size constraints (>5GB).

## How to populate it

Run the data pipeline which will automatically download, clean, and process the dataset:

```bash
python src/data_processing.py
```

This will create:
- `data/raw/ecommerce_data.csv` — original Kaggle dataset (~5GB)
- `data/processed/ecommerce_processed.csv` — cleaned, feature-engineered data ready for analysis

## Dataset Source

[eCommerce Behavior Data from Multi-Category Store](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store)

You will need a Kaggle account and `kagglehub` installed (`pip install kagglehub`).
