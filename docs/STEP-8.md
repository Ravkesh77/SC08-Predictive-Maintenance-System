# Step 8 - Final Demonstration, Checks and Handover

## Project and Checked Version

- **Project:** SC08 — Predictive Maintenance System (Galgotias University, Section 33)
- **Faculty Guide:** Bipul Shahi
- **Branch:** `step-8-final-demo` (created from `step-7-final-documentation`)
- **Tested Published Code Commit:** `8c6adeb` (fresh clone of `step-7-final-documentation` from GitHub)
- **Documentation Note:** This handover commit adds `docs/STEP-8.md`, `data/reports/step8_final_checks.txt`, and the `README.md` branch reference update; runtime code (`app.py`, `src/product_predict.py`) and `models/ann_machine_failure.joblib` remain identical to tested commit `8c6adeb`.
- **Date Checked:** `2026-12-04`
- **Python Version:** `Python 3.13.3` (`.venv` installed from `requirements-step7-runtime.txt`)
- **Review Status:** `Submitted for review` (faculty approval is recorded only after received)

---

## Final Published-Clone Checks (`data/reports/step8_final_checks.txt`)

All checks were rerun on a fresh GitHub clone of `step-7-final-documentation` (`8c6adeb`) inside a new virtual environment:

- **SHA-256 Checksums:**
  - `models/ann_machine_failure.joblib`: `AC3F193E1C8E40216AF3D5F753E96E0C969A33E8836789BB336AEF182316F0A4`
  - `app.py`: `407F7B47E74D994709E639EBDD61F515FA4E81DE9859ACD53EDFF505B7AC876E`
- **`python -m pip check`:** `No broken requirements found.`
- **`python src/test_product_predict.py`:** `3/3 PASS` (`Missing field`, `Invalid machine type`, `Out-of-range temperature`).
- **`python src/compare_step6_predictions.py`:** `PASS` — all six inputs, prediction status (`No Machine Failure Detected`), and failure probability (`0.0%`) match `docs/evidence/step5/machine_prediction (1).csv`.

---

## Demonstration Observations

*(These observations come from technical verification on the fresh published clone of `8c6adeb`, alongside historical Step 5/Step 6 UI evidence.)*

| Case | What Was Tested / Shown | Observed Result |
|---|---|---|
| Normal operating sample | `Air=300.0 K`, `Process=310.0 K`, `Speed=1500 rpm`, `Torque=40.0 Nm`, `Tool wear=100 min`, `Type=M` | `No Machine Failure Detected` (`0.0%`); matches `docs/evidence/step5/machine_prediction (1).csv`. |
| Lower boundary | Minimum `SENSOR_RANGES` (`295.3 K`, `305.7 K`, `1181 rpm`, `3.8 Nm`, `0 min`, `Type=L`) | Accepted; `No Machine Failure Detected` (`0.0%`). |
| Upper boundary | Maximum `SENSOR_RANGES` (`304.4 K`, `313.8 K`, `2886 rpm`, `76.6 Nm`, `253 min`, `Type=H`) | Accepted; `Machine Failure Detected` (`99.99%`). |
| Invalid out-of-range input | `Air temperature [K] = 290.0` (all other inputs valid) | Rejected with `ValueError: Air temperature [K] must be between 295.3 and 304.4.` |
| Invalid machine Type | `Type = "X"` (all other inputs valid) | Rejected with `ValueError: Machine Type must be L, M, or H.` |
| Fresh UI browser CSV download | Run `python -m streamlit run app.py`, predict normal sample, download `machine_prediction.csv`, compare via `compare_step6_predictions.py` | Pending live browser download during local user/faculty demo; automated parity with Step 5 UI CSV (`machine_prediction (1).csv`) passed. |
| Missing model file | Historical Step 6 `T07` observation | Unhandled `FileNotFoundError` at import time in `src/product_predict.py` (kept as open limitation). |

---

## Known Limitations (Open)

