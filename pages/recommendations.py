import streamlit as st

st.set_page_config(
    page_title="Recommendations",
    page_icon="💡",
    layout="wide"
)

st.title("💡 Business Recommendations")

st.markdown("---")

st.subheader("Recommendations to Reduce Credit Card Fraud")

recommendations = [
    "✅ Implement Real-Time Fraud Detection using Machine Learning.",
    "✅ Enable Multi-Factor Authentication (MFA) for high-value transactions.",
    "✅ Continuously retrain the ML model with new transaction data.",
    "✅ Monitor unusual customer spending behavior.",
    "✅ Set transaction limits for new users.",
    "✅ Send instant SMS/Email alerts for suspicious transactions.",
    "✅ Block cards automatically after multiple suspicious attempts.",
    "✅ Use location-based verification for international transactions.",
    "✅ Integrate AI-based anomaly detection.",
    "✅ Perform regular fraud audits and reporting."
]

for rec in recommendations:
    st.success(rec)

st.markdown("---")

st.subheader("Project Conclusion")

st.info("""
FraudLens demonstrates how Machine Learning can detect fraudulent
credit card transactions efficiently.

This project combines:
- Data Cleaning
- Exploratory Data Analysis
- Machine Learning
- Business Intelligence
- Streamlit Dashboard

to provide an end-to-end fraud detection solution.
""")