import pandas as pd
df = pd.read_csv('data/processed/ecommerce_processed.csv')
ug = df[['user_id', 'experiment_group']].drop_duplicates()
pur_u = df[df['event_type'] == 'purchase']['user_id'].unique()
ug['p'] = ug['user_id'].isin(pur_u)
s = ug.groupby('experiment_group')['p'].agg(['count', 'sum']).reset_index()
s['rate'] = (s['sum'] / s['count']) * 100
for i, r in s.iterrows():
    print(f"{r['experiment_group']}: T={r['count']}, P={r['sum']}, R={r['rate']:.4f}%")
