
"""
SC08 - Step 4: Fair Baseline Comparison

Compares:
1. ANN predictions from Step 3
2. Fixed statistical threshold baseline

Thresholds are calculated only from the training dataset:
1st percentile and 99th percentile for each sensor.
"""

from pathlib import Path
import json

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data" / "processed"
REPORT_DIR = ROOT / "data" / "reports"
RESULT_DIR = ROOT / "results"

REPORT_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. FILE PATHS
# --------------------------------------------------

TRAIN_FILE = DATA_DIR / "train.csv"
VALIDATION_FILE = DATA_DIR / "validation.csv"
TEST_FILE = DATA_DIR / "test.csv"

ANN_VALIDATION_FILE = (
    REPORT_DIR / "step3_validation_predictions.csv"
)

ANN_TEST_FILE = (
    REPORT_DIR / "step3_test_predictions.csv"
)


# --------------------------------------------------
# 3. SENSOR FEATURES
# --------------------------------------------------

SENSOR_FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

TARGET = "Machine failure"


# --------------------------------------------------
# 4. LOAD DATA
# --------------------------------------------------

def load_csv(path):
    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path}"
        )

    return pd.read_csv(path)


train = load_csv(TRAIN_FILE)
validation = load_csv(VALIDATION_FILE)
test = load_csv(TEST_FILE)

ann_validation = load_csv(ANN_VALIDATION_FILE)
ann_test = load_csv(ANN_TEST_FILE)


# --------------------------------------------------
# 5. CHECK REQUIRED COLUMNS
# --------------------------------------------------

for name, dataframe in [
    ("Training", train),
    ("Validation", validation),
    ("Test", test)
]:
    required = SENSOR_FEATURES + [TARGET]

    missing = [
        column for column in required
        if column not in dataframe.columns
    ]

    if missing:
        raise ValueError(
            f"{name} dataset is missing columns: {missing}"
        )


for name, dataframe in [
    ("ANN validation", ann_validation),
    ("ANN test", ann_test)
]:
    required = ["Actual", "Predicted"]

    missing = [
        column for column in required
        if column not in dataframe.columns
    ]

    if missing:
        raise ValueError(
            f"{name} predictions are missing columns: {missing}"
        )


# --------------------------------------------------
# 6. FAIRNESS CHECKS
# --------------------------------------------------

def check_ann_alignment(data, predictions, name):

    if len(data) != len(predictions):
        raise ValueError(
            f"{name}: Number of ANN predictions does not "
            "match the dataset rows."
        )

    actual_data = data[TARGET].reset_index(drop=True)

    actual_predictions = (
        predictions["Actual"].reset_index(drop=True)
    )

    if not actual_data.equals(actual_predictions):
        raise ValueError(
            f"{name}: ANN Actual values do not match "
            "the dataset target in row order. "
            "Check prediction export order before continuing."
        )

    if not set(predictions["Predicted"].unique()).issubset({0, 1}):
        raise ValueError(
            f"{name}: ANN predictions must contain only 0 or 1."
        )

    print(f"{name}: ANN alignment check passed.")


check_ann_alignment(
    validation, ann_validation, "Validation"
)

check_ann_alignment(
    test, ann_test, "Test"
)


# --------------------------------------------------
# 7. CALCULATE TRAINING-ONLY THRESHOLDS
# --------------------------------------------------

print("\nCalculating sensor thresholds from training data...")

thresholds = {}

for feature in SENSOR_FEATURES:

    lower = float(train[feature].quantile(0.01))
    upper = float(train[feature].quantile(0.99))

    thresholds[feature] = {
        "lower": lower,
        "upper": upper
    }

    print(
        f"{feature}: "
        f"Lower = {lower:.4f}, "
        f"Upper = {upper:.4f}"
    )


# Save threshold values for reproducibility.

threshold_rows = []

for feature, limits in thresholds.items():

    threshold_rows.append({
        "Sensor": feature,
        "Lower 1st Percentile": limits["lower"],
        "Upper 99th Percentile": limits["upper"]
    })

threshold_table = pd.DataFrame(threshold_rows)

threshold_table.to_csv(
    REPORT_DIR / "step4_sensor_thresholds.csv",
    index=False
)


# --------------------------------------------------
# 8. FIXED THRESHOLD BASELINE
# --------------------------------------------------

def predict_fixed_alarm(data):

    abnormal_conditions = []

    for feature in SENSOR_FEATURES:

        lower = thresholds[feature]["lower"]
        upper = thresholds[feature]["upper"]

        outside_limit = (
            (data[feature] < lower) |
            (data[feature] > upper)
        )

        abnormal_conditions.append(
            outside_limit.astype(int)
        )

    abnormal_count = pd.concat(
        abnormal_conditions,
        axis=1
    ).sum(axis=1)

    # Explicit Step 4 operational choice:
    # One or more abnormal sensor readings = screening alarm.

    alarm_prediction = (
        abnormal_count >= 1
    ).astype(int)

    return abnormal_count, alarm_prediction


# --------------------------------------------------
# 9. EVALUATION METRICS
# --------------------------------------------------

