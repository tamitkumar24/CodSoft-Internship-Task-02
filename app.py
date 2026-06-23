import streamlit as st
import pandas as pd
import joblib


model = joblib.load('fraud_rf_model.pkl')
scaler = joblib.load('fraud_scaler.pkl')
model_columns = joblib.load('fraud_columns.pkl')


st.title(" Real-Time Credit Card Fraud Guard")
st.write("Enter a test transaction below to see if the Random Forest AI flags it as stolen.")

st.markdown("### Transaction Details")
col1, col2 = st.columns(2)

with col1:
    amt = st.number_input("Transaction Amount ($)", min_value=0.0, value=125.50)
    gender = st.selectbox("Cardholder Gender", ["Female", "Male"])
    age = st.slider("Cardholder Age", min_value=18, max_value=100, value=34)

with col2:
    hour = st.slider("Hour of Day (24h format)", min_value=0, max_value=23, value=14)
    city_pop = st.number_input("City Population", min_value=1, value=75000)
    
category_list = [
    'entertainment', 'food_dining', 'gas_transport', 'grocery_net', 'grocery_pos', 
    'health_fitness', 'home', 'kids_pets', 'misc_net', 'misc_pos', 'personal_care', 
    'shopping_net', 'shopping_pos', 'travel'
]
category = st.selectbox("Merchant Category", category_list)

if st.button("Verify Swipe Security", type="primary"):
    
   
    input_dict = {
        'amt': amt,
        'city_pop': city_pop,
        'hour': hour,
        'age': age,
        'gender_M': 1 if gender == 'Male' else 0
    }
    
    
    for cat in category_list:
        if cat != 'entertainment': 
            input_dict[f'category_{cat}'] = 1 if category == cat else 0

    input_df = pd.DataFrame([input_dict])
    
    
    input_df = input_df.reindex(columns=model_columns, fill_value=0)
   
    input_scaled = scaler.transform(input_df)
    
   
    prediction = model.predict(input_scaled)

    st.divider()
    if prediction[0] == 1:
        st.error(" **TRANSACTION DECLINED:** Behavioral anomalies detected. High probability of credit card theft.")
    else:
        st.success(" **TRANSACTION APPROVED:** Swipe matches standard authorized user patterns.")