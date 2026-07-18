import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="ML Model", page_icon="🤖")

st.title("🤖 Credit Card Fraud Prediction")

# Load model
model_path = "models/fraud_model.pkl"

if not os.path.exists(model_path):
    st.error("❌ Model file not found!")
    st.stop()

model = joblib.load(model_path)

st.write("Enter transaction details below.")

# Load dataset
df = pd.read_csv("data/processed/cleaned_data.csv")

# Remove target column
feature_columns = [col for col in df.columns if col != "Class"]

user_input = {}

for col in feature_columns:
    value = st.number_input(col, value=float(df[col].mean()))
    user_input[col] = value

input_df = pd.DataFrame([user_input])

if st.button("Predict"):

    prediction = model.predict(input_df)[0]

    if prediction == 0:
        st.success("✅ Legitimate Transaction")
    else:
        st.error("🚨 Fraudulent Transaction")