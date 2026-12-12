# PhishGuard AI – Application

## Overview

This folder contains the Streamlit application for **PhishGuard AI**, a machine learning-based phishing website detection and risk assessment system.

The application uses a trained Random Forest V2 model to analyse website URLs based on 15 structural features and classify them as phishing or legitimate.

## Application Features

- URL scanning and classification.
- Extraction of 15 URL structural features.
- Phishing and legitimate model scores.
- Risk-level assessment.
- Scan history management.
- Interactive analytics dashboard.
- Random Forest feature importance visualisation.
- Model information and status monitoring.

## Project Structure

```text
App/
│
├── app.py
│
├── Models/
│   ├── phishguard_random_forest_v2.pkl
│   └── feature_columns_v2.pkl
│
└── README.md
```

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Joblib

## Run the Application

Navigate to the main project directory and execute:

```bash
python -m streamlit run App/app.py
```

## Model Details

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Version | V2 |
| Features | 15 |
| Estimators | 100 |
| Maximum Depth | 20 |
| Random State | 42 |

## Important Note

The application analyses URL structure and does not visit or crawl the live website. Model scores are not verified real-world probabilities. A legitimate classification does not guarantee that a website is safe.

---

**PhishGuard AI – Intelligent Phishing Detection System**
