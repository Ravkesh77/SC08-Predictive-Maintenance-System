# SC08 - Predictive Maintenance System

# Final Project Report

## 1. Project and Team

- **Project Code & Title:** SC08 — Predictive Maintenance System
- **Section:** 33
- **University:** Galgotias University
- **Faculty Guide:** Bipul Shahi
- **Team Members:** Deepak Chaturvedi, Ravkesh, Shubham
- **Branch:** `step-7-final-documentation`
- **Repository:** `https://github.com/Ravkesh77/SC08-Predictive-Maintenance-System`

---

## 2. Problem and Intended User

Unexpected industrial equipment failures cause unplanned production downtime, tool damage, and higher maintenance costs. Maintenance operators and reliability engineers need an early warning tool that turns routine machine sensor measurements into a clear risk assessment before breakdown occurs.

The SC08 Predictive Maintenance System accepts six operating inputs—five physical sensor measurements and machine quality grade—and returns an Artificial Neural Network (ANN) prediction (`Machine Failure Detected` or `No Machine Failure Detected`) together with an estimated failure probability percentage and a downloadable CSV record.

> **Intended Scope:** This system is an educational decision-support prototype calibrated on a benchmark synthetic industrial dataset. It does **not** certify machine safety and must not replace physical safety interlocks, scheduled inspections, or certified industrial maintenance procedures.

---

## 3. Data and Assumptions

### 3.1 Dataset Source and Licence

- **Dataset:** AI4I 2020 Predictive Maintenance Dataset
- **Source:** UCI Machine Learning Repository (Dataset ID: 601)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Raw File:** `data/raw/ai4i2020.csv` (preserved untouched)
- **Records:** 10,000 rows, 14 columns; `9,661` normal rows (`96.61%`) and `339` machine failures (`3.39%`)
- **Data Quality (`data/reports/data_quality_report.md`):** `0` missing values and `0` duplicate rows in the raw dataset.

### 3.2 Input Fields, Units, and Domain Bounds

| Feature | Unit | Description | Observed Training/Product Bounds (`src/product_predict.py`) |
|---|---|---|---|
| `Air temperature [K]` | Kelvin (K) | Ambient air temperature | `295.3` to `304.4` |
| `Process temperature [K]` | Kelvin (K) | Machine process temperature | `305.7` to `313.8` |
| `Rotational speed [rpm]` | rpm | Spindle rotational speed | `1181` to `2886` |
| `Torque [Nm]` | Nm | Rotational torque load | `3.8` to `76.6` |
| `Tool wear [min]` | min | Accumulated tool wear time | `0` to `253` |
| `Type` | Categorical | Machine quality variant | `L`, `M`, or `H` |

Target column: `Machine failure` (`0` = No failure, `1` = Machine failure).

### 3.3 Preparation, Split Design, and Generated Scenarios

- **Stratified Split (`src/prepare_data.py`, `SEED = 42`):**
  - `data/processed/train.csv`: `7,000` rows (`237` failures, `6,763` non-failures; `3.39%` failure rate)
  - `data/processed/validation.csv`: `1,500` rows (`51` failures, `1,449` non-failures; `3.40%` failure rate)
  - `data/processed/test.csv`: `1,500` rows (`51` failures, `1,449` non-failures; `3.40%` failure rate)
- **Isolated Generated Scenarios (`src/generate_test_scenarios.py`):** `256` simulated scenarios (`GEN-PM-001` to `GEN-PM-256`) created via class-conditioned sampling with 1% IQR Gaussian jitter (`SEED = 42`) and stored separately in `data/generated/generated_predictive_maintenance_test_scenarios.csv`. They are never mixed into training, validation, or test metrics.
- **Preprocessing Assumption:** `clean_data()` in `src/prepare_data.py` applies median imputation before splitting. Because AI4I 2020 has `0` missing values, no values were actually imputed; however, if reused on incomplete data, fitting imputation on the training split only would prevent data leakage.

---

