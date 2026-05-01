import pandas as pd
from scipy.stats import chi2_contingency
import os

def run_ab_test(data_path="data/processed/ecommerce_processed.csv"):
    """
    Perform A/B testing on the 'cart' to 'purchase' conversion rate between Control and Variant.
    """
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"{data_path} not found. Run data_processing.py first.")
        
    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path)
    
    # Filter to only users who reached the cart stage
    cart_events = df[df['event_type'] == 'cart']['user_id'].unique()
    purchase_events = df[df['event_type'] == 'purchase']['user_id'].unique()
    
    # Build user-level metrics
    user_groups = df[['user_id', 'experiment_group']].drop_duplicates()
    user_groups['reached_cart'] = user_groups['user_id'].isin(cart_events)
    # They can only convert if they reached the cart
    user_groups['purchased'] = user_groups['user_id'].isin(purchase_events) & user_groups['reached_cart']
    
    # Filter to only users who reached the cart
    ab_df = user_groups[user_groups['reached_cart']]
    
    summary = ab_df.groupby('experiment_group')['purchased'].agg(['count', 'sum']).reset_index()
    summary.rename(columns={'count': 'Total_Cart_Users', 'sum': 'Total_Purchases'}, inplace=True)
    summary['Conversion_Rate'] = summary['Total_Purchases'] / summary['Total_Cart_Users']
    
    print("\n--- A/B Test Results Summary ---")
    print(summary)
    print("--------------------------------\n")
    
    # Statistical Test: Chi-Square
    # Create contingency table
    contingency_table = [
        [summary.loc[0, 'Total_Purchases'], summary.loc[0, 'Total_Cart_Users'] - summary.loc[0, 'Total_Purchases']],
        [summary.loc[1, 'Total_Purchases'], summary.loc[1, 'Total_Cart_Users'] - summary.loc[1, 'Total_Purchases']]
    ]
    
    chi2, p_val, dof, expected = chi2_contingency(contingency_table)
    
    print("--- Statistical Significance ---")
    print(f"Chi-Square Statistic: {chi2:.4f}")
    print(f"P-value: {p_val:.4f}")
    
    alpha = 0.05
    if p_val < alpha:
        print("Conclusion: Reject the null hypothesis. The difference in conversion rates IS statistically significant.")
    else:
        print("Conclusion: Fail to reject the null hypothesis. The difference is NOT statistically significant.")

if __name__ == "__main__":
    run_ab_test()
