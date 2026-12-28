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

The model demonstrates strong precision on this test split while retaining scope for improving fraud recall.

**Important:** These results apply only to this anonymized dataset and specific test split. They do not guarantee performance on real-world banking transactions.

---

## Enterprise Platform Features

- Single transaction fraud prediction
- Batch transaction fraud prediction
- Fraud probability scoring
- Configurable classification threshold
- Input feature validation
- Missing and unexpected feature detection
- NaN and infinite value validation
- API request and prediction logging
- Automated API testing using Pytest
- Docker deployment configuration
- GitHub Actions CI workflow

## API Documentation

The REST API is developed using FastAPI, Pydantic, and Uvicorn.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API health check |
| POST | `/predict` | Predict fraud for a single transaction |
| POST | `/predict-batch` | Predict fraud for multiple transactions |
| GET | `/docs` | Interactive Swagger documentation |
| GET | `/redoc` | ReDoc API documentation |

### API Capabilities

- Accepts transaction features as JSON.
- Validates required feature names and numeric values.
- Calculates fraud probability using the trained model.
- Applies the configured classification threshold.
- Returns prediction results and fraud status.
- Handles invalid input with appropriate HTTP errors.

## Automated Testing

**Testing framework:** Pytest

The API test suite covers:

1. Health endpoint response
2. Single transaction request validation
3. Fraud prediction response validation
4. Batch prediction
5. Missing feature validation
6. Unexpected feature validation
7. Empty batch request validation

### Latest Test Results

| Result | Count |
|---|---:|
| Passed | 7 |
| Failed | 0 |
| Total | 7 |

The API test report is available at:

`reports/api_test_report.json`

## Logging

The API includes application logging for monitoring incoming requests and prediction activity.

Log directory:

`logs/`

Runtime logs are excluded from GitHub to avoid committing generated log files.

## Docker Configuration

The project includes the following Docker-related files:

- `Dockerfile`
- `.dockerignore`
- `requirements.txt`

The Dockerfile defines the application environment, installs dependencies, copies the API and final model artifacts, and starts the FastAPI service using Uvicorn.

**Current status:** Docker configuration created. Docker image build and container execution are pending verification in a Docker Desktop environment.

## GitHub Actions CI

Workflow file:

`.github/workflows/ci.yml`

The CI workflow is configured to run on:

- Pushes to the `main` branch
- Pull requests targeting the `main` branch

### CI Pipeline Steps

1. Checkout repository
2. Set up Python 3.13
3. Install project dependencies
4. Install Pytest
5. Execute API tests

**Current status:** Workflow file created and uploaded. Successful GitHub Actions execution is pending verification.

## Project Structure

```text
04-credit-card-fraud-detection/
│
├── Credit_Card_Fraud_Detection.ipynb
├── README.md
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
│
├── api/
│   └── app.py
│
├── models/
│   ├── fraud_threshold_config.json
│   ├── final_fraud_detection_model.pkl
│   └── final_model_config.json
│
├── reports/
│   ├── random_forest_threshold_results.csv
│   ├── final_evaluation_report.json
│   └── api_test_report.json
│
├── tests/
│   └── test_api.py
│
└── .github/
    └── workflows/
        └── ci.yml
```

### Data and Generated Files

The project also maintains the following directories in the development environment:

- `data/raw/` — original dataset
- `data/processed/` — cleaned dataset
- `outputs/` — generated fraud predictions
- `logs/` — runtime application logs

Large datasets, generated outputs, intermediate model artifacts, and runtime logs are excluded from GitHub using `.gitignore`.

## Limitations

- Dataset features are anonymized and do not represent actual customer information.
- The model has not been validated on live banking transactions.
- Fraud recall can be improved further.
- False negatives remain a significant consideration.
- API authentication and rate limiting are not implemented.
- Docker image build and cloud deployment are pending.
- Model explainability and drift monitoring are not yet implemented.

## Future Enhancements

- Model explainability using SHAP
- Database integration for transaction records
- API authentication and rate limiting
- Model drift detection and monitoring
- Fraud monitoring dashboard
- CI/CD deployment automation
- Cloud deployment
- Improved fraud recall through further model experimentation

## Project Status

| Component | Status |
|---|---|
| Initial Logistic Regression implementation | Complete |
| Dataset cleaning and preparation | Complete |
| Random Forest model training | Complete |
| Validation-based threshold optimization | Complete |
| Final model evaluation | Complete |
| FastAPI development | Complete |
| Input validation | Complete |
| Application logging | Complete |
| API automated tests | 7 passed |
| Docker configuration | Complete |
| Docker image build | Pending |
| GitHub Actions workflow | Created |
| GitHub Actions execution | Pending verification |
| Cloud deployment | Pending |

## Author

AI Engineering Portfolio — Machine Learning Project 04

**Project:** Credit Card Fraud Detection — Enterprise ML Platform
