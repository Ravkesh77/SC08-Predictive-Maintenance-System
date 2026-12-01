
from pathlib import Path
import joblib
import pandas as pd
import math

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "ann_machine_failure.joblib"

ann_model = joblib.load(MODEL_PATH)

FEATURE_COLUMNS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
    "Type"
]

# Observed training data ranges
SENSOR_RANGES = {
    "Air temperature [K]": (295.3, 304.4),
    "Process temperature [K]": (305.7, 313.8),
    "Rotational speed [rpm]": (1181, 2886),
    "Torque [Nm]": (3.8, 76.6),
    "Tool wear [min]": (0, 253)
}


def validate_sensor_data(sensor_data):

    if not isinstance(sensor_data, dict):
        raise ValueError("Input must be a dictionary.")

    missing = [
        feature for feature in FEATURE_COLUMNS
        if feature not in sensor_data
    ]

    if missing:
        raise ValueError(
            "Missing input fields: " + ", ".join(missing)
        )

    if sensor_data["Type"] not in ["L", "M", "H"]:
        raise ValueError("Machine Type must be L, M, or H.")

    for feature, (minimum, maximum) in SENSOR_RANGES.items():

        try:
            value = float(sensor_data[feature])
        except (TypeError, ValueError):
            raise ValueError(
                f"{feature} must be a numeric value."
            )

        if not math.isfinite(value):
            raise ValueError(
                f"{feature} must be a finite number."
            )

        if value < minimum or value > maximum:
            raise ValueError(
                f"{feature} must be between "
                f"{minimum} and {maximum}."
            )


def predict_machine_failure(sensor_data):

    # Validate input before prediction
    validate_sensor_data(sensor_data)

    input_df = pd.DataFrame(
        [sensor_data],
        columns=FEATURE_COLUMNS
    )

    prediction = int(ann_model.predict(input_df)[0])

    probabilities = ann_model.predict_proba(input_df)[0]
    failure_probability = float(probabilities[1])

    return {
        "prediction": prediction,
        "status": (
            "Machine Failure Detected"
            if prediction == 1
            else "No Machine Failure Detected"
        ),
        "failure_probability": round(
            failure_probability * 100, 2
        )
    }