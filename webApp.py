import streamlit as st
import pandas as pd
import joblib

model = joblib.load('model.pkl')
le_name = joblib.load('le_name.pkl')
le_transmission = joblib.load('le_transmission.pkl')

st.title('Car Price Prediction')
brand = st.selectbox('Brand', ['Ford', 'Honda', 'Hyundai', 'Mahindra',
                                'Maruti', 'Renault', 'Tata', 'Toyota', 'Volkswagen'])
year = st.number_input('Year (2000-2020)', min_value=2000, max_value=2020)
km_driven = st.number_input('KM Driven', min_value=1000, max_value=270000, value=50000)
engine = st.number_input('Engine (CC)', 600.0, 2000.0, 1200.0)
fuel = st.selectbox('Fuel Type', ['Petrol', 'Diesel', 'Electric', 'Hybrid'])
transmission = st.selectbox('Transmission', ['Manual', 'Automatic'])
condition = st.selectbox('Condition', ['New', 'Like New', 'Used'])

if st.button('Predict Price'):
    input_data = pd.DataFrame([[brand, year, km_driven, transmission, engine]],
                               columns=['name', 'year', 'km_driven',
                                        'transmission', 'Engine (CC)'])

    input_data['name'] = le_name.transform(input_data['name'])
    input_data['transmission'] = le_transmission.transform(input_data['transmission'])
    price = model.predict(input_data)[0]
    st.success(f'Predicted Price: ${price:,.0f}')