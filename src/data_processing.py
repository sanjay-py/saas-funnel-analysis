import os
import kagglehub
import pandas as pd
import numpy as np

def download_data(destination="data/raw/ecommerce_data.csv"):
    """
    Downloads the dataset from Kaggle to the data/raw/ directory.
    """
    print("Downloading dataset from Kaggle...")
    path = kagglehub.dataset_download("mkechinov/ecommerce-behavior-data-from-multi-category-store")
    
    # Kaggle downloads a zip file which is extracted. 
    # Usually it's named 2019-Oct.csv or similar. Let's find the first csv file.
    import glob
    import shutil
    csv_files = glob.glob(os.path.join(path, "*.csv"))
    if not csv_files:
        raise FileNotFoundError("No CSV file found in downloaded Kaggle dataset.")
    
    source_file = csv_files[0]
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copy(source_file, destination)
    print(f"Data saved to {destination}")
    return destination

def load_and_clean_data(filepath="data/raw/ecommerce_data.csv"):
    """
    Loads data, converts timestamps, removes duplicates, and filters relevant events.
    Because the file is large, we might want to sample it for this project outline.
    """
    print(f"Loading data from {filepath}...")
    # Read a sample to manage memory usage for the project execution.
    df = pd.read_csv(filepath, nrows=2000000) 
    
    print("Cleaning data (removing NA user_id, duplicates, parsing dates)...")
    df = df.dropna(subset=['user_id', 'event_type'])
    df['event_time'] = pd.to_datetime(df['event_time'])
    df = df.drop_duplicates()
    
    # Filter only relevant events
    valid_events = ['view', 'cart', 'purchase']
    df = df[df['event_type'].isin(valid_events)]
    
    return df

def feature_engineering(df):
    """
    Creates derived datasets with signup date and random experiment assignment.
    """
    print("Engineering features...")
    # Add signup_date (first event per user)
    user_signup = df.groupby('user_id')['event_time'].min().reset_index()
    user_signup.rename(columns={'event_time': 'signup_date'}, inplace=True)
    df = df.merge(user_signup, on='user_id', how='left')
    
    # Assign users randomly to control or variant for A/B testing downstream
    np.random.seed(42)  # For reproducibility
    unique_users = df['user_id'].unique()
    groups = np.random.choice(['Control', 'Variant'], size=len(unique_users), p=[0.5, 0.5])
    user_experiments = pd.DataFrame({'user_id': unique_users, 'experiment_group': groups})
    
    df = df.merge(user_experiments, on='user_id', how='left')
    return df

def process_pipeline():
    raw_path = download_data()
    cleaned_df = load_and_clean_data(raw_path)
    final_df = feature_engineering(cleaned_df)
    
    out_path = "data/processed/ecommerce_processed.csv"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    print(f"Saving processed data to {out_path}...")
    final_df.to_csv(out_path, index=False)
    print("Pipeline complete!")

if __name__ == "__main__":
    process_pipeline()
