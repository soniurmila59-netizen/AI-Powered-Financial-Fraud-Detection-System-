# audit_classifier.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# 1. Data Preparation
df = pd.read_csv('corporate_ledger.csv')

X = df[['Transaction_Amount', 'Vendor_Risk_Score', 'Transaction_Hour', 'Tax_Discrepancy_Pct']]
y = df['Is_Fraud']

# 2. Train-Test Split (80% Training, 20% Evaluation)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Model Architecture and Training
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Evaluation Metrics
y_pred = model.predict(X_test)
print(" --- Model Performance Validation Report ---")
print(f"Total Classification Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
print("\nDetailed Classification Matrix:")
print(classification_report(y_test, y_pred, target_names=['Verified Ledger', 'Tax Evasion']))

# 5. Serialize Model Weights for UI Ingestion
joblib.dump(model, 'audit_guard_model.pkl')
print(" Serialization Complete: Trained model file exported as 'audit_guard_model.pkl'.")