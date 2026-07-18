import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="EDA", page_icon="📊", layout="wide")

st.title("📊 Exploratory Data Analysis")

# Load dataset
df = pd.read_csv("data/processed/cleaned_data.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head(), width="stretch")

st.subheader("Dataset Shape")

col1, col2 = st.columns(2)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

st.subheader("Fraud vs Non-Fraud Transactions")

fig, ax = plt.subplots(figsize=(6,4))

df["Class"].value_counts().plot(
    kind="bar",
    ax=ax
)

ax.set_xlabel("Class")
ax.set_ylabel("Count")
ax.set_xticklabels(["Non Fraud", "Fraud"], rotation=0)

st.pyplot(fig)

st.subheader("Transaction Amount Distribution")

fig2, ax2 = plt.subplots(figsize=(8,4))

ax2.hist(df["Amount"], bins=50)

ax2.set_xlabel("Transaction Amount")
ax2.set_ylabel("Frequency")

st.pyplot(fig2)

st.subheader("Statistical Summary")

st.dataframe(df.describe(), width="stretch")