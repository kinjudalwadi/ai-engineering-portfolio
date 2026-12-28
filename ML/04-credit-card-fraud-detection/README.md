# Credit Card Fraud Detection — Enterprise ML Platform

An end-to-end Machine Learning platform for detecting potentially fraudulent credit card transactions. This project demonstrates the evolution from an initial Logistic Regression experiment to an enterprise-style Random Forest fraud detection system with REST API, automated testing, logging, Docker configuration, and CI workflow.

## Project Overview

This project has two development stages:

1. **Stage 1 — Initial Machine Learning Implementation:** Exploratory data analysis, class imbalance analysis, Logistic Regression, and classification threshold comparison.
2. **Stage 2 — Enterprise Fraud Detection Platform:** Random Forest model, validation-based threshold optimization, FastAPI prediction services, input validation, logging, automated testing, Docker configuration, and GitHub Actions CI.

## Stage 1 — Initial Machine Learning Implementation

**Notebook:** `Credit_Card_Fraud_Detection.ipynb`

### Dataset

- Dataset: Credit Card Fraud Detection
- Original records: 284,807
- Genuine transactions: 284,315
- Fraud transactions: 492
- Features: 30
- Target column: `Class`

### Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Google Colab

### Workflow

1. Dataset loading and exploratory data analysis
2. Missing-value and duplicate analysis
3. Class distribution analysis
4. Stratified train-test split
5. Feature scaling for Time and Amount
6. Logistic Regression model training
7. Fraud prediction and evaluation
8. Confusion matrix analysis
9. Classification threshold comparison

### Logistic Regression Results

Default classification threshold: `0.50`

| Metric | Score |
|---|---:|
| Accuracy | 97.55% |
| Precision | 6.10% |
| Recall | 91.84% |
| F1 Score | 11.44% |
| ROC-AUC | 97.22% |

**Confusion Matrix**

| Actual Class | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Genuine | 55,478 | 1,386 |
| Fraud | 8 | 90 |

### Classification Threshold Comparison

| Threshold | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| 0.30 | 2.73% | 91.84% | 5.30% |
| 0.50 | 6.10% | 91.84% | 11.44% |
| 0.70 | 12.14% | 90.82% | 21.42% |

The initial implementation demonstrates how class imbalance affects classification performance and why precision, recall, and threshold selection are important in fraud detection.

---

## Stage 2 — Enterprise Financial Fraud Detection Platform

### Project Objective

Build an end-to-end fraud detection platform that combines a trained Machine Learning model with a REST API, transaction validation, prediction logging, automated tests, and deployment configuration.

### Dataset Preparation

- Original dataset: 284,807 transactions
- Duplicate records removed: 1,081
- Cleaned dataset: 283,726 transactions
- Genuine transactions: 283,253
- Fraud transactions: 473
- Training set: 226,980 transactions
- Test set: 56,746 transactions

The data was split using stratified sampling. A separate validation set was used for threshold selection, while the final test set was kept separate for final evaluation.

### Machine Learning Model

- Algorithm: Random Forest Classifier
- Class imbalance handling: `class_weight="balanced"`
- Number of estimators: 100
- Classification threshold: 0.40
- Random state: 42

**Final model:** `models/final_fraud_detection_model.pkl`

**Model configuration:** `models/final_model_config.json`

**Threshold configuration:** `models/fraud_threshold_config.json`

The classification threshold was selected using validation data and the final model was evaluated on the held-out test set.

### Final Random Forest Test Results

| Metric | Score |
|---|---:|
| Precision | 0.9577 |
| Recall | 0.7158 |
| F1 Score | 0.8193 |
| ROC-AUC | 0.9297 |
| PR-AUC | 0.8029 |

**Confusion Matrix**

| Actual Class | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Genuine | 56,648 | 3 |
| Fraud | 27 | 68 |

**Test set summary:**

- Total transactions: 56,746
- Actual fraudulent transactions: 95
- Fraudulent transactions detected: 68
- False negatives: 27
- False positives: 3

The model demonstrates strong precision on this test split while retaining scope for improving fraud
