import streamlit as st

st.set_page_config(
    page_title="FraudLens",
    page_icon="💳",
    layout="wide"
)

# Sidebar
st.sidebar.title("💳 FraudLens")
st.sidebar.success("Select a page above.")

st.title("💳 FraudLens")
st.subheader("Credit Card Fraud Detection & Analytics")

st.write("""
Welcome to **FraudLens**.

This project detects fraudulent credit card transactions using Machine Learning.

### Features
- 📊 Exploratory Data Analysis
- 🤖 Machine Learning Prediction
- 📈 Interactive Dashboard
- 💡 Business Insights
- 📋 Recommendations

Use the **sidebar** to navigate between pages.
""")