## 4. Method and Baseline

### 4.1 Implemented ANN Method

- **Product V1 Saved Pipeline (`models/ann_machine_failure.joblib`):**
  - `ColumnTransformer` applying `StandardScaler` to the five numeric sensors and `OneHotEncoder(handle_unknown="ignore")` to `Type`, all fit on training data.
  - `MLPClassifier(hidden_layer_sizes=(64, 32), early_stopping=True, max_iter=300, random_state=42)`.
  - The Streamlit app (`app.py`) performs **inference only**—no training occurs inside the user interface.
- **Reproducible Script Pipeline (`src/train_ann.py` & `notebooks/02_ann_model.ipynb`):**
  - Fits `StandardScaler` on the five numeric features of `train.csv` and trains `MLPClassifier(hidden_layer_sizes=(64, 32), activation="relu", solver="adam", alpha=0.0001, learning_rate_init=0.001, max_iter=500, early_stopping=True, validation_fraction=0.1, n_iter_no_change=20, random_state=42)`.
  - Exports `data/reports/step3_validation_predictions.csv`, `data/reports/step3_test_predictions.csv`, `data/reports/step3_ann_metrics.csv`, and plots under `results/`.
- **Planned Fuzzy Logic Extension:** Step 1 proposed Fuzzy Logic for fault severity and maintenance prioritization. As recorded in `docs/STEP-5.md`, Fuzzy Logic is **not** yet integrated into Product V1 and remains future work.

### 4.2 Simple Threshold Baseline (`src/compare_baseline.py`)

To test whether the ANN adds value over a simple engineering rule, Step 4 compares the Step 3 ANN predictions against a **Fixed Statistical Threshold Baseline**:
- Computes the **1st percentile** (lower limit) and **99th percentile** (upper limit) for each of the five numeric sensors using **`data/processed/train.csv` only**.
- **Alarm rule:** Raises an alarm (`1`) if one or more sensor readings fall outside the `[lower, upper]` bounds; otherwise predicts `0`.

Calculated training thresholds (`data/reports/step4_sensor_thresholds.csv`):

| Sensor Feature | Lower (1st Percentile) | Upper (99th Percentile) |
|---|---:|---:|
| `Air temperature [K]` | `295.8000` | `304.1000` |
| `Process temperature [K]` | `306.4990` | `313.2010` |
| `Rotational speed [rpm]` | `1272.9900` | `2182.0100` |
| `Torque [Nm]` | `16.8000` | `63.6010` |
| `Tool wear [min]` | `0.0000` | `222.0100` |

---

## 5. Saved Comparison Results and Interpretation

Both methods were evaluated on the exact same `1,500` validation rows and `1,500` test rows (`prediction_alignment_checked: true` in `data/reports/step4_baseline_summary.json`).

### 5.1 Paired Baseline vs. ANN Metrics (`data/reports/step4_failure_and_alarm_metrics.csv`)

| Split | Method | Accuracy | Precision | Failure Recall | F1 Score | TN | False Alarms (FP) | Missed Failures (FN) | Detected Failures (TP) | False Alarm Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Validation | Fixed Threshold Baseline | 94.47% | 27.14% | 37.25% | 0.3140 | 1,398 | 51 | 32 | 19 | 3.52% |
| Validation | ANN (`src/train_ann.py`) | 97.27% | 91.67% | 21.57% | 0.3492 | 1,448 | 1 | 40 | 11 | 0.07% |
| Test | Fixed Threshold Baseline | 92.73% | 11.84% | 17.65% | 0.1417 | 1,382 | 67 | 42 | 9 | 4.62% |
| Test | ANN (`src/train_ann.py`) | 97.00% | 75.00% | 17.65% | 0.2857 | 1,446 | 3 | 42 | 9 | 0.21% |

*(Source artifacts: `data/reports/step4_failure_and_alarm_metrics.csv`, `data/reports/step3_ann_metrics.csv`, `results/step4_baseline_comparison.png`, `results/step3_test_confusion_matrix.png`, `results/step3_ann_loss_curve.png`.)*

