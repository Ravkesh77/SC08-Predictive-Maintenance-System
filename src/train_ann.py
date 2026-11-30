
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

SEED = 42

# Find project directory
current_path = Path(__file__).resolve().parent
PROJECT_ROOT = current_path.parent

DATA_DIR = PROJECT_ROOT / "data" / "processed"
REPORT_DIR = PROJECT_ROOT / "data" / "reports"
RESULTS_DIR = PROJECT_ROOT / "results"

REPORT_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
train_df = pd.read_csv(DATA_DIR / "train.csv")
validation_df = pd.read_csv(DATA_DIR / "validation.csv")
test_df = pd.read_csv(DATA_DIR / "test.csv")

# Features and target
FEATURE_COLUMNS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

TARGET_COLUMN = "Machine failure"

X_train = train_df[FEATURE_COLUMNS]
y_train = train_df[TARGET_COLUMN].astype(int)

X_validation = validation_df[FEATURE_COLUMNS]
y_validation = validation_df[TARGET_COLUMN].astype(int)

X_test = test_df[FEATURE_COLUMNS]
y_test = test_df[TARGET_COLUMN].astype(int)

# Scale features
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_validation_scaled = scaler.transform(X_validation)
X_test_scaled = scaler.transform(X_test)

# Train ANN model
trained_ann = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    activation="relu",
    solver="adam",
    alpha=0.0001,
    learning_rate_init=0.001,
    max_iter=500,
    early_stopping=True,
    validation_fraction=0.1,
    n_iter_no_change=20,
    random_state=SEED
)

trained_ann.fit(X_train_scaled, y_train)

# Predictions
y_validation_pred = trained_ann.predict(X_validation_scaled)
y_test_pred = trained_ann.predict(X_test_scaled)

# Classification reports
print("VALIDATION CLASSIFICATION REPORT")
print(classification_report(
    y_validation, y_validation_pred,
    labels=[0, 1],
    target_names=["No Failure", "Failure"],
    zero_division=0
))

print("\nTEST CLASSIFICATION REPORT")
print(classification_report(
    y_test, y_test_pred,
    labels=[0, 1],
    target_names=["No Failure", "Failure"],
    zero_division=0
))

# Save predictions
pd.DataFrame({
    "Actual": y_validation,
    "Predicted": y_validation_pred
}).to_csv(REPORT_DIR / "step3_validation_predictions.csv", index=False)

pd.DataFrame({
    "Actual": y_test,
    "Predicted": y_test_pred
}).to_csv(REPORT_DIR / "step3_test_predictions.csv", index=False)

# Calculate metrics
def calculate_metrics(split_name, y_true, y_pred):
    tn, fp, fn, tp = confusion_matrix(
        y_true, y_pred, labels=[0, 1]
    ).ravel()

    return {
        "split": split_name,
        "accuracy": accuracy_score(y_true, y_pred),
        "precision_macro": precision_score(
            y_true, y_pred, average="macro", zero_division=0
        ),
        "recall_macro": recall_score(
            y_true, y_pred, average="macro", zero_division=0
        ),
        "f1_macro": f1_score(
            y_true, y_pred, average="macro", zero_division=0
        ),
        "failure_precision": precision_score(
            y_true, y_pred, pos_label=1, zero_division=0
        ),
        "failure_recall": recall_score(
            y_true, y_pred, pos_label=1, zero_division=0
        ),
        "failure_f1": f1_score(
            y_true, y_pred, pos_label=1, zero_division=0
        ),
        "true_negatives": tn,
        "false_positives": fp,
        "false_negatives": fn,
        "true_positives": tp
    }

metrics_df = pd.DataFrame([
    calculate_metrics("validation", y_validation, y_validation_pred),
    calculate_metrics("test", y_test, y_test_pred)
])

metrics_df.to_csv(REPORT_DIR / "step3_ann_metrics.csv", index=False)

print("\nANN METRICS")
print(metrics_df.to_string(index=False))

# Training loss curve
plt.figure(figsize=(9, 5))
plt.plot(trained_ann.loss_curve_)
plt.title("ANN Training Loss Curve")
plt.xlabel("Training Iteration")
plt.ylabel("Loss")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(RESULTS_DIR / "step3_ann_loss_curve.png", dpi=300)
plt.close()

# Validation confusion matrix
for name, y_true, y_pred in [
    ("validation", y_validation, y_validation_pred),
    ("test", y_test, y_test_pred)
]:
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])

    display = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["No Failure", "Failure"]
    )

    fig, ax = plt.subplots(figsize=(7, 6))
    display.plot(ax=ax, cmap="Blues", values_format="d", colorbar=False)
    ax.set_title(f"{name.title()} Confusion Matrix")
    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / f"step3_{name}_confusion_matrix.png",
        dpi=300
    )
    plt.close()

# Show missed failures
tn, fp, fn, tp = confusion_matrix(
    y_test, y_test_pred, labels=[0, 1]
).ravel()

print("\nTEST FAILURE ANALYSIS")
print("Correctly detected failures:", tp)
print("Missed failures:", fn)
print("False positives:", fp)
print("True negatives:", tn)

print("\nAll ANN reports and charts saved successfully.")
