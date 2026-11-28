# SC08 Predictive Maintenance System – Output Definition

## 1. Purpose

This document defines the expected outputs of the SC08 Predictive Maintenance System.

The system analyzes machine sensor readings and provides information about possible machine failures, fault severity, and maintenance priority.

## 2. Input Features

The system uses five sensor inputs:

1. Air temperature (K)
2. Process temperature (K)
3. Rotational speed (RPM)
4. Torque (Nm)
5. Tool wear (Minutes)

## 3. Expected Outputs

The system will generate four main outputs.

### 3.1 Fault Likelihood

Fault likelihood represents the estimated probability of a machine failure.

The Artificial Neural Network (ANN) model will estimate this probability.

The output will be represented as a value between 0 and 1.

Example:

- 0.15 = 15% estimated failure likelihood.
- 0.50 = 50% estimated failure likelihood.
- 0.90 = 90% estimated failure likelihood.

The probability must be evaluated using validation data before being treated as a reliable risk estimate.

### 3.2 Fault Severity

Fault severity represents the seriousness of the detected machine condition.

Fuzzy Logic will be used to evaluate machine operating conditions and classify severity.

Three severity levels are proposed:

| Level | Description |
|---|---|
| Low | Machine conditions appear relatively normal. |
| Medium | Some sensor conditions indicate possible abnormal operation. |
| High | Multiple or significant abnormal conditions require attention. |

### 3.3 Maintenance Priority

Maintenance priority indicates how urgently the machine should be inspected.

The proposed priority levels are:

| Priority | Meaning | Suggested Action |
|---|---|---|
| Low | No significant warning | Continue routine monitoring. |
| Medium | Increased risk detected | Schedule a maintenance inspection. |
| High | Significant risk detected | Arrange prompt maintenance assessment. |

### 3.4 Maintenance Alert

The system will display a warning message based on the predicted condition.

Examples:

- Normal: Machine operating conditions are within the configured checks.
- Warning: Abnormal sensor conditions detected. Inspection recommended.
- Critical: High predicted risk or severity. Prompt maintenance assessment required.

These messages are decision-support alerts and do not replace certified safety systems.

## 4. Initial Fault Likelihood Thresholds

The following probability bands are proposed as initial demonstration thresholds:

| Predicted Probability | Risk Category |
|---|---|
| Below 0.30 | Low |
| 0.30 to below 0.60 | Medium |
| 0.60 to 1.00 | High |

These values are provisional design assumptions. They must be reviewed and tuned using validation results before deployment.

## 5. ANN and Fuzzy Logic Responsibilities

### Artificial Neural Network (ANN)

The ANN model will:

- Accept the five machine sensor inputs.
- Learn patterns from the training dataset.
- Predict the likelihood of machine failure.
- Produce a probability score for risk assessment.

### Fuzzy Logic

The Fuzzy Logic component will:

- Evaluate machine operating conditions.
- Interpret sensor conditions using fuzzy membership functions.
- Estimate fault severity.
- Support maintenance priority decisions.

The final integration rules will be documented and tested during model development.

## 6. Example Output

Example demonstration output:

| Output | Example |
|---|---|
| Fault likelihood | 85% |
| Risk category | High |
| Fault severity | High |
| Maintenance priority | High |
| Maintenance alert | Prompt maintenance assessment recommended |

This is an illustrative example, not an actual model prediction.

## 7. Validation Requirements

The output system must:

1. Generate a valid probability between 0 and 1.
2. Assign a risk category according to the configured thresholds.
3. Produce a valid severity classification.
4. Generate a maintenance priority.
5. Display understandable alert messages.
6. Handle invalid or missing input data appropriately.
7. Produce reproducible results for identical inputs and model settings.

## 8. Safety and Limitations

The predicted fault likelihood is an estimate and does not guarantee that a machine will or will not fail.

Severity and priority classifications are intended to support maintenance decisions.

Physical safety systems, scheduled inspections, and certified maintenance procedures must remain independent of this predictive system.

## 9. Expected Outcome

The expected outcome is an understandable predictive maintenance output that helps users identify possible machine failures, assess fault severity, and prioritize maintenance activities.
