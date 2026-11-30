# Step 4 - Fair Baseline Comparison

## Team and Project

**Project:** SC08 - Predictive Maintenance System

**Objective:** Compare a fixed sensor-threshold baseline with an Artificial Neural Network (ANN) for machine failure prediction.

**Team Members:** [Insert team member names]

## Question

Does the ANN model identify machine failures more effectively than a simple fixed sensor-threshold baseline?

The comparison evaluates both methods using the same validation and test records and the same actual machine-failure labels.

## Data and Scenarios

The evaluation uses the UCI AI4I 2020 Predictive Maintenance Dataset.

The dataset was divided into:

| Dataset | Records |
|---|---:|
| Training | 7,000 |
| Validation | 1,500 |
| Test | 1,500 |
| Total | 10,000 |

The target column is `Machine failure`:

- `0` = No Failure
- `1` = Machine Failure

Five sensor features are used for the threshold baseline:

- Air temperature [K]
- Process temperature [K]
- Rotational speed [rpm]
- Torque [Nm]
- Tool wear [min]

The project also contains 256 generated testing scenarios. These are kept separate from the original training, validation, and test datasets and are not included in the Step 4 performance metrics.

## Baseline Rule

A fixed sensor-threshold baseline is used as the traditional screening method.

For each of the five sensor features:

1. Calculate the 1st percentile using the training dataset.
2. Calculate the 99th percentile using the training dataset.
3. Use these values as the lower and upper screening limits.
4. Flag a sensor reading when it is below the lower limit or above the upper limit.

**Operational decision used in Step 4:** If one or more of the five sensor readings is outside its limits, the baseline raises an alarm (`1`). Otherwise, it predicts no alarm (`0`).

The thresholds are calculated only from training data to avoid using validation or test information during threshold selection.

### Calculated Sensor Thresholds

| Sensor Feature | Lower Limit | Upper Limit |
|---|---:|---:|
| Air temperature [K] | 295