# app.py
import streamlit as st
import pandas as pd
import joblib
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load serialized model weights
try:
    model = joblib.load('audit_guard_model.pkl')
except FileNotFoundError:
    st.error("Engine failure: 'audit_guard_model.pkl' not found. Please run 'audit_classifier.py' first.")

# --- PROFESSIONAL EXECUTIVE CUSTOM THEME (Embedded CSS) ---
st.set_page_config(page_title="AuditGuard FinTech Solutions", layout="wide")

# app.py (Replace only the CSS block at the top with this absolute fix)
# app.py (Replace only the top CSS block with this absolute text color fix)

st.markdown("""
    <style>
    /* Main Background & Font Styling */
    .stApp {
        background-color: #AFEDF5; /* Clean corporate soft white */
        color: #1E293B; /* Deep charcoal for text readability */
    }
    
    /* Top Header Banner */
    .main-title {
        color: #0F172A; /* Royal Navy Blue */
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        font-weight: 700;
        font-size: 32px;
        margin-bottom: 5px;
    }
    .sub-title {
        color: #475569; /* Slate gray */
        font-size: 16px;
        margin-bottom: 25px;
    }
    
    /* --- ULTIMATE METRIC CARDS VISIBILITY FORCE-PATCH --- */
    div[data-testid="stMetricLabel"], 
    div[data-testid="stMetricLabel"] p, 
    div[data-testid="stMetricLabel"] span,
    [data-testid="stMetric"] label {
        color: #000000 !important;       /* Hardcoded Pure Black Headers */
        background-color: transparent !important;
        font-size: 16px !important;
        font-weight: 700 !important;      
        opacity: 1 !important;            
    }
    
    /* Metric Big Numbers (e.g., "1000", "50", "95.0%") */
    div[data-testid="stMetricValue"] {
        font-size: 38px !important; 
        color: #1E3A8A !important;        
        font-weight: 800 !important; 
        font-family: 'Courier New', Courier, monospace !important;
    }
    
    /* Volatility Percentage Delta Text */
    div[data-testid="stMetricDelta"] div {
        font-size: 16px !important;
        color: #DC2626 !important;        
        font-weight: bold !important;
    }
    
    /* --- FIXED: DATA VALIDATION BANNER TEXT COLOR FORCE-PATCH --- */
    /* Targets the st.success alert boxes to force pure black text and high visibility */
    div[data-testid="stAlert"], 
    div[data-testid="stAlert"] p, 
    div[data-testid="stAlert"] div,
    div[data-testid="stAlert"] span {
        color: #000000 !important;        /* Forcing text content to Solid Black */
        font-weight: 600 !important;       /* Make text slightly bolder for easier reading */
    }
    
    /* Give the success banner a professional high-contrast crisp corporate border */
    div[data-testid="stAlert"] {
        border: 1px solid #CBD5E1 !important; 
        background-color: #E2F0D9 !important; /* Soft premium corporate audit green background */
        border-radius: 8px;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0F172A !important; 
    }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] label {
        color: #F8FAFC !important; 
    }
    </style>
""", unsafe_allow_html=True)

# --- MAIN INTERFACE CONTROLS ---

