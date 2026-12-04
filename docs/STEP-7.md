# Step 7 - Final Report, Run Instructions and Demonstration Preparation

## Project and Checked Version

- **Project:** SC08 — Predictive Maintenance System (Galgotias University, Section 33)
- **Faculty Guide:** Bipul Shahi
- **Branch:** `step-7-final-documentation` (created from `step-6-testing` at commit `de2c06d`)
- **Python Version Tested:** `Python 3.13.3` (fresh virtual environment `.venv` using `requirements-step7-runtime.txt`)
- **Status:** Prepared for Step 7 review (Steps 1–6 portal faculty feedback not yet published)

---

## Technical Review and Feedback Action List

| Check or gap | Action and evidence | Status |
|---|---|---|
| `README.md` was missing on `step-6-testing` (deleted in Step 2) | Created `README.md` with branch, Python `3.13.3`, `requirements-step7-runtime.txt`, install/launch commands, first user action, and evidence paths. | Done |
| `requirements.txt` pinned Python 3.14 versions (`pandas==3.0.6`, `numpy==2.5.4`, `streamlit==1.67.0`) | Added `requirements-step7-runtime.txt` recording the tested compatible runtime (`pandas==2.2.3`, `numpy==2.2.6`, `scikit-learn==1.9.1`, `joblib==1.6.0`, `streamlit==1.56.0`) matching `models/ann_machine_failure.joblib`. | Done |
| Automated validation tests & saved prediction CSV parity needed fresh verification | Added `src/compare_step6_predictions.py`; reran `src/test_product_predict.py` (3/3 PASS) and CSV parity against `docs/evidence/step5/machine_prediction (1).csv` (PASS). | Done |
| Fresh-install reproducibility check | Cloned/copied project to an isolated folder with a new `.venv`, installed `requirements-step7-runtime.txt`, ran `pip check` (0 broken requirements), validation tests, and CSV parity. Logged in `data/reports/step7_fresh_check.txt`. | PASS (separate copy) |
| `docs/STEP-4.md` ended mid-table at line 64 | Left historical Step 4 file untouched; documented complete saved thresholds (`data/reports/step4_sensor_thresholds.csv`) and paired metrics (`data/reports/step4_failure_and_alarm_metrics.csv`) in `report/final_report.md`. | Done (report updated) |
| Difference between `src/train_ann.py` (5 features, 17.65% test recall) and `models/ann_machine_failure.joblib` (6 features with `Type`, 54.90% test recall in `ann_metrics.json`) | Documented both metric sets transparently in `report/final_report.md` and `presentation/project_presentation.pptx`. | Open limitation |
| Step 6 `T07`: Missing `models/ann_machine_failure.joblib` raises unhandled `FileNotFoundError` at import time in `src/product_predict.py` | Kept visible in `report/final_report.md` and `presentation/project_presentation.pptx` for future UI error-handling improvement. | Open limitation |
| Step 6 `T05`: Streamlit `st.number_input` restores prior value when cleared instead of leaving field blank | Recorded UI widget behaviour in `report/final_report.md`. | Open limitation |
| Step 1 Fuzzy Logic severity & priority extension not yet in Product V1 (`docs/STEP-5.md`) | Documented in `report/final_report.md` and slides as planned next work. | Open limitation |
| `src/prepare_data.py` runs median imputation before splitting | Noted in `report/final_report.md` (AI4I 2020 has `0` missing values, so 0 values imputed; move fit inside training split for future incomplete data). | Open limitation |
| Final report & 8-slide presentation | Prepared `report/final_report.md`, `report/final_report.pdf`, `presentation/project_presentation.pptx` (8 slides), and `presentation/project_presentation.pdf`. | Files prepared |
| Steps 1–6 portal faculty feedback | No faculty feedback published on portal yet for Steps 1–6 at time of Step 7 preparation. | Not yet received |

---

## Demonstration Rehearsal Observations

| Case | Action | Expected Behaviour | Rehearsal Observation |
|---|---|---|---|
| Normal operating input | Run `predict_machine_failure` with `Air=300.0 K`, `Process=310.0 K`, `Speed=1500 rpm`, `Torque=40.0 Nm`, `Tool wear=100 min`, `Type=M` | `No Machine Failure Detected` and matching saved CSV result | Returned `No Machine Failure Detected` (`0.0%`); `src/compare_step6_predictions.py` returned `PASS` against `docs/evidence/step5/machine_prediction (1).csv`. |
| Lower boundary | Run with minimum `SENSOR_RANGES` (`Air=295.3 K`, `Process=305.7 K`, `Speed=1181 rpm`, `Torque=3.8 Nm`, `Tool wear=0 min`, `Type=L`) | Accept minimum limits and return prediction | Accepted; returned `No Machine Failure Detected` (`0.0%`). |
| Upper boundary | Run with maximum `SENSOR_RANGES` (`Air=304.4 K`, `Process=313.8 K`, `Speed=2886 rpm`, `Torque=76.6 Nm`, `Tool wear=253 min`, `Type=H`) | Accept maximum limits and return prediction | Accepted; returned `Machine Failure Detected` (`99.99%`). |
| Invalid out-of-range temperature | Change `Air temperature [K]` to `290` (`src/test_product_predict.py`) | Raise `ValueError` range error; no prediction | `PASS`: raised `Air temperature [K] must be between 295.3 and 304.4.` |
| Invalid machine type & missing field | Pass `Type="X"` and omit `Torque [Nm]` (`src/test_product_predict.py`) | Raise `ValueError`; reject invalid input | `PASS`: raised `Machine Type must be L, M, or H.` and `Missing input fields: Torque [Nm]`. |
| Missing model file | Historical Step 6 `T07` check in separate temporary copy | Friendly error message without traceback | Historical `PARTIAL` from `docs/STEP-6.md` (`FileNotFoundError` at import); remains an open limitation. |

---

## Final Step 7 Deliverable Paths

- Milestone record: `docs/STEP-7.md`
- Quick-start guide: `README.md`
- Runtime dependencies tested: `requirements-step7-runtime.txt`
- Fresh environment log: `data/reports/step7_fresh_check.txt`
- Final report: `report/final_report.md` and `report/final_report.pdf`
- Presentation (8 slides): `presentation/project_presentation.pptx` and `presentation/project_presentation.pdf`

---

## Team Contributions (Section 33)

- **Deepak Chaturvedi (`DeepakChaturvedi07`):** Completed Step 2 data preparation (`src/prepare_data.py`), isolated 256-scenario generation (`src/generate_test_scenarios.py`), `data/reports/data_quality_report.md`, `data/reports/generated_scenarios_report.md`, `data/README.md`, and Step 7 documentation/fresh-environment verification (`README.md`, `docs/STEP-7.md`, `report/final_report.md`, `requirements-step7-runtime.txt`).
- **Ravkesh (`Ravkesh77`):** Completed Step 1 contract & validation (`docs/STEP-1.md`, `src/validate_step1.py`), Step 3 ANN model & confusion/loss analysis (`src/train_ann.py`, `notebooks/02_ann_model.ipynb`, `models/ann_machine_failure.joblib`), Step 4 baseline comparison (`src/compare_baseline.py`), Step 5 Streamlit product UI (`app.py`, `src/product_predict.py`), and Step 6 testing (`src/test_product_predict.py`, `docs/STEP-6.md`).
- **Shubham:** Section 33 team member; no prior repository commits recorded in Steps 1–6. Assigned demonstration walkthrough responsibility (problem overview, baseline vs. ANN summary, and live UI rehearsal support).
