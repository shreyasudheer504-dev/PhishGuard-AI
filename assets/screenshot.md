# PHISHGUARD AI
### Intelligent Phishing Detection System

PhishGuard AI is a machine learning-based web application designed to detect potentially phishing and legitimate website URLs using a **Random Forest V2 classification model**.

The application extracts 15 structural URL features and analyses them to classify URLs, assess potential risks, and display results through an interactive Streamlit dashboard.

## Features

- URL scanning and phishing detection
- Random Forest V2 machine learning model
- Extraction of 15 URL features
- Phishing and legitimate classification scores
- Risk assessment
- Scan history management
- Interactive analytics dashboard
- Model information and feature importance

## Technology Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- Joblib
- Random Forest Classifier

## Application Screenshots

Screenshots of the application are included in this repository to demonstrate its interface and functionality.

## Run Locally

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run App/app.py
```

## Model Details

- Algorithm: Random Forest Classifier
- Version: V2
- Estimators: 100
- Maximum Depth: 20
- Input Features: 15

## Important Note

This is an experimental machine learning prototype. It analyses URL structure without visiting the live website. Model scores are not verified real-world probabilities and should not be treated as a guarantee of website safety.

## Author

**Shreya Sudheer U**

GitHub: [shreyasudheer504-dev](https://github.com/shreyasudheer504-dev)

LinkedIn: [Shreya Sudheer U](https://linkedin.com/in/shreya-sudheer-7641b9345)
