import pickle as pk
import streamlit as st
import numpy as np
import pandas as pd


model = pk.load(open("best_model_selected_features.pkl", "rb"))
scaler = pk.load(open("scaler_selected_features.pkl", "rb"))


encoder_productcd = pk.load(open("encoder_productcd.pkl", "rb"))
encoder_card4 = pk.load(open("encoder_card4.pkl", "rb"))
encoder_emaildomain = pk.load(open("encoder_emaildomain.pkl", "rb"))

st.title("Fraud Detection App")
st.write("Enter transaction details to predict fraud")

val1 = st.number_input("Enter Transaction Amount", min_value=0.0, value=0.0, format="%.2f")

transaction_types = ["Select Transaction Type", "C", "H", "R", "S", "W"]
val2 = st.selectbox("Transaction Type", transaction_types)

val3 = st.number_input("Card Type Value", min_value=0.0, value=0.0, format="%.1f")

card_categories = ["Select Card Category", "american express", "discover", "mastercard", "visa"]
val4 = st.selectbox("Card Category", card_categories)

val5 = st.number_input("Transaction Time", min_value=0, value=0, step=1)

email_domains = [
    "Select Email Domain",
    "gmail.com",
    "yahoo.com",
    "hotmail.com",
    "outlook.com",
    "aol.com",
    "yahoo.co.uk",
    "live.com",
    "msn.com",
]
val6 = st.selectbox("Email Domain", email_domains)

if st.button("Predict Fraud"):
    if (
        val1 <= 0.0
        or val2 == transaction_types[0]
        or val3 <= 0.0
        or val4 == card_categories[0]
        or val5 <= 0
        or val6 == email_domains[0]
    ):
        st.warning("Please complete all inputs before prediction.")
    else:
        
        try:
            val2_encoded = encoder_productcd.transform([val2])[0]
            val4_encoded = encoder_card4.transform([val4])[0]
            val6_encoded = encoder_emaildomain.transform([val6])[0]

            user_input = np.array([[val1, val2_encoded, val3, val4_encoded, val5, val6_encoded]])
            user_input_scaled = scaler.transform(user_input)
            prediction = model.predict(user_input_scaled)

            if prediction[0] == 1:
                st.error("⚠️ Fraud Transaction Detected!")
            else:
                st.success("✅ Normal Transaction")
        except Exception as e:
            st.error(f"Error in prediction: {str(e)}")