1. **Missing Model Error (`T07`):** Importing `src/product_predict.py` executes `joblib.load(MODEL_PATH)` immediately and raises `FileNotFoundError` if `models/ann_machine_failure.joblib` is absent instead of showing a friendly Streamlit error.
2. **Streamlit Empty Numeric Field (`T05`):** Clearing a numeric input in Streamlit restores its prior value rather than leaving the field empty.
3. **Class Imbalance & Missed Failures:** Only `3.39%` of AI4I 2020 rows are failures; the Step 3 script (`src/train_ann.py`) misses `42/51` test failures (`17.65%` recall), while the saved 6-feature pipeline (`models/ann_machine_failure.joblib`, `ann_metrics.json`) reaches `54.90%` test recall (`97.80%` accuracy).
4. **Fuzzy Logic Deferred:** Step 1 severity and maintenance priority scoring are not yet integrated into `app.py`.
5. **Pre-Split Median Imputation Call:** `src/prepare_data.py` computes medians before splitting (`0` missing values in AI4I 2020; should fit on training split only for future incomplete data).

---

## Team Contributions and System Understanding

- **Deepak Chaturvedi (`DeepakChaturvedi07`):**
  - *Completed work & files:* Step 2 data preparation pipeline (`src/prepare_data.py`), 256-row isolated scenario generator (`src/generate_test_scenarios.py`), `data/raw/ai4i2020.csv`, `data/processed/*`, `data/reports/data_quality_report.md`, `data/reports/generated_scenarios_report.md`, `data/README.md`, Step 7–8 docs/checks (`README.md`, `docs/STEP-7.md`, `docs/STEP-8.md`, `report/final_report.md`, `presentation/project_presentation.pptx`, `requirements-step7-runtime.txt`, `src/compare_step6_predictions.py`, fresh logs).
  - *Design decision & limit:* Used stratified 70/15/15 splitting (`SEED=42`) to preserve the `3.39%` failure rate and isolated generated scenarios; noted pre-split imputation call as a future fix.
  - *Demo responsibility:* Data pipeline, baseline/ANN comparison summary, fresh-environment checks, and GitHub handover.
- **Ravkesh (`Ravkesh77`):**
  - *Completed work & files:* Step 1 contract & validator (`docs/STEP-1.md`, `src/validate_step1.py`), Step 3 ANN training/evaluation (`src/train_ann.py`, `notebooks/02_ann_model.ipynb`, `models/ann_machine_failure.joblib`), Step 4 fair baseline comparison (`src/compare_baseline.py`, `results/step4_baseline_comparison.png`), Step 5 Streamlit Product V1 (`app.py`, `src/product_predict.py`), and Step 6 testing (`src/test_product_predict.py`, `docs/STEP-6.md`).
  - *Design decision & limit:* Enforced strict observed training sensor bounds (`SENSOR_RANGES`) before calling `ann_model.predict()`; noted import-time `joblib.load()` (`T07`) and deferred Fuzzy Logic as remaining limits.
  - *Demo responsibility:* ANN architecture, baseline false-alarm reduction (`67` -> `3`), and live Streamlit UI walkthrough.
- **Shubham:**
  - *Completed work & files:* No prior repository commits recorded in Steps 1–6.
  - *Demo responsibility:* Problem motivation, input/output overview, and live presentation/demo walkthrough support (Section 33).

---

## Handover Files and Project Showcase

- **Handover Branch:** `step-8-final-demo` (`https://github.com/Ravkesh77/SC08-Predictive-Maintenance-System/tree/step-8-final-demo`)
- **Report:** `report/final_report.md` and `report/final_report.pdf`
- **Presentation (8 slides):** `presentation/project_presentation.pptx` and `presentation/project_presentation.pdf`
- **Final Checks Log:** `data/reports/step8_final_checks.txt`
- **LinkedIn Project Showcase Post:** Submitted in the dedicated Step 8 portal field upon publication (must use **Anyone** audience, GitHub `step-8-final-demo` link, readable project image, team credit, and clickable `@Bipul Shahi` & `@Galgotias University` mentions).
