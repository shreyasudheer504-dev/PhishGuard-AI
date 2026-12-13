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

# PHISHGUARD AI – APPLICATION SCREENSHOTS

This document provides a detailed visual explanation of the PhishGuard AI application, its different modules, machine learning workflow, URL classification process, analytics, and model information.

Each screenshot represents a specific part of the application and demonstrates how the system works.

---

## 1. Overview Dashboard

![Overview Dashboard](assets/e1.jpeg)

The Overview Dashboard is the main interface of PhishGuard AI. It provides a centralized view of URL analysis activities, phishing detections, legitimate classifications, and model monitoring information.

### Key Components

- **URL Analysis Pipeline:** Illustrates the complete machine learning workflow, from input URLs to feature extraction, Random Forest classification, and final prediction.
- **Recent Phishing Detections:** Displays recently identified phishing URLs.
- **Legitimate URL Rate:** Presents a visual trend of legitimate classifications.
- **User Activity Monitoring:** Displays the total number of scanned URLs, phishing detections, legitimate classifications, and recent activity.

### URL Analysis Pipeline

The pipeline visually represents the following stages:

1. Website URLs are provided as input.
2. The Feature Extractor processes each URL and extracts 15 structural features.
3. The extracted features are passed to the trained Random Forest V2 model.
4. The model classifies the URL as either phishing or legitimate.

The pipeline provides a visual understanding of how URL data moves through the detection system.

---

## 2. Security Monitoring and Threat Intelligence

![Security Monitoring](assets/e2.jpeg)

This screenshot presents additional security monitoring information available on the Overview Dashboard.

### Key Components

**Alert Overview**

Displays the distribution of detected phishing threats based on the application's risk classification.

**Threat Intelligence**

Provides information about:
- Phishing classifications.
- Suspicious URL patterns.
- IP-based domains.
- Obfuscated URLs.

**Model and Asset Health**

Displays the model's loading status and the number of available input features.

**Feature Importance**

Shows the most influential features used by the trained Random Forest model.

The feature importance visualization helps understand which URL characteristics contribute most to the model's classification decisions.

---

## 3. URL Scanner

![URL Scanner](assets/e3.jpeg)

The URL Scanner is the primary functionality of PhishGuard AI. It allows users to enter a website URL and analyse its structural characteristics using the trained Random Forest V2 model.

### URL Input

Users can enter a website URL into the input field and select the **Analyze Website** button to start the scanning process.

### Classification Result

After analysis, the application displays the predicted classification:

- Phishing Detected
- Legitimate

The result section also displays the scanned URL, classification status, and associated risk category.

### Model Scores

The application displays the model's phishing and legitimate class scores as percentages.

These values represent the model's output scores and should not be interpreted as verified real-world probabilities.

### Extracted URL Features

The application displays all 15 extracted structural features:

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

### Scan Pipeline

The scan pipeline visually explains the processing stages:

1. URL parsing.
2. Feature extraction.
3. Random Forest V2 scoring.
4. Final classification.

---

## 4. Scan History

![Scan History](assets/e4.jpeg)

The Scan History module maintains a record of URLs analysed during the current application session.

It allows users to review previous scanning results without having to analyse the same URLs again.

### Information Displayed

- Website URL
- Classification
- Phishing Score
- Legitimate Score
- Risk Category
- Scanned Date and Time

The table displays the most recent scanning records and provides a quick overview of previous detection activities.

### Scan Summary

The module also displays the total number of scans, phishing detections, and legitimate classifications.

A CSV download option is available to export the scan history for further analysis and record keeping.

---

## 5. Exported Scan History

![Exported Scan History](assets/e5.jpeg)

This screenshot demonstrates the exported scan history in tabular format.

The downloaded CSV file contains the results generated during URL scanning.

### Dataset Information

The exported file includes:

- Website URL
- Classification
- Phishing Score
- Legitimate Score
- Scanned At

The CSV format makes it easier to store, review, and analyse scanning results outside the application.

