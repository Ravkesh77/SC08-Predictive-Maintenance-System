
# Step 6 - Testing and Validation

## Project and Environment

- Project: SC08 Predictive Maintenance System
- Branch: `step-6-testing`
- Commit tested: `af984b6`
- Python version: `3.14.0`
- Environment: `.venv`
- Interface: Streamlit
- Launch command: `python -m streamlit run app.py`
- Main input features:
  - Air temperature [K]
  - Process temperature [K]
  - Rotational speed [rpm]
  - Torque [Nm]
  - Tool wear [min]
  - Type

## Planned Tests and Results

| ID | Input or Action | Expected Behaviour | Actual Result | Status |
|---|---|---|---|---|
| T01 | Enter valid machine sensor values and predict | Display failure prediction and related result details | No Machine Failure Detected; Failure Probability: 0.0%. No error occurred. | PASS |
| T02 | Test documented lower and upper input limits | Accept valid boundary values | Minimum values accepted: No Machine Failure Detected (0.0%). Maximum values accepted: Machine Failure Detected (99.99%). | PASS |
| T03 | Enter a negative sensor measurement | Reject invalid input with a clear message | Negative Tool Wear (-10) rejected. Error displayed: Number is outside the allowed range (0 to 500). No new prediction was made. | PASS |
| T04 | Enter text in a numeric field | Show a validation message and prevent invalid prediction | Attempted to enter text in Air Temperature. The numeric field rejected the text and displayed a red validation outline. | PASS |
| T05 | Leave a required input empty | Explain the missing input | Air Temperature automatically restored a number when cleared. The application did not allow the field to remain empty. | PARTIAL |
| T06 | Enter an invalid machine Type | Reject invalid input with a clear message | Invalid Type X rejected by backend with ValueError: Machine Type must be L, M, or H. Dropdown also displayed No results for X. | PASS |
| T07 | Test application with required model file unavailable in a temporary copy | Show a clear missing-model error without crashing | Missing model correctly detected, but module import raised an unhandled FileNotFoundError traceback. | PARTIAL |
| T08 | Restore the model and retry prediction | Application should predict normally again | Original model confirmed available. Prediction successful: No Machine Failure Detected; Failure Probability: 0.0%. | PASS |
| T09 | Compare application prediction with saved prediction method | Both methods should return the same prediction and failure probability | Both returned No Machine Failure Detected (prediction: 0, failure probability: 0.0%). | PASS |
| T10 | Run automated input validation tests | All invalid inputs should be rejected | All 3 tests passed: missing field, invalid machine type, and out-of-range temperature. | PASS |

## Evidence

| Test ID | Evidence |
|---|---|
| T01 | Screenshot of successful prediction result |
| T02 | Screenshots of successful minimum and maximum boundary predictions |
| T03 | Screenshot showing the negative-input validation error |
| T04 | Screenshot showing text rejected in the numeric field |
| T05 | Screenshot or observation showing the number field restoring its value |
| T06 | Screenshot of invalid Type dropdown and terminal validation error |
| T07 | Terminal screenshot showing FileNotFoundError for missing model |
| T08 | Screenshot showing successful prediction after model availability was confirmed |
| T09 | Terminal output showing saved prediction method result and matching Streamlit app screenshot |
| T10 | Terminal screenshot showing all 3 automated tests passed |

## Failures, Fixes and Retests

- T03: Negative sensor input was rejected by the Streamlit number field.
- T04: Text input was rejected by the numeric field.
- T05: The interface restored the cleared input automatically. Empty-field validation was not fully verified.
- T06: Invalid machine Type was rejected by backend validation.
- T07: Missing model file caused an unhandled FileNotFoundError. Friendly error handling remains a known issue.
- T08: Confirmed the original model was available and prediction worked again.
- T09: Confirmed that the Streamlit application and saved prediction method returned matching results.
- T10: All three automated input-validation tests passed.

## Known Limits

- Testing covers selected machine sensor inputs and application behaviour.
- Results depend on the saved ANN model and available test data.
- Testing does not guarantee detection of every possible machine failure.
- Additional testing may be required for real industrial environments.

## Contributions

- Ravkesh: Performed application testing, input validation, prediction comparison, automated testing, debugging and Step 6 documentation.

## Final Testing Summary

- Total test cases: 10
- Passed: 8
- Partial: 2
- Failed: 0

The application successfully completed the main prediction, boundary testing, input validation, model recovery, prediction comparison and automated validation tests. Two limitations were identified and documented for future improvement.
