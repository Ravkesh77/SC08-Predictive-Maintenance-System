# Step 3 - Artificial Neural Network (ANN) Model

## Objective

Build an Artificial Neural Network (ANN) to predict machine failures using the SC08 Predictive Maintenance System dataset.

## Input Features

The ANN uses the following machine sensor features:

- Air temperature [K]
- Process temperature [K]
- Rotational speed [rpm]
- Torque [Nm]
- Tool wear [min]

Machine type is also encoded as a categorical input feature.

## Target

`Machine failure`: 0 means No Failure and 1 means Machine Failure.

## Model

A Multi-Layer Perceptron (MLP) classifier is used with two hidden layers containing 64 and 32 neurons.

Numerical features are standardized, and categorical machine type data is one-hot encoded.

## Evaluation

The model is evaluated using:

- Accuracy
- Macro precision, recall, and F1-score
- Machine-failure precision, recall, and F1-score
- Confusion matrix values

### Validation Results

| Metric | Result |
|---|---:|
| Accuracy | 97.27% |
| Failure precision | 91.67% |
| Failure recall | 21.57% |
| Failure F1-score | 0.3492 |
| True positives | 11 |
| False positives | 1 |
| False negatives | 40 |
| True negatives | 1448 |

### Test Results

| Metric | Result |
|---|---:|
| Accuracy | 97.00% |
| Failure precision | 75.00% |
| Failure recall | 17.65% |
| Failure F1-score | 0.2857 |
| True positives | 9 |
| False positives | 3 |
| False negatives | 42 |
| True negatives | 1446 |

## Outputs

- `models/ann_machine_failure.joblib`
- `data/reports/step3_validation_predictions.csv`
- `data/reports/step3_test_predictions.csv`
- `data/reports/step3_ann_metrics.csv`

## Analysis of Missed Machine Failures

The ANN model detected 9 out of 51 actual machine failures in the test dataset. Its failure recall was 17.65%.

The model missed **42 actual machine failures** in the test dataset. These missed failures are known as False Negatives (FN).

Overall accuracy can be misleading in machine failure prediction because the dataset contains more normal machine records than failure records. A model can achieve high accuracy by mostly predicting No Failure while still missing actual machine failures.

Possible reasons include class imbalance, overlapping sensor patterns, and limitations of the ANN model.

The confusion matrix helps identify correctly detected failures, missed failures, and incorrect predictions.

**Limitation:** This ANN model is developed for educational and learning purposes. It cannot replace real machine inspections, professional maintenance, or industrial safety systems.