### 5.2 Saved 6-Feature Product Pipeline Metrics (`data/reports/ann_metrics.json`)

The deployed pipeline saved in `models/ann_machine_failure.joblib` (which includes `OneHotEncoder` on `Type` and `max_iter=300`) recorded:
- **Validation Accuracy:** `98.07%`
- **Test Accuracy:** `97.80%`
- **Test Precision:** `73.68%`
- **Test Recall:** `54.90%`
- **Test F1 Score:** `0.6292`

### 5.3 Interpretation

1. **False Alarm Reduction:** On the `1,500` held-out test rows, both the Step 3 script ANN and the Fixed Threshold Baseline detected `9` of `51` actual machine failures (`17.65%` recall). However, the fixed threshold baseline triggered `67` false alarms (`4.62%` false alarm rate, `11.84%` precision), whereas the ANN reduced false alarms to `3` (`0.21%` false alarm rate, `75.00%` precision) and raised overall test accuracy from `92.73%` to `97.00%`.
2. **Value of `Type` Encoding:** Including categorical machine `Type` in the saved pipeline (`ann_metrics.json`) raised test recall from `17.65%` to `54.90%` and F1 from `0.2857` to `0.6292`.
3. **Remaining Weakness:** Because failures represent only `3.39%` of records, high overall accuracy can hide missed failures (`42` missed failures in `step3_ann_metrics.csv`). Neither model achieves high enough failure recall for unsupervised safety-critical deployment.

---

## 6. Application Interface and Test Evidence

### 6.1 Data Flow and Validation

`User Input (Streamlit UI)` $\rightarrow$ `validate_sensor_data()` (`src/product_predict.py`) $\rightarrow$ `ann_model.predict()` & `predict_proba()` $\rightarrow$ `Status + Failure Probability (%)` $\rightarrow$ `CSV Download (machine_prediction.csv)`.

`validate_sensor_data()` checks:
- Input is a dictionary containing all six required fields.
- `Type` is in `["L", "M", "H"]`.
- All five sensor values are finite numbers within observed training bounds (`SENSOR_RANGES`).

### 6.2 Step 6 and Step 7 Verification Evidence

- **Step 6 Manual & Automated Suite (`docs/STEP-6.md`):** `10` planned cases (`8` PASS, `2` PARTIAL, `0` FAIL):
  - `T01` Normal input (`300 K, 310 K, 1500 rpm, 40 Nm, 100 min, M`) $\rightarrow$ `No Machine Failure Detected` (`0.0%`).
  - `T02` Min/Max boundaries $\rightarrow$ Min: `No Machine Failure Detected` (`0.0%`); Max: `Machine Failure Detected` (`99.99%`).
  - `T03`, `T04`, `T06` Invalid inputs (`Tool wear = -10`, text input, `Type = X`) rejected cleanly.
  - `T05` Empty field in Streamlit (`PARTIAL`): number input widget automatically restored its previous number rather than remaining blank.
  - `T07` Missing model file (`PARTIAL`): importing `src/product_predict.py` executes `joblib.load(MODEL_PATH)` at import time and raises an unhandled `FileNotFoundError` traceback.
- **Automated Tests (`src/test_product_predict.py`):** All `3` validation unit checks (missing `Torque [Nm]`, invalid `Type = "X"`, out-of-range `Air temperature [K] = 290`) pass (`ValueError` raised as expected).
- **Saved CSV Comparison (`src/compare_step6_predictions.py`):** Confirmed `docs/evidence/step5/machine_prediction (1).csv` matches `predict_machine_failure()` on all six inputs, prediction status, and failure probability (`0.0%`).
- **Fresh Environment Reproducibility (`data/reports/step7_fresh_check.txt`):** Verified in a separate directory copy with a newly created `.venv` (`requirements-step7-runtime.txt`), `pip check` (0 broken dependencies), validation tests, and CSV parity script.

