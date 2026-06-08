# plot_results.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, roc_curve, auc

# 1. Setup and Train Instance
df = pd.read_csv('corporate_ledger.csv')
X = df[['Transaction_Amount', 'Vendor_Risk_Score', 'Transaction_Hour', 'Tax_Discrepancy_Pct']]
y = df['Is_Fraud']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
y_probs = model.predict_proba(X_test)[:, 1]

# 2. Generate Diagnostics Plots
fig, ax = plt.subplots(1, 2, figsize=(14, 5))

# Plot 1: Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Reds', ax=ax[0],
            xticklabels=['Verified', 'Tax Fraud'], yticklabels=['Verified', 'Tax Fraud'])
ax[0].set_title('Forensic Confusion Matrix Metrics')
ax[0].set_xlabel('Predicted Financial State')
ax[0].set_ylabel('True Financial State')

# Plot 2: ROC Curve
fpr, tpr, _ = roc_curve(y_test, y_probs)
roc_auc = auc(fpr, tpr)
ax[1].plot(fpr, tpr, color='darkred', lw=2, label=f'ROC Curve (AUC = {roc_auc:.2f})')
ax[1].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
ax[1].set_title('Receiver Operating Characteristic (ROC) Profile')
ax[1].set_xlabel('False Positive Rate (Type I Error)')
ax[1].set_ylabel('True Positive Rate (Sensitivity)')
ax[1].legend(loc="lower right")

plt.tight_layout()
plt.savefig('model_evaluation_metrics.png')

# CHANGED TO ENGLISH HERE:
print(" Success: Diagnostics visual asset saved as 'model_evaluation_metrics.png'.")
plt.show()