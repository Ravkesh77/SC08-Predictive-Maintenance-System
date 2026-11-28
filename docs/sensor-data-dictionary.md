# SC08 Sensor Data Dictionary

## 1. Purpose

This document describes the five sensor input features used by the SC08 Predictive Maintenance System.

The sensor values are taken from the AI4I 2020 Predictive Maintenance Dataset.

## 2. Sensor Input Definitions

| No. | Sensor Feature | Unit | Description |
|---|---|---|---|
| 1 | Air temperature | Kelvin (K) | Measures the surrounding air temperature. |
| 2 | Process temperature | Kelvin (K) | Measures the machine process temperature. |
| 3 | Rotational speed | RPM | Represents the machine's rotational speed. |
| 4 | Torque | Nm | Represents the rotational force applied to the machine. |
| 5 | Tool wear | Minutes | Represents accumulated tool usage time. |

## 3. Dataset Column Names

The exact column names used in the dataset are:

- `Air temperature [K]`
- `Process temperature [K]`
- `Rotational speed [rpm]`
- `Torque [Nm]`
- `Tool wear [min]`

## 4. Input Data Types

| Feature | Expected Data Type |
|---|---|
| Air temperature [K] | Numeric |
| Process temperature [K] | Numeric |
| Rotational speed [rpm] | Numeric |
| Torque [Nm] | Numeric |
| Tool wear [min] | Numeric |

## 5. Data Validation Rules

The following checks will be applied to sensor inputs:

1. All five sensor values must be provided.
2. Sensor readings must be numeric.
3. Missing sensor values must be rejected by the input validator.
4. Air temperature must be between 250 K and 350 K.
5. Process temperature must be between 250 K and 350 K.
6. Rotational speed must not be negative.
7. Torque must not be negative.
8. Tool wear must not be negative.

These checks follow the existing data preparation validation rules.

## 6. Target Variable

The dataset also contains the target variable:

`Machine failure`

- `0` = No machine failure
- `1` = Machine failure

This target is used for supervised machine learning.

## 7. Data Source

AI4I 2020 Predictive Maintenance Dataset

Source: https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

## 8. Important Note

The five sensor features are the input variables for the predictive maintenance model. The target variable is used during model training and evaluation.

The sensor validation ranges are initial data-quality checks and should not be interpreted as certified industrial safety limits.
