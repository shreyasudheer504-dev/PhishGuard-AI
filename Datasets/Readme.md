# DATASET DOCUMENTATION – PHISHGUARD AI

## 1. Overview

PhishGuard AI uses the **PhiUSIIL Phishing URL Dataset** to develop a machine learning-based phishing website detection and risk assessment system.

The project contains two dataset files:

1. `PhiUSIIL_Phishing_Dataset.csv` – Original dataset.
2. `PhishGuard_Processed_Dataset.csv` – Feature-selected dataset prepared for machine learning.

The datasets contain URL characteristics, domain information, website attributes, and classification labels used to distinguish phishing websites from legitimate websites.

---

## 2. Dataset Files

| Dataset | Records | Columns | File Size |
|---|---:|---:|---:|
| Original Dataset | 235,795 | 56 | 54.22 MB |
| Processed Dataset | 235,795 | 19 | 17.49 MB |

### 2.1 Original Dataset

**File:** `PhiUSIIL_Phishing_Dataset.csv`

The original dataset contains 235,795 records and 56 columns.

It includes URL-based characteristics, domain information, URL obfuscation indicators, website content attributes, and other features relevant to phishing detection.

**Major feature categories:**

- URL characteristics
- Domain characteristics
- URL similarity and character distribution
- URL obfuscation indicators
- HTTPS information
- Website title and content attributes
- Website security-related attributes
- External and internal reference information
- Classification label

**Examples of important attributes:**

| Attribute | Description |
|---|---|
| `URL` | Website URL |
| `URLLength` | Length of the URL |
| `Domain` | Extracted domain name |
| `DomainLength` | Length of the domain |
| `IsDomainIP` | Indicates whether the domain is an IP address |
| `TLD` | Top-level domain |
| `TLDLength` | Length of the top-level domain |
| `NoOfSubDomain` | Number of subdomains |
| `HasObfuscation` | Indicates URL obfuscation |
| `NoOfObfuscatedChar` | Number of obfuscated characters |
| `IsHTTPS` | Indicates whether HTTPS is used |
| `HasFavicon` | Indicates favicon availability |
| `HasPasswordField` | Indicates the presence of a password field |
| `NoOfExternalRef` | Number of external references |
| `label` | Target classification variable |

The original dataset contains additional attributes describing URL structure and website characteristics.

**Data quality summary:**
- Total records: 235,795
- Total columns: 56
- Missing values: 0
- Duplicate rows: 0

---

### 2.2 Processed Dataset

**File:** `PhishGuard_Processed_Dataset.csv`

The processed dataset contains 235,795 records and 19 columns.

It contains 18 selected URL-related input features and one target variable.

**Selected input features:**

| No. | Feature Name | Description |
|---:|---|---|
| 1 | `URLLength` | Length of the URL |
| 2 | `DomainLength` | Length of the domain |
| 3 | `IsDomainIP` | Indicates whether the domain is an IP address |
| 4 | `TLDLength` | Length of the top-level domain |
| 5 | `NoOfSubDomain` | Number of subdomains |
| 6 | `HasObfuscation` | Indicates URL obfuscation |
| 7 | `NoOfObfuscatedChar` | Number of obfuscated characters |
| 8 | `ObfuscationRatio` | Ratio
