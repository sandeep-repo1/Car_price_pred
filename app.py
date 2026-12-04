import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load('car_price_model.pkl')

# Application title
st.title("Used Car Price Prediction")

st.write("Enter your car details to predict its selling price.")

# Collect user inputs

car_age = st.number_input(
    "Car Age (Years)",
    min_value=0,
    max_value=30,
    value=5
)

kilometers = st.number_input(
    "Kilometers Driven",
    min_value=0,
    max_value=500000,
    value=50000
)

mileage = st.number_input(
    "Mileage (km/l)",
    min_value=1.0,
    max_value=50.0,
    value=18.0
)

# Predict button

if st.button("Predict Car Price"):

    # Convert inputs into DataFrame

    input_data = pd.DataFrame({
        'Car_Age': [car_age],
        'Kilometers_Driven': [kilometers],
        'Mileage': [mileage]
    })

    # Make prediction

    prediction = model.predict(input_data)

    # Display result

    st.success(
        f"Predicted Car Price: ₹{prediction[0]:.2f} Lakhs"
    )
