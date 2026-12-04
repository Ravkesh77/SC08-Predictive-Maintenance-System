# SC08 - Predictive Maintenance System

Machine failure prediction web application and evaluation pipeline built for the **Soft Computing** capstone workflow at **Galgotias University** (Section 33).

- **Project Code:** SC08
- **Final Handover Branch (Step 8):** `step-8-final-demo` (branched from `step-7-final-documentation`)
- **Team Members:** Deepak Chaturvedi, Ravkesh, Shubham
- **Faculty Guide:** Bipul Shahi
- **Repository:** `https://github.com/Ravkesh77/SC08-Predictive-Maintenance-System`

> **Educational-Use Notice:** This application is a decision-support prototype built on the UCI AI4I 2020 dataset. It must **not** replace physical safety shutdown systems, scheduled inspections, or certified industrial maintenance procedures.

---

## Project Structure

- `app.py` — Streamlit dashboard for interactive machine failure prediction and CSV export
- `src/prepare_data.py` — Data cleaning, validation, and stratified 70/15/15 split (`train.csv`, `validation.csv`, `test.csv`)
- `src/generate_test_scenarios.py` — Isolated 256-row scenario generator (`GEN-PM-001` to `GEN-PM-256`)
- `src/train_ann.py` — ANN training, confusion matrices, loss curve, and metrics export
- `src/compare_baseline.py` — Fair comparison of Step 3 ANN vs. training-only 1st/99th-percentile threshold baseline
- `src/product_predict.py` — Input validation and saved ANN pipeline inference (`models/ann_machine_failure.joblib`)
- `src/test_product_predict.py` — Automated input-validation test script (missing field, invalid type, out-of-range temperature)
- `src/compare_step6_predictions.py` — Verifies downloaded UI prediction CSV against `predict_machine_failure()` or another CSV
- `report/final_report.md` & `report/final_report.pdf` — Final project report
- `presentation/project_presentation.pptx` & `presentation/project_presentation.pdf` — 8-slide project presentation
- `docs/STEP-7.md` — Step 7 technical review, rehearsal log, and environment record
- `docs/STEP-8.md` — Step 8 final checks, demonstration observations, contributions, and handover record

---

## Quick Start on Windows

Tested with **Python 3.13.3** and the compatible direct dependencies in `requirements-step7-runtime.txt` (which match the `scikit-learn==1.9.1` and `joblib==1.6.0` runtime used by `models/ann_machine_failure.joblib`; `requirements.txt` preserves the original Python 3.14 freeze).

```powershell
git clone --branch step-8-final-demo https://github.com/Ravkesh77/SC08-Predictive-Maintenance-System.git
cd SC08-Predictive-Maintenance-System
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-step7-runtime.txt
python -m pip check
python -m streamlit run app.py
```

---

## First User Action and Expected Output

1. Launch the Streamlit app (`python -m streamlit run app.py`).
2. Keep or enter the default normal operating sample:
   - **Machine Type:** `M`
   - **Air Temperature (K):** `300.0`
   - **Process Temperature (K):** `310.0`
   - **Rotational Speed (rpm):** `1500`
   - **Torque (Nm):** `40.0`
   - **Tool Wear (min):** `100`
3. Click **Predict Machine Failure**.
4. **Expected result:** `No Machine Failure Detected`, `Failure Probability: 0.0%`, and a **Download Prediction as CSV** button (`machine_prediction.csv`).
5. **Invalid-input check:** Enter `Air Temperature (K) = 290.0` and click **Predict Machine Failure**. Expected output: `Invalid Input: Air temperature [K] must be between 295.3 and 304.4.` with no prediction displayed.

---

## Automated Checks and Evidence Paths

Run from the repository root with the virtual environment activated:

```powershell
python src/test_product_predict.py
python src/compare_step6_predictions.py
```

Key evidence files:
- `data/reports/step8_final_checks.txt` — Final published-clone checks, checksums, validation tests, and case outputs
- `data/reports/step7_fresh_check.txt` — Fresh virtual-environment install, `pip check`, validation tests, and CSV parity log
- `data/reports/step4_failure_and_alarm_metrics.csv` — Saved Validation/Test comparison metrics (Baseline vs. ANN)
- `data/reports/ann_metrics.json` — Saved 6-feature ANN pipeline metrics
- `results/step4_baseline_comparison.png` — Failure recall vs. false alarm rate chart
- `results/step3_test_confusion_matrix.png` — Test split confusion matrix
- `docs/evidence/step5/` — UI screenshots and saved CSV prediction sample
