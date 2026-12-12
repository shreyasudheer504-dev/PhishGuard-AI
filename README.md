# PhishGuard-AI

### Machine Learning-Based Phishing Website Detection and Risk Assessment System

PhishGuard AI is a machine learning-based web application designed to identify potentially malicious and legitimate website URLs through structural URL analysis.

The system uses a trained **Random Forest V2 classification model** to analyse URL characteristics, extract 15 structural features, and classify URLs into phishing or legitimate categories. It provides an interactive cybersecurity dashboard built using Python and Streamlit.

## Key Features

- **URL Scanner:** Analyse website URLs and receive a classification result.
- **Machine Learning Detection:** Uses a trained Random Forest V2 model.
- **Feature Extraction:** Extracts 15 structural URL features.
- **Risk Assessment:** Displays phishing and legitimate model scores.
- **Scan History:** Maintains records of URLs analysed during the current session.
- **Analytics Dashboard:** Visualises classification distribution, model scores, and URL security insights.
- **Feature Importance:** Displays the contribution of input features to the trained Random Forest model.
- **Model Information:** Provides details about the model configuration and loaded feature columns.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Algorithm | Random Forest Classifier |
| Web Framework | Streamlit |
| Data Processing | Pandas |
| Model Persistence | Joblib |
| Visualisation | Streamlit Charts |
| Development Environment | Visual Studio Code |

## Machine Learning Model

**Algorithm:** Random Forest Classifier  
**Version:** V2  
**Number of Features:** 15  
**Estimators:** 100  
**Maximum Depth:** 20  
**Random State:** 42

### Input Features

1. DomainLength
2. IsDomainIP
3. TLDLength
4. NoOfSubDomain
5. PathLength
6. PathDirectoryCount
7. PathDigitCount
8. PathSpecialCharCount
9. QueryLength
10. QueryParameterCount
11. QueryDigitCount
12. QuerySpecialCharCount
13. HasObfuscation
14. NoOfObfuscatedChar
15. IsHTTPS

## Application Screenshots

### 1. Overview Dashboard

Displays the URL analysis pipeline, recent phishing detections, security statistics, and model insights.



### 2. URL Scanner

Allows users to enter a website URL and view its classification, model scores, extracted features, and scan pipeline.



### 3. Scan History

Displays previously analysed URLs, classification results, phishing scores, legitimate scores, risk levels, and scan timestamps.



### 4. Analytics Dashboard

Provides visual insights into classification distribution, phishing model scores, risk levels, and URL security characteristics.



### 5. Model Information

Displays the Random Forest V2 configuration, model loading status, input features, and feature importance.



### 6. Settings

Provides session history management and application information.



## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/PhishGuard-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd PhishGuard-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run App/app.py
```

## Requirements

```text
streamlit
pandas
scikit-learn
joblib
```

## How It Works

1. The user enters a website URL.
2. The application validates and parses the URL.
3. The feature extraction module generates 15 structural features.
4. The extracted features are arranged in the expected model input order.
5. The trained Random Forest V2 model predicts the URL classification.
6. The application displays the classification, model scores, and extracted features.
7. The scan is added to the current session's scan history and analytics.

## Important Limitations

- The application analyses URL structure; it does not visit or crawl the live website.
- Model scores are classification outputs and should not be interpreted as verified real-world probabilities.
- A legitimate classification does not guarantee that a website is safe.
- Scan history is maintained in Streamlit session memory and is cleared when the session resets.

## Future Improvements

- Real-time URL reputation checking through external threat intelligence services.
- Persistent database storage for scan history.
- Improved model generalisation using additional datasets.
- Deployment with cloud hosting.
- Enhanced URL analysis and explainable AI features.

## Author

**Shreya Sudheer U**

Computer Science Engineering Student

- GitHub: https://github.com/shreyasudheer504-dev
- LinkedIn: https://linkedin.com/in/shreya-sudheer-7641b9345

---

*PhishGuard AI – Intelligent Phishing Detection System*
