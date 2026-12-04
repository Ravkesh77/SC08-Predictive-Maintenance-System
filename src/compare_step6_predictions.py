"""Compare saved Streamlit prediction CSV against product_predict or another CSV."""

from pathlib import Path
import sys
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from product_predict import FEATURE_COLUMNS, predict_machine_failure

DEFAULT_CSV = PROJECT_ROOT / "docs" / "evidence" / "step5" / "machine_prediction (1).csv"
OUTPUT_COLUMNS = ["Prediction", "Failure Probability (%)"]


def _load_single_row(csv_path: Path) -> pd.Series:
    if not csv_path.exists():
        raise FileNotFoundError(f"Prediction CSV not found: {csv_path}")
    df = pd.read_csv(csv_path)
    if len(df) != 1:
        raise ValueError(f"Expected 1 row in {csv_path}, found {len(df)}")
    required = FEATURE_COLUMNS + OUTPUT_COLUMNS
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in {csv_path}: {missing}")
    return df.iloc[0]


def compare_csv_to_model(csv_path: Path) -> None:
    row = _load_single_row(csv_path)
    sensor_data = {
        "Air temperature [K]": float(row["Air temperature [K]"]),
        "Process temperature [K]": float(row["Process temperature [K]"]),
        "Rotational speed [rpm]": int(row["Rotational speed [rpm]"]),
        "Torque [Nm]": float(row["Torque [Nm]"]),
        "Tool wear [min]": int(row["Tool wear [min]"]),
        "Type": str(row["Type"]),
    }
    model_result = predict_machine_failure(sensor_data)

    csv_status = str(row["Prediction"])
    csv_prob = round(float(row["Failure Probability (%)"]), 2)
    if csv_status != model_result["status"] or csv_prob != model_result["failure_probability"]:
        raise AssertionError(
            f"Mismatch: CSV=({csv_status}, {csv_prob}%) vs "
            f"Model=({model_result['status']}, {model_result['failure_probability']}%)"
        )

    print("PASS: All six inputs, prediction status, and failure probability match.")
    print(f"Status: {model_result['status']} | Failure Probability: {model_result['failure_probability']}%")


def compare_two_csvs(ref_path: Path, new_path: Path) -> None:
    ref_row = _load_single_row(ref_path)
    new_row = _load_single_row(new_path)

    for col in FEATURE_COLUMNS + OUTPUT_COLUMNS:
        ref_val = ref_row[col]
        new_val = new_row[col]
        if col in ("Type", "Prediction"):
            if str(ref_val) != str(new_val):
                raise AssertionError(f"Column '{col}' mismatch: {ref_val} != {new_val}")
        else:
            if round(float(ref_val), 4) != round(float(new_val), 4):
                raise AssertionError(f"Column '{col}' mismatch: {ref_val} != {new_val}")

    print("PASS: All six inputs, prediction status, and failure probability match between both CSVs.")
    print(f"Status: {new_row['Prediction']} | Failure Probability: {new_row['Failure Probability (%)']}%")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        compare_csv_to_model(DEFAULT_CSV)
    elif len(sys.argv) == 2:
        compare_csv_to_model(Path(sys.argv[1]))
    elif len(sys.argv) == 3:
        compare_two_csvs(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        print("Usage: python src/compare_step6_predictions.py [reference_csv [new_csv]]")
        sys.exit(2)
