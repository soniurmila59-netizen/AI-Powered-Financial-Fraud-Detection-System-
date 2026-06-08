# generate_data.py
import pandas as pd
import numpy as np

# Seed for reproducibility
np.random.seed(42)
n_samples = 1000

# 1. Generate Normal Corporate Transactions (950 regular entries)
normal_amounts = np.random.normal(loc=50000, scale=15000, size=950) 
normal_risk = np.random.uniform(low=1.0, high=3.0, size=950) 
normal_time = np.random.uniform(low=9.0, high=18.0, size=950) # Standard working hours (9 AM to 6 PM)
normal_tax_gap = np.random.uniform(low=0.0, high=2.0, size=950) # Minimal variance in tax audit files

# 2. Generate Fraudulent Transactions / Tax Evasion (50 anomalies)
fraud_amounts = np.random.uniform(low=500000, high=2000000, size=50) # Large round figures typical of shell companies
fraud_risk = np.random.uniform(low=8.0, high=10.0, size=50) # High-risk blacklisted entities
fraud_time = np.concatenate([np.random.uniform(low=0.0, high=4.0, size=25), np.random.uniform(low=22.0, high=24.0, size=25)]) # Non-business midnight hours
fraud_tax_gap = np.random.uniform(low=15.0, high=30.0, size=50) # Substantial gap between actual revenue and tax paid

# Combine datasets
amounts = np.concatenate([normal_amounts, fraud_amounts])
risk_scores = np.concatenate([normal_risk, fraud_risk])
times = np.concatenate([normal_time, fraud_time])
tax_gaps = np.concatenate([normal_tax_gap, fraud_tax_gap])
labels = np.concatenate([np.zeros(950), np.ones(50)]) # 0 = Legitimate, 1 = Fraudulent/Tax Evasion

# Construct DataFrame
df = pd.DataFrame({
    'Transaction_Amount': amounts,
    'Vendor_Risk_Score': risk_scores,
    'Transaction_Hour': times,
    'Tax_Discrepancy_Pct': tax_gaps,
    'Is_Fraud': labels
})

# Shuffle dataset randomly
df = df.sample(frac=1).reset_index(drop=True)

# Export to CSV
df.to_csv('corporate_ledger.csv', index=False)
print(" Success: 'corporate_ledger.csv' generated successfully with 1000 corporate records.")