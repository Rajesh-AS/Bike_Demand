import streamlit as st
import joblib
import numpy as np
import os

# -------------------------
# App title and description
# -------------------------
st.set_page_config(page_title="Bike Sharing Demand Predictor", page_icon="🚲")
st.title("🚲 Bike Sharing Demand Prediction")
st.write(
    "Predict the number of bikes that will be rented based on weather, season, and other factors."
)

# -------------------------
# Define base directory
# -------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# -------------------------
# Load models safely
# -------------------------
try:
    model = joblib.load(os.path.join(BASE_DIR, "models", "bike_demand_model.pkl"))
    scaler = joblib.load(os.path.join(BASE_DIR, "models", "scaler.pkl"))
    selector = joblib.load(os.path.join(BASE_DIR, "models", "feature_selector.pkl"))
except Exception as e:
    st.error(f"❌ Error loading model files: {e}")
    st.stop()  # Stop execution if models are missing

# -------------------------
# Sidebar input section
# -------------------------
st.sidebar.header("Input Features")

season = st.sidebar.selectbox("Season (1–4)", [1, 2, 3, 4])
holiday = st.sidebar.selectbox("Holiday", [0, 1])
workingday = st.sidebar.selectbox("Working Day", [0, 1])
weathersit = st.sidebar.selectbox("Weather Situation (1–4)", [1, 2, 3, 4])
temp = st.sidebar.slider("Temperature (normalized 0–1)", 0.0, 1.0, 0.5)
atemp = st.sidebar.slider("Feels Like Temperature (normalized 0–1)", 0.0, 1.0, 0.5)
hum = st.sidebar.slider("Humidity (normalized 0–1)", 0.0, 1.0, 0.5)
windspeed = st.sidebar.slider("Windspeed (normalized 0–1)", 0.0, 1.0, 0.3)
weekday = st.sidebar.selectbox("Weekday (0=Monday)", list(range(7)))
month = st.sidebar.selectbox("Month", list(range(1, 13)))

# -------------------------
# Prepare input and predict
# -------------------------
if st.button("Predict Bike Demand"):
    input_data = np.array(
        [
            [
                season,
                holiday,
                workingday,
                weathersit,
                temp,
                atemp,
                hum,
                windspeed,
                weekday,
                month,
            ]
        ]
    )

    try:
        input_scaled = scaler.transform(input_data)
        input_selected = selector.transform(input_scaled)
        prediction = model.predict(input_selected)
        st.success(f"🚴 Predicted Bike Demand: {int(prediction[0])}")
    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")

# -------------------------
# Footer / demo info
# -------------------------
st.markdown("---")
st.write(
    "This app uses a trained ML model to predict bike rentals. Adjust the parameters in the sidebar and click 'Predict Bike Demand'."
)
