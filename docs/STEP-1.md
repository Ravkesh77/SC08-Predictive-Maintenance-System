# SC08 Predictive Maintenance System – Step 1 Project Contract

## 1. Project Overview

The SC08 Predictive Maintenance System is designed to monitor machine operating conditions and identify possible equipment failures using sensor data.

The system will use Artificial Neural Networks (ANN) and Fuzzy Logic to estimate machine failure risk, assess fault severity, and help prioritize maintenance activities.

## 2. Problem Statement

Unexpected machine failures can cause production delays, equipment damage, and increased maintenance costs.

This project aims to develop a predictive maintenance solution that analyzes machine sensor readings and provides early warnings about possible failures.

## 3. Dataset Information

- Dataset: AI4I 2020 Predictive Maintenance Dataset
- Source: UCI Machine Learning Repository
- Original records: 10,000
- Target column: Machine failure
- 0 = No machine failure
- 1 = Machine failure

## 4. Sensor Inputs

The system will use the following five input features:

| Sensor Input | Unit | Description |
|---|---|---|
| Air temperature | Kelvin (K) | Temperature of surrounding air |
| Process temperature | Kelvin (K) | Temperature during machine operation |
| Rotational speed | RPM | Machine rotation speed |
| Torque | Nm | Rotational force |
| Tool wear | Minutes | Accumulated tool usage |

## 5. Expected System Outputs

The proposed system will provide:

1. Fault likelihood: Estimated probability of machine failure.
2. Fault severity: Classification of the potential fault as Low, Medium, or High.
3. Maintenance priority: Recommendation indicating the urgency of maintenance.
4. Maintenance alert: Warning when machine conditions indicate increased risk.

## 6. Initial Threshold Baseline

A simple rule-based baseline will be used before implementing the ANN and Fuzzy Logic models.

The baseline will examine sensor measurements and compare them against documented operational limits and selected starter-case thresholds.

These thresholds are initial engineering assumptions for demonstration and must not be treated as certified machine safety limits.

## 7. Starter Testing Cases

The system will be evaluated using representative scenarios:

- Normal operating conditions.
- High temperature conditions.
- High torque conditions.
- Increased tool wear.
- Combined abnormal sensor conditions.

Each case will be checked to confirm that the system produces an understandable risk assessment.

## 8. Validation Requirements

The system must:

- Accept all five required sensor inputs.
- Reject missing or invalid sensor values.
- Check sensor values against defined physical boundaries.
- Produce valid fault-risk outputs.
- Generate appropriate severity and maintenance priority classifications.
- Handle normal and abnormal testing scenarios.
- Maintain reproducible testing results.

## 9. Technology Stack

- Programming Language: Python
- Data Processing: Pandas and NumPy
- Machine Learning: Artificial Neural Networks
- Decision Support: Fuzzy Logic
- Dataset: AI4I 2020 Predictive Maintenance Dataset
- Version Control: Git and GitHub

## 10. Safety and Limitations

The system is intended as a decision-support tool for predictive maintenance.

Its predictions must not replace physical safety shutdown systems, scheduled inspections, or certified maintenance procedures.

The generated testing scenarios are intended for demonstration and robustness testing and must remain separate from the original training, validation, and testing datasets.

## 11. Expected Outcome

The expected outcome is a predictive maintenance prototype that analyzes machine sensor data, estimates possible failure risk, evaluates fault severity, and helps maintenance personnel prioritize inspections and maintenance activities.
