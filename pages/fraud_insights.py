import streamlit as st
import pandas as pd

st.set_page_config(page_title="Fraud Insights", page_icon="📈", layout="wide")

st.title("📈 Fraud Insights")

# Load dataset
try:
    df = pd.read_csv("data/processed/cleaned_data.csv")
except:
    df = pd.read_csv("data/raw/creditcard.csv")

# Basic Metrics
total_transactions = len(df)
fraud_transactions = len(df[df["Class"] == 1])
non_fraud_transactions = len(df[df["Class"] == 0])
fraud_percentage = (fraud_transactions / total_transactions) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", f"{total_transactions:,}")
col2.metric("Fraud Transactions", f"{fraud_transactions:,}")
col3.metric("Non-Fraud", f"{non_fraud_transactions:,}")
col4.metric("Fraud %", f"{fraud_percentage:.4f}%")

st.markdown("---")

st.subheader("Key Business Insights")

st.success(f"✔ Total transactions analyzed: {total_transactions:,}")

st.warning(f"⚠ Fraud transactions detected: {fraud_transactions:,}")

st.info(f"📊 Fraud rate is only {fraud_percentage:.4f}% indicating a highly imbalanced dataset.")

average_amount = df["Amount"].mean()

fraud_avg = df[df["Class"] == 1]["Amount"].mean()

nonfraud_avg = df[df["Class"] == 0]["Amount"].mean()

st.markdown("---")

st.subheader("Transaction Amount Analysis")

st.write(f"Average Transaction Amount : **${average_amount:.2f}**")

st.write(f"Average Fraud Transaction : **${fraud_avg:.2f}**")

st.write(f"Average Normal Transaction : **${nonfraud_avg:.2f}**")

st.markdown("---")

st.subheader("Conclusion")

st.write("""
- Fraud transactions are very rare compared to legitimate transactions.
- This dataset is highly imbalanced.
- Machine Learning models should focus on maximizing Recall to detect as many frauds as possible.
- Random Forest performs well on this dataset.
""")