import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_funnel_chart(df, output_path="outputs/charts/funnel_analysis.png"):
    """
    Generates a funnel visualization (View -> Cart -> Purchase).
    """
    print("Generating Funnel Chart...")
    funnel_data = df['event_type'].value_counts().reindex(['view', 'cart', 'purchase']).reset_index()
    funnel_data.columns = ['Stage', 'Count']
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Count', y='Stage', data=funnel_data, palette='viridis')
    plt.title('User Conversion Funnel')
    plt.xlabel('Number of Users')
    plt.ylabel('Funnel Stage')
    
    # Add labels
    for i, count in enumerate(funnel_data['Count']):
        plt.text(count, i, f' {int(count)}', va='center')
        
    plt.tight_layout()
    plt.savefig(output_path)
    print(f"Funnel chart saved to {output_path}")

def generate_retention_heatmap(df, output_path="outputs/charts/retention_heatmap.png"):
    """
    Generates a retention heatmap based on signup_date and event_time.
    """
    print("Generating Retention Heatmap...")
    df['event_date'] = pd.to_datetime(df['event_time']).dt.date
    df['signup_date'] = pd.to_datetime(df['signup_date']).dt.date
    
    # Calculate days since signup
    df['seniority'] = (df['event_date'] - df['signup_date']).apply(lambda x: x.days)
    
    # Group by cohort and seniority
    cohort_counts = df.groupby(['signup_date', 'seniority'])['user_id'].nunique().reset_index()
    cohort_pivot = cohort_counts.pivot(index='signup_date', columns='seniority', values='user_id')
    
    # Calculate percentages relative to day 0 (size of cohort)
    cohort_size = cohort_pivot.iloc[:, 0]
    retention = cohort_pivot.divide(cohort_size, axis=0)
    
    # Plotting
    plt.figure(figsize=(12, 8))
    sns.heatmap(retention.iloc[:15, :15], annot=True, fmt='.0%', cmap='YlGnBu')
    plt.title('User Retention Heatmap (First 15 Days)')
    plt.xlabel('Days Since Signup')
    plt.ylabel('Cohort (Signup Date)')
    
    plt.tight_layout()
    plt.savefig(output_path)
    print(f"Retention heatmap saved to {output_path}")

def run_reporting():
    data_path = "data/processed/ecommerce_processed.csv"
    if not os.path.exists(data_path):
        print("Data not found. Run data_processing.py first.")
        return

    df = pd.read_csv(data_path)
    os.makedirs("outputs/charts", exist_ok=True)
    
    generate_funnel_chart(df)
    generate_retention_heatmap(df)
    print("Reporting complete!")

if __name__ == "__main__":
    run_reporting()