---

## 7. Limitations and Conclusion

### 7.1 Known Limitations

1. **Class Imbalance & Missed Failures:** Only `3.39%` of rows are failures; the Step 3 script ANN misses `42/51` test failures (`17.65%` recall), and even the 6-feature saved pipeline misses roughly `45%` of test failures (`54.90%` recall).
2. **Unhandled Missing Model Error (`T07`):** `src/product_predict.py` loads `models/ann_machine_failure.joblib` at module import time; if the file is missing, `app.py` fails on import instead of showing a friendly UI message.
3. **Streamlit Empty Input Behaviour (`T05`):** Clearing a numeric input in Streamlit restores its prior value rather than triggering an explicit empty-field error.
4. **Fuzzy Logic Deferred:** Severity classification (`Low`/`Medium`/`High`) and maintenance priority scoring proposed in Step 1 are not yet implemented in Product V1.
5. **Pre-Split Imputation Code:** `src/prepare_data.py` computes medians before splitting; harmless on AI4I 2020 (`0` missing values) but should be moved inside training-only fitting for future datasets.
6. **Artifact Alignment:** `src/train_ann.py` (5 features) and `models/ann_machine_failure.joblib` (6 features with `Type`) differ; unifying training and deployment into a single reproducible script is recommended next work.

### 7.2 Conclusion

The SC08 Predictive Maintenance System demonstrates an end-to-end soft computing workflow from raw data validation (`ai4i2020.csv`) through ANN modeling, fair percentile-threshold baseline comparison, and an interactive Streamlit interface with strict input validation. Compared to the fixed threshold baseline, the ANN sharply reduces false alarms (`67` $\rightarrow$ `3` on test) while maintaining `97.00%`–`97.80%` accuracy. With honest documentation of missed failures, missing-model handling, and deferred Fuzzy Logic, the project is ready for demonstration as an educational decision-support prototype.

---

## 8. Contributions and References

### 8.1 Team Member Contributions

- **Deepak Chaturvedi (`DeepakChaturvedi07`):** Built the Step 2 data preparation and validation pipeline (`src/prepare_data.py`), 256-row isolated scenario generator (`src/generate_test_scenarios.py`), `data/reports/data_quality_report.md`, `data/reports/generated_scenarios_report.md`, `data/README.md`, and Step 7 documentation/reproducibility verification (`README.md`, `report/final_report.md`, `docs/STEP-7.md`, `requirements-step7-runtime.txt`).
- **Ravkesh (`Ravkesh77`):** Authored the Step 1 project contract and validation suite (`docs/STEP-1.md`, `src/validate_step1.py`), Step 3 ANN training and evaluation (`src/train_ann.py`, `notebooks/02_ann_model.ipynb`, `models/ann_machine_failure.joblib`), Step 4 baseline comparison (`src/compare_baseline.py`), Step 5 Streamlit product UI (`app.py`, `src/product_predict.py`), and Step 6 testing/validation (`src/test_product_predict.py`, `docs/STEP-6.md`).
- **Shubham:** Section 33 team member; no prior repository commits recorded in Steps 1–6. Assigned demonstration walkthrough responsibility (problem overview, baseline vs. ANN summary, and live UI rehearsal support).

### 8.2 References

1. Matzka, S. (2020). *AI4I 2020 Predictive Maintenance Dataset*. UCI Machine Learning Repository (Dataset ID: 601, CC BY 4.0). `https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset`
2. Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python* (`MLPClassifier`, `StandardScaler`, `OneHotEncoder`, `ColumnTransformer`).
3. Soft Computing Capstone Workflow Guide — Galgotias University (Steps 1–8).
4. Repository evidence paths: `data/reports/data_quality_report.md`, `data/reports/step3_ann_metrics.csv`, `data/reports/ann_metrics.json`, `data/reports/step4_failure_and_alarm_metrics.csv`, `docs/STEP-6.md`, `docs/STEP-7.md`, `results/`.
