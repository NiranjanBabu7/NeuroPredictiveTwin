import streamlit as st
import requests
import pandas as pd

st.title("NeuroPredictive Twin Dashboard")

st.sidebar.header("Input Sensor Data")
sensor_values = [st.sidebar.slider(f"Sensor {i+1}", 0.0, 1.0, 0.5) for i in range(10)]
process_params = [st.sidebar.slider(f"Param {i+1}", 0.0, 1.0, 0.5) for i in range(5)]

API_BASE = "http://127.0.0.1:8000"

def safe_get(endpoint, params):
    try:
        response = requests.get(f"{API_BASE}/{endpoint}", params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"API request error: {e}")
        return None
    except ValueError:
        st.error("Invalid response from API")
        return None

if st.button("Predict RUL"):
    # Convert list to multiple query params
    params = [("sensor_data", v) for v in sensor_values]
    result = safe_get("predict_rul", params)
    if result:
        st.write("Predicted Remaining Useful Life:", result.get("predicted_RUL", "N/A"))

if st.button("Predict Quality"):
    params = [("process_params", v) for v in process_params]
    result = safe_get("predict_quality", params)
    if result:
        st.write("Predicted Product Quality:", result.get("predicted_quality", "N/A"))

if st.button("Detect Anomaly"):
    params = [("sensor_data", v) for v in sensor_values]
    result = safe_get("detect_anomaly", params)
    if result:
        st.write("Anomaly Detected:", result.get("anomaly_detected", "N/A"))

