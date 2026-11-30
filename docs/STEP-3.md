# Step 3: Build and Train an ANN

## Objective
Build an Artificial Neural Network (ANN) to predict machine failures using the SC08 Predictive Maintenance System dataset.

## Input Features
- Machine type
- Air temperature
- Process temperature
- Rotational speed
- Torque
- Tool wear

## Target
`Machine failure`: 0 means no failure and 1 means failure.

## Model
A scikit-learn MLPClassifier with hidden layers of 64 and 32 neurons. Numerical features are standardized, and machine type is one-hot encoded.

## Evaluation
The model is evaluated using accuracy, precision, recall, F1-score, and a confusion matrix.

## Outputs
- `models/ann_machine_failure.joblib`
- `data/reports/ann_test_predictions.csv`
- `data/reports/ann_metrics.json`

## How to Run
Execute `python src/train_ann.py` from the project root.

## Limitation
Predictions require validation before use in real maintenance decisions.

## Analysis of Missed Machine Failures

The ANN model was evaluated using validation and test datasets. The test failure recall score was 0.549, which means the model detected approximately 55% of actual machine failures.

The model missed **9 actual machine failures** in the test dataset. These missed failures are known as False Negatives (FN).

Overall accuracy can be misleading in machine failure prediction because the dataset may contain more normal machine records than failure records. A model can achieve high accuracy by mostly predicting No Failure while still missing actual machine failures.

One possible reason for missed failures is class imbalance, where there are fewer failure examples than normal machine examples. Other reasons may include overlapping sensor patterns and limitations of the ANN model.

The confusion matrix helps identify correctly detected failures, missed failures, and incorrect predictions.

**Limitation:** This ANN model is developed for educational and learning purposes. It cannot replace real machine inspections, professional maintenance, or industrial safety systems.