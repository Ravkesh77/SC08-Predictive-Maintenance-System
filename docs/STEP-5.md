# Step 5 - Product V1

## Team and project

- Project code: SC08
- Project title: Predictive Maintenance System
- Branch: `step-5-product-v1`

## User task

The application is designed for users who want to monitor machine conditions and identify possible machine failures using sensor measurements.

## Interface and method

- Interface type: Streamlit web application
- Main method: Artificial Neural Network (ANN)
- Model: Previously trained and saved ANN model
- Additional method: Fuzzy Logic is part of the overall project design but is not yet integrated into the current Product V1 prediction pipeline.

## Input features

The application accepts the following inputs:

1. Air temperature [K]
2. Process temperature [K]
3. Rotational speed [rpm]
4. Torque [Nm]
5. Tool wear [min]
6. Machine Type (`L`, `M`, or `H`)

## Current application outputs

- Machine failure prediction
- Failure probability
- Downloadable prediction results in CSV format
- Input validation messages for invalid sensor measurements

**Planned extension:** Fuzzy Logic-based fault severity assessment and maintenance priority are not yet available in the current application.

## Application flow

User Input -> Input Validation -> Saved ANN Model -> Failure Prediction -> Display Results -> CSV Download

## Project files

- `app.py` - Streamlit dashboard and user interface
- `src/product_predict.py` - Input validation and ANN prediction method
- `src/test_product_predict.py` - Prediction test script
- `models/ann_machine_failure.joblib` - Previously trained ANN model
- `requirements.txt` - Project dependencies
- `docs/STEP-5.md` - Step 5 project report
- `docs/evidence/step5/` - Step 5 screenshots and test evidence

## Launch instructions

1. Open the project folder in VS Code.
2. Activate the virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies if required:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```powershell
   streamlit run app.py
   ```

5. Enter machine sensor measurements and select the machine type.
6. Click **Predict Machine Failure** to view the result.
7. Use the CSV download option to save the prediction.


## Test observations

| Test | Actual observation | Status |
|---|---|---|
| Normal input | Prediction ran successfully for Air = 300 K, Process = 310 K, Speed = 1500 rpm, Torque = 40 Nm, Tool wear = 100 min, Type = M. | Passed |
| Invalid input | Air temperature of 290 K was rejected with a clear validation message. | Passed |
| Dashboard prediction | Streamlit dashboard displayed prediction results for valid input. | Passed |
| CSV download | Prediction results were downloaded in CSV format. | Passed |
| Missing field | Missing Torque input was rejected with a validation error. | Passed |
| Invalid machine type | Machine Type X was rejected. | Passed |
| Lower boundary input | All minimum sensor values were accepted. | Passed |
| Upper boundary input | All maximum sensor values were accepted. | Passed |

**Not yet tested:** Missing model file and other missing-service scenarios.


## Limitations and responsible use

- Predictions depend on the previously trained ANN model.
- The model's output is an estimate and should not be treated as a guarantee that a machine is safe.
- Sensor input ranges are based on the observed training data ranges and are not certified physical safety limits.
- A displayed failure probability is a model output, not a guarantee of actual failure likelihood.
- Fuzzy Logic-based severity assessment and maintenance prioritization remain future integration work.

## Evidence


## Evidence

Evidence files are stored in `docs/evidence/step5/`.

| Evidence | File |
|---|---|
| Streamlit dashboard and successful prediction | `dashboard_prediction.png` |
| Invalid sensor input validation | `invalid_input.png` |
| Downloaded prediction result | `machine_prediction (1).csv` |

The CSV evidence was checked and contains the input sensor measurements, machine type, ANN prediction, and failure probability.


`docs/evidence/step5/`

Suggested evidence:

- Streamlit dashboard screenshot
- Successful prediction screenshot
- Invalid input validation screenshot
- Downloaded CSV result
- Test execution output

## Team contributions

Record the actual contributions of each team member here.

## Completion status

The Streamlit interface, ANN prediction integration, input validation, and CSV download have been implemented and manually checked. Additional automated and boundary testing, evidence collection, and final review should be completed before Step 5 is submitted.