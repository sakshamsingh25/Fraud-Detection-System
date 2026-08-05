import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Fraud Detection System", layout="centered")

@st.cache_resource
def load_model():
    with open('model.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
except FileNotFoundError:
    st.error("Model not found. Please run train.py first.")
    st.stop()

st.title("AI-Based Fraud Detection System")
st.write("Simulate a financial transaction to detect suspicious activity in real-time.")

col1, col2 = st.columns(2)

with col1:
    amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=25.0)
    distance = st.number_input("Distance from Home (Miles)", min_value=0.0, value=5.0)
    time_since_last = st.number_input("Time Since Last Transaction (Minutes)", min_value=0.0, value=120.0)

with col2:
    used_pin_str = st.selectbox("Was a PIN used?", ["Yes", "No"])
    used_pin = 1 if used_pin_str == "Yes" else 0
    
    online_order_str = st.selectbox("Is this an Online Order?", ["No", "Yes"])
    online_order = 1 if online_order_str == "Yes" else 0

if st.button("Authorize Transaction"):
    input_data = pd.DataFrame({
        'Transaction_Amount': [amount],
        'Distance_From_Home': [distance],
        'Time_Since_Last_Tx': [time_since_last],
        'Used_Pin': [used_pin],
        'Online_Order': [online_order]
    })
    
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    
    st.subheader("Transaction Status")
    if prediction == 1:
        st.error(f"BLOCKED: Suspicious Activity Detected (Fraud Probability: {probability:.2%})")
        st.warning("Please contact the cardholder to verify this transaction.")
    else:
        st.success(f"APPROVED: Transaction Authorized (Fraud Probability: {probability:.2%})")
