
from pathlib import Path
import pandas as pd

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DOCS_DIR = PROJECT_ROOT / "docs"
STARTER_FILE = PROJECT_ROOT / "data" / "starter_cases.csv"
TRAIN_FILE = PROJECT_ROOT / "data" / "processed" / "train.csv"

FEATURE_COLUMNS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

EXPECTED_RESULTS = {
    "NORMAL",
    "WARNING",
    "HIGH ATTENTION",
    "VALIDATION ERROR"
}

LOWER_PERCENTILE = 0.01
UPPER_PERCENTILE = 0.99

passed = 0
failed = 0


def check(condition, message):
    global passed, failed

    if condition:
        print("[PASS]", message)
        passed += 1
    else:
        print("[FAIL]", message)
        failed += 1


def validate_documentation():
    print("\n=== DOCUMENTATION CHECK ===")

    required_files = [
        "STEP-1.md",
        "sensor-data-dictionary.md",
        "output-definition.md",
        "baseline-pseudocode.md"
    ]

    for filename in required_files:
        file_path = DOCS_DIR / filename
        check(file_path.is_file(), f"Documentation exists: {filename}")


def validate_starter_cases():
    print("\n=== STARTER CASE VALIDATION ===")

    if not STARTER_FILE.is_file():
        check(False, "Starter cases CSV exists")
        return None

    check(True, "Starter cases CSV exists")

    try:
        data = pd.read_csv(STARTER_FILE)
    except Exception as error:
        check(False, f"Starter CSV can be read: {error}")
        return None

    required_columns = [
        "Case_ID"
    ] + FEATURE_COLUMNS + [
        "Expected_Baseline_Result",
        "Description"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    check(
        len(missing_columns) == 0,
        "All required CSV columns are present"
    )

    if missing_columns:
        print("Missing columns:", missing_columns)
        return None

    check(
        data["Case_ID"].is_unique,
        "Scenario IDs are unique"
    )

    check(
        len(data) >= 5,
        "At least five starter cases are available"
    )

    check(
        data["Expected_Baseline_Result"].isin(
            EXPECTED_RESULTS
        ).all(),
        "All expected result labels are valid"
    )

    missing_case = data[
        data["Expected_Baseline_Result"] == "VALIDATION ERROR"
    ]

    check(
        missing_case[FEATURE_COLUMNS].isna().any(axis=1).any(),
        "Validation error case contains a missing sensor input"
    )

    valid_cases = data[
        data["Expected_Baseline_Result"] != "VALIDATION ERROR"
    ]

    try:
        numeric_data = valid_cases[FEATURE_COLUMNS].apply(
            pd.to_numeric,
            errors="coerce"
        )

        check(
            numeric_data.notna().all().all(),
            "Normal and abnormal cases have numeric sensor values"
        )

        if numeric_data.notna().all().all():
            check(
                (numeric_data >= 0).all().all(),
                "Sensor measurements are non-negative"
            )

            check(
                numeric_data["Air temperature [K]"].between(
                    250, 350
                ).all(),
                "Air temperature is within configured data bounds"
            )

            check(
                numeric_data["Process temperature [K]"].between(
                    250, 350
                ).all(),
                "Process temperature is within configured data bounds"
            )

    except Exception as error:
        check(False, f"Sensor validation: {error}")

    return data


def validate_baseline(data):
    print("\n=== THRESHOLD BASELINE CHECK ===")

    if not TRAIN_FILE.is_file():
        print(
            "[SKIP] Training dataset not found on this branch."
        )
        print(
            "Baseline comparison requires data/processed/train.csv."
        )
        return

    try:
        train_data = pd.read_csv(TRAIN_FILE)

        if not set(FEATURE_COLUMNS).issubset(train_data.columns):
            check(False, "Training dataset contains all sensor columns")
            return

        train_features = train_data[FEATURE_COLUMNS].apply(
            pd.to_numeric,
            errors="coerce"
        )

        check(
            train_features.notna().all().all(),
            "Training sensor data contains no missing values"
        )

        if not train_features.notna().all().all():
            return

        lower = train_features.quantile(LOWER_PERCENTILE)
        upper = train_features.quantile(UPPER_PERCENTILE)

        print("\nCalculated thresholds:")
        for feature in FEATURE_COLUMNS:
            print(
                f"{feature}: "
                f"{lower[feature]:.3f} to {upper[feature]:.3f}"
            )

        for _, row in data.iterrows():

            if row["Expected_Baseline_Result"] == "VALIDATION ERROR":
                continue

            values = pd.to_numeric(
                row[FEATURE_COLUMNS],
                errors="coerce"
            )

            abnormal_count = sum(
                values[feature] < lower[feature]
                or values[feature] > upper[feature]
                for feature in FEATURE_COLUMNS
            )

            if abnormal_count == 0:
                actual_result = "NORMAL"
            elif abnormal_count == 1:
                actual_result = "WARNING"
            else:
                actual_result = "HIGH ATTENTION"

            expected = row["Expected_Baseline_Result"]

            check(
                actual_result == expected,
                f"{row['Case_ID']}: expected {expected}, "
                f"calculated {actual_result}"
            )

    except Exception as error:
        check(False, f"Baseline validation completed: {error}")


def main():
    global passed, failed

    print("========================================")
    print(" SC08 STEP 1 VALIDATION")
    print("========================================")

    validate_documentation()

    scenarios = validate_starter_cases()

    if scenarios is not None:
        validate_baseline(scenarios)

    print("\n========================================")
    print(" VALIDATION SUMMARY")
    print("========================================")

    print("Checks passed:", passed)
    print("Checks failed:", failed)

    if failed == 0:
        print("\nSTEP 1 STRUCTURAL VALIDATION PASSED")
    else:
        print("\nSTEP 1 VALIDATION NEEDS CORRECTION")

    print("========================================")

    if failed > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
