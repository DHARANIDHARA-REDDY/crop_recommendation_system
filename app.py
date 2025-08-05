import streamlit as st
from src.prediction import recommend_crop
from src.summary_stats import summary
import io
import sys

st.title("🌱 Crop Recommendation System")

N = st.number_input('Nitrogen (N)', min_value=0, step=1)
P = st.number_input('Phosphorus (P)', min_value=0, step=1)
K = st.number_input('Potassium (K)', min_value=0, step=1)
temperature = st.slider('Temperature (°C)', 0.0, 50.0, 25.0)
humidity = st.slider('Humidity (%)', 0.0, 100.0, 50.0)
ph = st.slider('Soil pH', 0.0, 14.0, 7.0)
rainfall = st.number_input('Rainfall (mm)', min_value=0.0)

if st.button('Recommend Crop'):
    try:
        result = recommend_crop(N, P, K, temperature, humidity, ph, rainfall)
        st.success(f"Recommended Crop: {result}")

        if st.checkbox("Show Crop Data Summary"):
            buffer = io.StringIO()
            sys.stdout = buffer
            summary(result)
            sys.stdout = sys.__stdout__
            st.text(buffer.getvalue())

    except Exception as e:
        st.error(f"Prediction error: {e}")
