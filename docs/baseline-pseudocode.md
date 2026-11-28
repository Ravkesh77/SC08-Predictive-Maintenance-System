# SC08 Predictive Maintenance System – Threshold Baseline

## 1. Purpose

This document describes the initial rule-based baseline for detecting unusual machine operating conditions.

The baseline will be developed before implementing the Artificial Neural Network (ANN) and Fuzzy Logic models.

Its purpose is to provide a simple reference system against which the advanced models can be compared.

## 2. Input Features

The baseline uses five machine sensor inputs:

1. Air temperature (K)
2. Process temperature (K)
3. Rotational speed (RPM)
4. Torque (Nm)
5. Tool wear (Minutes)

## 3. Threshold Selection Method

The initial baseline will use statistical thresholds calculated from the training dataset.

For each sensor feature:

- Calculate the 1st percentile.
- Calculate the 99th percentile.
- Use these values as the initial lower and upper screening thresholds.

Only the training dataset will be used to calculate these thresholds.

The validation and test datasets will not be used to select or adjust the initial thresholds.

These statistical limits identify unusual sensor readings. They are not certified industrial operating limits or proven machine failure boundaries.

## 4. Baseline Risk Classification

The baseline will count how many sensor readings fall outside their configured screening ranges.

| Abnormal Sensor Readings | Baseline Classification |
|---|---|
| 0 | Normal |
| 1 | Warning |
| 2 or more | High Attention |

These are provisional heuristic categories for the initial demonstration.

They do not represent calibrated failure probabilities.

## 5. Baseline Pseudocode

```text
START

LOAD training dataset

SELECT five sensor features

FOR each sensor feature:
    CALCULATE 1st percentile
    CALCULATE 99th percentile
    STORE lower and upper thresholds

RECEIVE new machine sensor readings

VALIDATE all five input values

IF any input is missing or invalid:
    DISPLAY input validation error
    STOP

SET abnormal_count = 0

FOR each sensor feature:
    IF sensor value is below lower threshold:
        abnormal_count = abnormal_count + 1

    ELSE IF sensor value is above upper threshold:
        abnormal_count = abnormal_count + 1

IF abnormal_count == 0:
    SET classification = NORMAL

ELSE IF abnormal_count == 1:
    SET classification = WARNING

ELSE:
    SET classification = HIGH ATTENTION

DISPLAY classification
DISPLAY abnormal sensor count

END
```

## 6. Example Testing Cases

| Case | Sensor Condition | Expected Baseline Result |
|---|---|---|
| Case 1 | All readings within configured ranges | Normal |
| Case 2 | One reading outside its range | Warning |
| Case 3 | Two readings outside their ranges | High Attention |
| Case 4 | Three or more readings outside their ranges | High Attention |
| Case 5 | Missing sensor input | Validation Error |

The actual sensor values for these cases will be selected after calculating the training-data thresholds.

## 7. Baseline Evaluation

The baseline will be evaluated using the validation and test datasets.

The following evaluation measures will be considered:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

The baseline's screening classifications will be compared with the actual machine failure labels.

Because abnormal sensor readings do not always indicate machine failure, the baseline is intended as a simple reference method rather than a final predictive model.

## 8. Comparison with Advanced Models

| Feature | Threshold Baseline | ANN and Fuzzy Logic |
|---|---|---|
| Method | Statistical rules | Machine learning and fuzzy reasoning |
| Complexity | Low | Higher |
| Learning from data | No model training | ANN learns from training data |
| Risk assessment | Abnormal reading count | Predicted failure likelihood and fuzzy severity |
| Purpose | Initial reference | Advanced predictive maintenance |

## 9. Limitations

- Thresholds may identify unusual readings that do not cause machine failure.
- Normal readings do not guarantee that a machine is free from faults.
- The baseline does not provide a calibrated failure probability.
- Statistical thresholds depend on the training dataset distribution.
- Additional evaluation is required before practical industrial use.

## 10. Expected Outcome

The threshold baseline will provide a simple and reproducible reference for identifying unusual machine sensor conditions.

Its results will help evaluate whether the advanced ANN and Fuzzy Logic system provides better predictive maintenance decision support.

The baseline must not replace physical safety systems or certified maintenance procedures.