It also provides a convenient way to maintain records of previously analysed URLs.

---

## 6. Analytics Dashboard – Classification Distribution

![Analytics Dashboard](assets/e6.jpeg)

The Analytics module provides a statistical overview of the URL scanning activities performed during the current session.

### Session Summary

The summary section displays:

- Total Scans
- Phishing URLs
- Legitimate URLs
- Average Model Score

The average model score represents the average of the highest predicted class scores across scanned URLs. It is not the model's accuracy.

### Classification Distribution

A doughnut chart represents the distribution of phishing and legitimate classifications.

### Phishing Model Scores

A bar chart displays the phishing class scores for individual scans.

This helps users compare model outputs across multiple URLs and understand the classification pattern.

---

## 7. Analytics Dashboard – Risk Distribution and URL Insights

![Risk Distribution and URL Insights](assets/e7.jpeg)

This screenshot presents additional analytical information generated from the scanned URLs.

### Risk Tier Distribution

The application groups scan results into four risk categories:

- Critical Risk
- High Risk
- Medium Risk
- Low Risk

The risk categories are based on the model's phishing score and the application's classification rules.

### Security Score Trend

A line chart displays the legitimate class scores across the scanned URLs.

This provides a visual comparison of model outputs throughout the scanning session.

### URL Security Insights

The application also calculates and displays:

- HTTPS URLs
- IP-Based Domains
- Obfuscated URLs
- Average URL Length

These insights help users understand the structural characteristics of the URLs analysed by the system.

---

## 8. Model Information

![Model Information](assets/e8.jpeg)

The Model Information module provides technical details about the machine learning model used in PhishGuard AI.

### Model Overview

The application displays the following model configuration:

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Version | V2 |
| Number of Features | 15 |
| Estimators | 100 |
| Maximum Depth | 20 |
| Random State | 42 |

### Model Status

The module displays whether the trained model and feature-column files have been loaded successfully.

It also displays the number of available feature columns.

### Input Features

All 15 input features used by the trained model are listed in the application.

This provides transparency regarding the structural information supplied to the classification model.

---

## 9. Random Forest Feature Importance

![Feature Importance](assets/e9.jpeg)

This section visualizes the feature importance values obtained from the trained Random Forest V2 model.

Feature importance indicates the relative contribution of each input feature to the model's decision-making process.

### Important Features

The leading features displayed include:

- IsHTTPS
- PathLength
- PathSpecialCharCount
- DomainLength
- NoOfSubDomain
- PathDirectoryCount

The visualization displays the importance percentage of each feature using horizontal progress bars.

This helps users understand which URL characteristics have the greatest influence on the trained model.

---

## 10. Application Settings

![Settings](assets/e10.jpeg)

The Settings module provides information about the current application session and the PhishGuard AI system.

### Session Data

Displays the number of URLs stored in the current session.

The application stores scan history in Streamlit session memory. The history is cleared when the session resets.

### Clear Session Scan History

The application provides an option to clear the stored scan history.

### About PhishGuard AI

This section provides a brief description of the application and its machine learning functionality.

It also includes an important limitation notice explaining that the model's scores are not verified real-world probabilities and that the application should not be used as the only basis for deciding whether a website is safe.

---

## Conclusion

The screenshots demonstrate the complete interface and functionality of PhishGuard AI, including URL scanning, structural feature extraction, machine learning classification, scan history, analytics, model information, and application settings.

Together, these modules provide an interactive demonstration of a machine learning-based phishing URL detection system built using Python, Streamlit, and a trained Random Forest V2 classifier.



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

## Group Members

**1. Shreya Sudheer U**

**2. Malavika P Raju**

**3. Lakshmi Priya P V**

Computer Science and Engineering

APJ Abdul Kalam Technological University (KTU)

MES College of Engineering

Computer Science Engineering Student

- GitHub: https://github.com/shreyasudheer504-dev
- LinkedIn: https://linkedin.com/in/shreya-sudheer-7641b9345

---

*PhishGuard AI – Intelligent Phishing Detection System*
