import streamlit as st
import joblib

model = joblib.load("models/model.pkl")

st.title("🏠 House Price Prediction")

st.write(
    "Enter House Details"
)

area = st.number_input(
    "Area (sq ft)",
    min_value=500
)

bedrooms = st.number_input(
    "Bedrooms",
    min_value=1
)

bathrooms = st.number_input(
    "Bathrooms",
    min_value=1
)

if st.button("Predict Price"):

    prediction = model.predict(
        [[area,bedrooms,bathrooms]]
    )

    st.success(
        f"Predicted House Price = ₹ {prediction[0]:,.0f}"
    )