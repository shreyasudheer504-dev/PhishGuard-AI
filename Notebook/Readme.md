# PHISHGUARD AI – MACHINE LEARNING NOTEBOOK

## 1. Notebook Overview

This notebook documents the complete machine learning development process of **PhishGuard AI – Machine Learning-Based Phishing Website Detection and Risk Assessment System**.

It explores URL-based phishing detection through data analysis, URL feature extraction, feature engineering, domain-separated model evaluation, and Random Forest classification.

The notebook uses the PhiUSIIL Phishing URL Dataset and develops a URL-focused machine learning model capable of classifying URLs as phishing or legitimate.

**Notebook:** `Copy of PhishGuard_AI.ipynb`

**Environment:** Google Colab

**Programming Language:** Python

---

## 2. Objectives

The main objectives of this notebook are:

- Explore and understand the PhiUSIIL phishing dataset.
- Perform exploratory data analysis.
- Investigate URL and domain characteristics.
- Identify relevant URL-based features.
- Develop custom URL feature extraction functions.
- Prepare a machine learning dataset.
- Investigate duplicate URLs and data quality.
- Evaluate models using domain-separated train-test splitting.
- Train and compare Random Forest models.
- Analyse feature importance and model behaviour.
- Save the final trained model and feature-column information.

---

## 3. Dataset Information

**Dataset:** PhiUSIIL Phishing URL Dataset

**Source:** UCI Machine Learning Repository

https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

| Description | Value |
|---|---:|
| Total Records | 235,795 |
| Total Columns | 56 |
| Missing Values | 0 |
| Duplicate Rows | 0 |
| Phishing Records | 100,945 |
| Legitimate Records | 134,850 |

### Target Variable

| Label | Classification |
|---|---|
| 0 | Phishing |
| 1 | Legitimate |

---

## 4. Notebook Workflow

The notebook follows a structured machine learning development workflow.

### Stage 1 – Environment Setup

- Connect Google Drive to Google Colab.
- Create project directories.
- Configure dataset, model, notebook, visualization, and documentation folders.
- Load the original dataset using Pandas.

### Stage 2 – Dataset Exploration

- Examine dataset dimensions.
- Inspect column names and data types.
- Check missing values.
- Identify duplicate records.
- Analyse the target variable distribution.
- Generate statistical summaries.
- Explore numerical feature correlations.

### Stage 3 – URL Feature Investigation

The notebook investigates URL-related characteristics, including:

- URL length.
- Domain length.
- IP-based domains.
- Top-level domain length.
- Number of subdomains.
- URL obfuscation.
- Character distribution.
- Special characters.
- HTTPS usage.

Initial experiments also explore a 20-feature URL-only candidate feature set.

### Stage 4 – URL Validation and Feature Engineering

Custom Python functions are developed to extract features directly from submitted URLs.

The notebook investigates:

- URL formatting and consistency.
- URL length differences.
- Domain length validation.
- IP address detection.
- TLD length calculation.
- Obfuscated character detection.
- Letter and digit distribution.
- Special character extraction.

Libraries used include:

- `re`
- `ipaddress`
- `urllib.parse`
- `string`

### Stage 5 – Feature Extraction

A custom URL feature extraction pipeline is developed to convert raw URLs into numerical representations.

The extracted features describe:

- Domain characteristics.
- Path characteristics.
- Query parameters.
- URL obfuscation.
- Security-related indicators.

The extracted features are combined with the original classification labels to create the PhishGuard AI modelling dataset.

### Stage 6 – Duplicate URL Analysis

The notebook investigates duplicate URLs before model development.

The analysis identifies:

- 850 duplicate records.
- 425 unique duplicated URLs.
- No conflicting labels among duplicated URLs.

After removing duplicate URLs, the modelling dataset contains:

| Description | Records |
|---|---:|
| Original Records | 235,795 |
| Records After Duplicate Removal | 235,370 |
| Remaining Duplicate URLs | 0 |

### Stage 7 – Model Development

Different Random Forest experiments are performed to evaluate URL-based phishing detection.

The notebook investigates:

- Initial URL-based candidate features.
- Custom feature extraction.
- Random Forest classification.
- Domain-separated model evaluation.
- Model comparison with and without selected feature groups.

### Stage 8 – Domain-Separated Evaluation

The final V2 experiment uses `GroupShuffleSplit` to separate training and testing data by hostname.

This prevents hostnames from appearing in both training and testing sets.

| Dataset Split | Records |
|---|---:|
| Training | 187,856 |
| Testing | 47,514 |

