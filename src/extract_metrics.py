import pandas as pd
import numpy as np

def extract():
    df = pd.read_csv('data/processed/ecommerce_processed.csv')
    
    print("--- 📊 GLOBAL FUNNEL METRICS ---")
    counts = df['event_type'].value_counts()
    views = counts.get('view', 0)
    carts = counts.get('cart', 0)
    purchases = counts.get('purchase', 0)
    
    print(f"Total Views: {views}")
    print(f"Total Carts: {carts}")
    print(f"Total Purchases: {purchases}")
    
    v_to_c = (carts / views) * 100 if views > 0 else 0
    c_to_p = (purchases / carts) * 100 if carts > 0 else 0
    print(f"View-to-Cart Conversion: {v_to_c:.2f}%")
    print(f"Cart-to-Purchase Conversion: {c_to_p:.2f}%")
    if views > 0:
        overall_drop = 100 - (purchases/views*100)
        print(f"Overall Drop-off (View -> Purchase): {overall_drop:.2f}%")
    
    print("\n--- 🧪 A/B TEST SEGMENTATION ---")
    cart_user_ids = df[df['event_type'] == 'cart']['user_id'].unique()
    purchase_user_ids = df[df['event_type'] == 'purchase']['user_id'].unique()
    
    user_groups = df[['user_id', 'experiment_group']].drop_duplicates()
    user_groups['reached_cart'] = user_groups['user_id'].isin(cart_user_ids)
    user_groups['purchased'] = user_groups['user_id'].isin(purchase_user_ids)
    
    ab_df = user_groups[user_groups['reached_cart']]
    summary = ab_df.groupby('experiment_group')['purchased'].agg(['count', 'sum']).reset_index()
    summary.columns = ['Group', 'Total_Cart_Users', 'Purchases']
    summary['Conv_Rate'] = (summary['Purchases'] / summary['Total_Cart_Users']) * 100
    
    print(summary.to_string(index=False))
    
    if len(summary) >= 2:
        ctrl_rate = summary.loc[summary['Group'] == 'Control', 'Conv_Rate'].values[0]
        var_rate = summary.loc[summary['Group'] == 'Variant', 'Conv_Rate'].values[0]
        lift = ((var_rate - ctrl_rate) / ctrl_rate) * 100
        print(f"\nVariant Lift over Control: {lift:.2f}%")

if __name__ == "__main__":
    extract()