# Header Customization
st.markdown('<div class="main-title"> AuditGuard: AI-Powered Corporate Tax Evasion & Fraud Detector</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Enterprise-Grade Automated Forensic Accounting & Compliance Verification Engine</div>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar Configuration: Single Transaction Diagnostic Portal
st.sidebar.markdown("##  Transaction Diagnostic")
amount = st.sidebar.number_input("Transaction Volume (INR)", min_value=1000, max_value=5000000, value=50000)
vendor_risk = st.sidebar.slider("Counterparty/Vendor Risk Index (1-10)", 1.0, 10.0, 2.5)
hour = st.sidebar.slider("Log Timestamp Hour (0-23)", 0, 23, 14)
tax_gap = st.sidebar.slider("Tax Discrepancy Margin (%)", 0.0, 50.0, 1.2)

if st.sidebar.button("Run Audit Assessment"):
    input_features = np.array([[amount, vendor_risk, hour, tax_gap]])
    prediction = model.predict(input_features)[0]
    probability = model.predict_proba(input_features)[0][1]
    
    st.sidebar.markdown("### **Diagnostic Output Summary:**")
    if prediction == 1:
        st.sidebar.error(f" ALERT: HIGH RISK OF AUDIT FAILURE ({probability*100:.1f}%)")
        st.sidebar.warning("Structural variance detects potential window dressing or tax evasion routing.")
    else:
        st.sidebar.success(f" LEDGER ENTRY VERIFIED ({probability*100:.1f}%)")
        st.sidebar.info("Parameters comply with typical enterprise operating patterns.")

# Main Layout: Enterprise Bulk Data Stream Ingestion
st.header(" Enterprise General Ledger Stream Analysis")
uploaded_file = st.file_uploader("Upload corporate transactional ledger for macro-auditing (CSV format required)", type=["csv"])

if uploaded_file is not None:
    ledger_df = pd.read_csv(uploaded_file)
    st.success("Data validation success: Asset stream completely parsed.")
    
    required_cols = ['Transaction_Amount', 'Vendor_Risk_Score', 'Transaction_Hour', 'Tax_Discrepancy_Pct']
    if all(col in ledger_df.columns for col in required_cols):
        # Execute Batch Prediction Pipeline
        predictions = model.predict(ledger_df[required_cols])
        ledger_df['Audit_Risk_Status'] = [' High Risk Anomaly' if p == 1 else ' Compliance Verified' for p in predictions]
        
        # Calculate Dashboard KPIs
        total_records = len(ledger_df)
        total_anomalies = int(sum(predictions))
        compliance_rate = ((total_records - total_anomalies) / total_records) * 100
        
        # Visual Metrics Metric Cards Display
        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Total Ledger Rows Scanned", total_records)
        kpi2.metric("Flagged Tax Anomalies", total_anomalies, delta=f"{total_anomalies/total_records*100:.1f}% Volatility", delta_color="inverse")
        kpi3.metric("System Operational Compliance", f"{compliance_rate:.1f}%")
        
        # --- NEW CODE: SIDE-BY-SIDE LAYOUT FOR VISUAL CHART & DATA LOG ---
        st.markdown("---")
        col_chart, col_table = st.columns([2, 3]) # Chart aur Table ko bazu-bazu me handle karne ke liye split kiya
        
        with col_chart:
            st.markdown("###  Audit Risk Breakdown Chart")
            
            # Chart Data prep
            labels = ['Compliance Verified', 'High Risk Anomaly']
            sizes = [total_records - total_anomalies, total_anomalies]
            
            # Generating Matplotlib Pie-Donut Chart styled for presentation
            fig, ax = plt.subplots(figsize=(5, 4.5))
            fig.patch.set_facecolor("#53B8C5") # Match background
            
            # Corporate Crimson Red for Fraud, Soft Slate Blue for Safe entries
            colors = ["#062D5C", "#1B8D74"] 
            
            wedges, texts, autotexts = ax.pie(
                sizes, 
                labels=labels, 
                autopct='%1.1f%%', 
                startangle=90, 
                colors=colors,
                textprops=dict(color="#0B0E13", weight="bold"),
                pctdistance=0.75
            )
            
            # Professional Donut styling
            centre_circle = plt.Circle((0,0), 0.50, fc="#AABCC9")
            fig.gca().add_artist(centre_circle)
            
            # Bold the percentage numbers inside chart
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontsize(11)
            
            ax.axis('equal')  
            plt.tight_layout()
            st.pyplot(fig) # Render chart directly to UI
            
        with col_table:
            st.markdown("###  Isolated Outliers Sent for Forensic Review")
            high_risk_entries = ledger_df[ledger_df['Audit_Risk_Status'] == ' High Risk Anomaly']
            st.dataframe(high_risk_entries, height=350)
            
    else:
        st.error("Schema Mismatch: Uploaded spreadsheet must contain default schema columns.")