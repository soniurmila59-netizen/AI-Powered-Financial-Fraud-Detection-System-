# audit_dbscan.py
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN

# 1. Load Dataset
df = pd.read_csv('corporate_ledger.csv')

# Select operational features for unsupervised processing (Excluding target label)
features = ['Transaction_Amount', 'Vendor_Risk_Score', 'Transaction_Hour', 'Tax_Discrepancy_Pct']
X = df[features]

# 2. Standardize Features (Crucial for distance-based algorithms like DBSCAN)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Instantiate and Fit DBSCAN
dbscan = DBSCAN(eps=1.5, min_samples=5)
df['DBSCAN_Cluster'] = dbscan.fit_predict(X_scaled)

# 4. Isolate and Analyze Anomalies (Noise points marked as -1)
detected_outliers = df[df['DBSCAN_Cluster'] == -1]

print(f" Total Corporate Transactions Scanned: {len(df)}")
print(f" DBSCAN Engine isolated {len(detected_outliers)} Suspicious Outliers (Forensic Audit Red Flags).")

# Validate against real hidden ground-truth labels for evaluation
matched_fraud = detected_outliers[detected_outliers['Is_Fraud'] == 1]
accuracy = (len(matched_fraud) / len(detected_outliers)) * 100 if len(detected_outliers) > 0 else 0
print(f" Detection Precision: {accuracy:.2f}% of the flagged outliers matched historical fraud profiles.")

# Export flagged items for senior auditor review
detected_outliers.to_csv('audit_red_flags.csv', index=False)
print(" Export Complete: Flagged records saved to 'audit_red_flags.csv'.")