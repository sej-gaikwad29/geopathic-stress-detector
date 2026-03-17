import streamlit as st
import requests

st.title("Geopathic Stress Detection System")

# Input fields
temperature = st.number_input("Temperature (°C)", value=25.0)
magnetic_field = st.number_input("Magnetic Field (T)", value=0.5)
soil_vibration = st.number_input("Soil Vibration", value=0.02)

# Button
if st.button("Predict Stress Zone"):
    
    payload = {
        "temperature": temperature,
        "magnetic_field": magnetic_field,
        "soil_vibration": soil_vibration
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            params=payload
        )

        if response.status_code == 200:
            result = response.json()

            # Highlight result
            if result['prediction'] == "Normal Zone":
                st.markdown("<h2 style='color: green;'>Normal Zone ✅</h2>", unsafe_allow_html=True)
            else:
                st.markdown("<h2 style='color: red;'>Geopathic Stress Zone ⚠️</h2>", unsafe_allow_html=True)
        else:
            st.error("Error: Could not get prediction")

    except:
        st.error("Backend not running! Please start FastAPI server.")