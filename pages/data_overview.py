import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Overview", page_icon="📊")

st.title("📊 Data Overview")

try:
    df = pd.read_csv("data/processed/cleaned_data.csv")
except:
    df = pd.read_csv("data/raw/creditcard.csv")

st.subheader("Dataset Shape")

col1, col2 = st.columns(2)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

st.subheader("First 10 Rows")

st.dataframe(df.head(10), use_container_width=True)

st.subheader("Dataset Information")

st.write(df.describe())