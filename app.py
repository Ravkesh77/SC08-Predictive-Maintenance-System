
import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.append(str(PROJECT_ROOT / "src"))

from product_predict import predict_machine_failure

# Page configuration
st.set_page_config(
    page_title="SC08 Predictive Maintenance",
    page_icon="⚙️",
    layout="wide"
)

# Dashboard heading
st.title("⚙️ SC08 Predictive Maintenance System")

st.write(
    "Monitor machine sensor readings and predict potential machine "
    "failures using an Artificial Neural Network."
)

st.divider()

# Machine information
st.sidebar.header("Machine Information")

machine_type = st.sidebar.selectbox(
    "Machine Type",
    ["L", "M", "H"],
    help="L = Low, M = Medium, H = High"
)

st.sidebar.caption("Enter the five sensor measurements below.")

# Sensor measurements
st.subheader("Machine Sensor Measurements")

col1, col2 = st.columns(2)

with col1:
    air_temp = st.number_input(
        "Air Temperature (K)",
        min_value=250.0,
        max_value=350.0,
        value=300.0,
        step=0.1
    )

    process_temp = st.number_input(
        "Process Temperature (K)",
        min_value=250.0,
        max_value=400.0,
        value=310.0,
        step=0.1
    )

    rotational_speed = st.number_input(
        "Rotational Speed (rpm)",
        min_value=0,
        max_value=10000,
        value=1500
    )

with col2:
    torque = st.number_input(
        "Torque (Nm)",
        min_value=0.0,
        max_value=200.0,
        value=40.0,
        step=0.1
    )

    tool_wear = st.number_input(
        "Tool Wear (min)",
        min_value=0,
        max_value=500,
        value=100
    )

st.divider()

# Prediction button
if st.button("Predict Machine Failure", type="primary"):

    sensor_data = {
        "Air temperature [K]": air_temp,
        "Process temperature [K]": process_temp,
        "Rotational speed [rpm]": rotational_speed,
        "Torque [Nm]": torque,
        "Tool wear [min]": tool_wear,
        "Type": machine_type
    }

    try:
        result = predict_machine_failure(sensor_data)

        st.subheader("Prediction Results")

        if result["prediction"] == 1:
            st.error("⚠️ Machine Failure Detected")
        else:
            st.success("✅ No Machine Failure Detected")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Failure Probability",
                f'{result["failure_probability"]}%'
            )

        with col2:
            st.metric(
                "Prediction",
                result["status"]
            )

        # Prepare downloadable report
        report = pd.DataFrame([{
            **sensor_data,
            "Prediction": result["status"],
            "Failure Probability (%)": result["failure_probability"]
        }])

        csv_data = report.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Prediction as CSV",
            data=csv_data,
            file_name="machine_prediction.csv",
            mime="text/csv"
        )

    except ValueError as error:
        st.warning(f"Invalid Input: {error}")

    except Exception as error:
        st.error(f"Unexpected Prediction Error: {error}")

st.divider()

st.caption(
    "SC08 | Predictive Maintenance System | "
    "ANN-Based Machine Failure Prediction"
)
