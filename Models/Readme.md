# PhishGuard AI – Trained Models

## Overview

This folder contains the trained machine learning model and feature-column information used by the PhishGuard AI application.

## Model Files

| File | Description |
|---|---|
| `phishguard_random_forest_v2.pkl` | Trained Random Forest V2 classification model. |
| `feature_columns_v2.pkl` | Stores the feature-column information required for model input. |

## Model Configuration

- **Algorithm:** Random Forest Classifier
- **Version:** V2
- **Estimators:** 100
- **Maximum Depth:** 20
- **Random State:** 42
- **Input Features:** 15

## Usage

The application loads these files using Joblib during initialization.

The extracted URL features are arranged according to the expected feature-column order before being passed to the trained model for prediction.

## Important Note

These files are required for the PhishGuard AI application to perform URL classification. Keep their filenames and loading paths consistent with `app.py`.

---

**PhishGuard AI – Intelligent Phishing Detection System**