def calculate_metrics(actual, predicted, model_name):

    actual = pd.Series(actual).reset_index(drop=True)
    predicted = pd.Series(predicted).reset_index(drop=True)

    tn, fp, fn, tp = confusion_matrix(
        actual,
        predicted,
        labels=[0, 1]
    ).ravel()

    false_alarm_rate = (
        fp / (fp + tn)
        if (fp + tn) > 0
        else 0
    )

    return {
        "Model": model_name,
        "Accuracy": accuracy_score(actual, predicted),
        "Precision": precision_score(
            actual, predicted, zero_division=0
        ),
        "Failure Recall": recall_score(
            actual, predicted, zero_division=0
        ),
        "F1 Score": f1_score(
            actual, predicted, zero_division=0
        ),
        "True Negatives": int(tn),
        "False Alarms": int(fp),
        "Missed Failures": int(fn),
        "Detected Failures": int(tp),
        "False Alarm Rate": false_alarm_rate
    }


# --------------------------------------------------
# 10. COMPARE ONE DATASET
# --------------------------------------------------

def compare_split(data, ann_predictions, split_name):

    actual = data[TARGET].reset_index(drop=True)

    abnormal_count, baseline_predictions = (
        predict_fixed_alarm(data)
    )

    ann_predictions = (
        ann_predictions["Predicted"].reset_index(drop=True)
    )

    paired = data.copy()

    paired["Abnormal Sensor Count"] = (
        abnormal_count.to_numpy()
    )

    paired["Baseline Prediction"] = (
        baseline_predictions.to_numpy()
    )

    paired["ANN Prediction"] = (
        ann_predictions.to_numpy()
    )

    # Save individual paired predictions.

    paired.to_csv(
        REPORT_DIR / f"step4_{split_name}_paired_predictions.csv",
        index=False
    )

    baseline_metrics = calculate_metrics(
        actual,
        baseline_predictions,
        "Fixed Threshold Baseline"
    )

    ann_metrics = calculate_metrics(
        actual,
        ann_predictions,
        "ANN"
    )

    return [baseline_metrics, ann_metrics]


# --------------------------------------------------
# 11. RUN VALIDATION AND TEST COMPARISON
# --------------------------------------------------

print("\nSC08 STEP 4 - BASELINE COMPARISON")
print("--------------------------------")

print("\nDataset sizes:")
print("Training:", len(train))
print("Validation:", len(validation))
print("Test:", len(test))

validation_results = compare_split(
    validation,
    ann_validation,
    "validation"
)

test_results = compare_split(
    test,
    ann_test,
    "test"
)


# --------------------------------------------------
# 12. SAVE METRICS
# --------------------------------------------------

all_results = []

for result in validation_results:
    row = result.copy()
    row["Dataset"] = "Validation"
    all_results.append(row)

for result in test_results:
    row = result.copy()
    row["Dataset"] = "Test"
    all_results.append(row)


metrics_df = pd.DataFrame(all_results)

column_order = [
    "Dataset",
    "Model",
    "Accuracy",
    "Precision",
    "Failure Recall",
    "F1 Score",
    "True Negatives",
    "False Alarms",
    "Missed Failures",
    "Detected Failures",
    "False Alarm Rate"
]

metrics_df = metrics_df[column_order]

metrics_df.to_csv(
    REPORT_DIR / "step4_failure_and_alarm_metrics.csv",
    index=False
)


# --------------------------------------------------
# 13. DISPLAY RESULTS
# --------------------------------------------------

print("\nVALIDATION RESULTS")
print("------------------")

print(
    metrics_df[
        metrics_df["Dataset"] == "Validation"
    ].to_string(index=False)
)

print("\nTEST RESULTS")
print("------------")

print(
    metrics_df[
        metrics_df["Dataset"] == "Test"
    ].to_string(index=False)
)


# --------------------------------------------------
# 14. CREATE COMPARISON CHART
# --------------------------------------------------

test_metrics = metrics_df[
    metrics_df["Dataset"] == "Test"
]

chart_metrics = test_metrics.set_index("Model")[
    ["Failure Recall", "False Alarm Rate"]
]

ax = chart_metrics.plot(
    kind="bar",
    figsize=(9, 6),
    ylim=(0, 1),
    rot=0
)

ax.set_title("SC08 - ANN vs Fixed Threshold Baseline")
ax.set_ylabel("Score")
ax.set_xlabel("Model")
ax.legend(loc="best")
ax.grid(axis="y", alpha=0.3)

plt.tight_layout()

chart_path = RESULT_DIR / "step4_baseline_comparison.png"

plt.savefig(chart_path, dpi=300)
plt.close()


# --------------------------------------------------
# 15. SAVE REPRODUCIBILITY INFORMATION
# --------------------------------------------------

summary = {
    "baseline_method": "Training-data 1st and 99th percentile",
    "alarm_logic": "At least one abnormal sensor reading",
    "threshold_source": "data/processed/train.csv",
    "sensor_features": SENSOR_FEATURES,
    "thresholds": thresholds,
    "validation_rows": len(validation),
    "test_rows": len(test),
    "prediction_alignment_checked": True
}

with open(
    REPORT_DIR / "step4_baseline_summary.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(summary, file, indent=4)


# --------------------------------------------------
# 16. FINAL STATUS
# --------------------------------------------------

print("\nSTEP 4 COMPLETED SUCCESSFULLY!")

print("\nGenerated files:")

print("1. data/reports/step4_sensor_thresholds.csv")
print("2. data/reports/step4_validation_paired_predictions.csv")
print("3. data/reports/step4_test_paired_predictions.csv")
print("4. data/reports/step4_failure_and_alarm_metrics.csv")
print("5. data/reports/step4_baseline_summary.json")
print("6. results/step4_baseline_comparison.png")

print("\nRemember:")
print(
    "The threshold baseline identifies unusual sensor "
    "readings, not confirmed machine failures."
)