- Training hostnames: 176,061
- Testing hostnames: 44,016
- Hostname overlap: 0

### Stage 9 – Feature Importance Analysis

The notebook examines the contribution of different URL feature groups.

| Feature Group | Importance |
|---|---:|
| Domain | 7.54% |
| Path | 45.95% |
| Query | 0.85% |
| Security | 45.66% |

This analysis highlights the contribution of path-related and security-related characteristics to the trained model.

### Stage 10 – Model Ablation Experiments

Additional experiments investigate how removing selected feature groups affects model performance.

The notebook compares:

1. Random Forest V2 with all selected features.
2. Random Forest without path-related features.
3. Random Forest without path and query-related features.

These experiments help evaluate the contribution of different URL components to phishing classification.

### Stage 11 – Model Saving

The final V2 Random Forest model and its feature-column order are saved using Joblib.

Files generated:

- `phishguard_random_forest_v2.pkl`
- `feature_columns_v2.pkl`

These files are used by the PhishGuard AI Streamlit application.

---

## 5. Final Model Configuration

The final Random Forest V2 model uses the following configuration:

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of Estimators | 100 |
| Maximum Depth | 20 |
| Random State | 42 |
| Parallel Processing | `n_jobs=-1` |
| Input Features | 15 |
| Evaluation Method | Domain-separated split |

### Model Performance

The notebook reports the following results for Random Forest V2:

<|OPENAI|...|OPENAI|>

| Metric | Result |
|---|---:|
| Accuracy | 99.54% |
| Phishing Precision | 99.84% |
| Phishing Recall | 99.09% |

**Confusion Matrix:**

```text
[[20305   187]
 [   32 26990]]
```

The matrix uses the class order `[Phishing, Legitimate]`.

These are experimental results on the notebook's held-out dataset. They do not guarantee equivalent performance on new real-world websites.

---

## 6. Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Colab | Notebook execution environment |
| Google Drive | Dataset and model storage |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning and evaluation |
| Joblib | Model serialization |
| Regular Expressions | URL pattern analysis |

---

## 7. Generated Model Files

The notebook saves the final trained model in the `Models/` directory.

```text
Models/
│
├── phishguard_random_forest_v2.pkl
└── feature_columns_v2.pkl
```

**phishguard_random_forest_v2.pkl**

Contains the trained Random Forest V2 classifier.

**feature_columns_v2.pkl**

Contains the ordered list of input feature names required by the model.

Both files are required for consistent model loading and prediction.

---

## 8. How to Run the Notebook

1. Open Google Colab.
2. Upload `Copy of PhishGuard_AI.ipynb`.
3. Connect your Google Drive.
4. Ensure the original dataset is available in the expected project directory.
5. Execute the notebook cells in sequence.
6. Review the data analysis and feature extraction results.
7. Execute the model training and evaluation sections.
8. Verify that the final V2 model files are saved successfully.

**Note:** The notebook uses Google Drive paths beginning with:

`/content/drive/MyDrive/PhishGuard_AI/`

If your folder location differs, update the paths before execution.

---

## 9. Important Notes and Limitations

- The notebook contains exploratory experiments and multiple versions of feature extraction.
- The final deployed application uses the 15-feature Random Forest V2 model.
- Feature extraction and feature ordering must remain consistent between training and deployment.
- The notebook investigates URL structure rather than visiting or crawling live websites.
- Dataset evaluation results should not be interpreted as guaranteed real-world detection accuracy.
- The notebook's exported processed feature dataset and the later duplicate-filtered modelling dataset are separate stages of the workflow.

---

## 10. Project Structure

```text
PhishGuard-AI/
│
├── App/
│   ├── app.py
│   ├── requirements.txt
│   └── Models/
│
├── Dataset/
│   └── PhishGuard_Processed_Dataset.csv
│
├── Datasets/
│   └── PhiUSIIL_Phishing_Dataset.csv
│
├── Models/
│   ├── phishguard_random_forest_v2.pkl
│   └── feature_columns_v2.pkl
│
├── Notebooks/
│   ├── Copy of PhishGuard_AI.ipynb
│   └── README.md
│
├── assets/
│
└── README.md
```

---

## 11. Project Information

**Project Name:** PhishGuard AI

**Project Title:** Machine Learning-Based Phishing Website Detection and Risk Assessment System

**Model:** Random Forest V2

**Application:** Streamlit

**Primary Objective:** Analyse URL characteristics and classify potentially phishing and legitimate URLs using machine learning.
