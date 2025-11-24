import streamlit as st
import pandas as pd

st.set_page_config(page_title="Churn Prediction", layout="wide")

st.title("Customer Churn Prediction")
st.write("Upload your customer data CSV to predict churn probabilities.")

# File uploader
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file:
    # Read the CSV
    data = pd.read_csv(uploaded_file)
    st.write("Data Preview:")
    st.dataframe(data.head())

    # Placeholder for predictions
    st.write("Predictions would appear here after running the model.")

    # Example button (does nothing yet)
    if st.button("Run Prediction"):
        st.write("Model prediction logic will go here.")
