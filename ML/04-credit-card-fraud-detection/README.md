# Financial Fraud Detection Platform

An end-to-end Machine Learning-based Financial Fraud Detection Platform built using Python, Scikit-learn, FastAPI, Docker, Pytest, and GitHub Actions.

The project demonstrates two stages of development:

1. **Exploratory Machine Learning:** Credit card fraud detection using Logistic Regression.
2. **Enterprise Fraud Detection Platform:** A production-oriented fraud detection system using Random Forest, a REST API, automated testing, model configuration, logging, and CI automation.

---

## Project Overview

The platform analyzes financial transactions and predicts whether a transaction is potentially fraudulent.

It includes:

- Data preprocessing and validation
- Exploratory data analysis
- Imbalanced classification
- Logistic Regression baseline model
- Random Forest classification model
- Probability-based fraud prediction
- Validation-based threshold selection
- FastAPI REST endpoints
- Input validation using Pydantic
- Automated API tests using Pytest
- Docker configuration
- GitHub Actions CI workflow
- Model persistence and configuration

**Note:** The dataset contains anonymized PCA-transformed transaction features. This project is a portfolio demonstration and has not been validated on live banking transactions.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| API Framework | FastAPI |
| API Validation | Pydantic |
| API Server | Uvicorn |
| Testing | Pytest |
| Containerization | Docker |
| CI Automation | GitHub Actions |
| Data Visualization | Matplotlib, Seaborn |

---

## Dataset Information

The project uses a publicly available credit card fraud detection dataset.

**Dataset Source:**  
https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection

### Dataset Cleaning

| Description | Records |
|---|---:|
| Original records | 284,807 |
| Duplicate records removed | 1,081 |
| Cleaned records | 283,726 |
| Genuine transactions | 283,253 |
| Fraudulent transactions | 473 |

The cleaned dataset contains 30 input features and one target column (`Class`).

The dataset is highly imbalanced, making precision, recall, F1-score, ROC-AUC, and PR-AUC important evaluation metrics.

### Train-Test Split

The cleaned dataset was divided using stratified sampling.

| Dataset | Records | Fraud Cases |
|---|---:|---:|
| Training | 226,980 | 378 |
| Testing | 56,746 | 95 |

A separate validation split was used for model threshold selection. The test set was kept separate for final evaluation.

---

## Stage 1: Exploratory Machine Learning Implementation

The initial implementation uses Logistic Regression as a baseline fraud classification model.

**Notebook:** `Credit_Card_Fraud_Detection.ipynb`

### Logistic Regression Results

| Metric | Result |
|---|---:|
| Accuracy | 97.55% |
| Precision | 6.10% |
| Recall | 91.84% |
| F1-Score | 11.44% |
| ROC-AUC | 97.22% |

### Confusion Matrix

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 55,478 | 1,386 |
| Actual Fraud | 8 | 90 |

The baseline model demonstrates the importance of recall and precision trade-offs when working with highly imbalanced financial datasets.

---

## Stage 2: Enterprise Fraud Detection Platform

The second implementation extends the initial notebook into an API-based fraud detection platform.

### Model Development

A Random Forest classifier was trained with:

- 100 estimators
- Balanced class weights
- Random state: 42
- Parallel processing enabled

The decision threshold was selected using validation data rather than relying only on the default 0.50 threshold.

**Selected threshold: 0.40**

### Final Random Forest Test Results

| Metric | Result |
|---|---:|
| Precision | 95.77% |
| Recall | 71.58% |
| F1-Score | 81.93% |
| ROC-AUC | 92.97% |
| PR-AUC | 80.29% |

### Confusion Matrix

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 56,648 | 3 |
| Actual Fraud | 27 | 68 |

The model achieved high precision on the held-out test dataset, with a limited number of false-positive predictions.

---

## Model Artifacts

The final trained model and its configuration are stored in the `models/` directory.

| File | Description |
|---|---|
| `final_fraud_detection_model.pkl` | Trained Random Forest model |
| `final_model_config.json` | Model feature and configuration details |
| `fraud_threshold_config.json` | Selected fraud prediction threshold |

---

## REST API

The platform provides a REST API built with FastAPI.

**Application:** Financial Fraud Detection API  
**Version:** 1.0.0

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/predict` | Predict a single transaction |
| POST | `/predict-batch` | Predict multiple transactions |

### API Documentation

Once the API is running:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI schema: `http://localhost:8000/openapi.json`

### API Features

- Request validation using Pydantic
- Required feature validation
- Missing and unexpected feature detection
- Numeric and finite-value validation
- Fraud probability calculation
- Configurable decision threshold
- Single and batch transaction prediction
- Application logging

---

## Automated Testing

The API is tested using Pytest and FastAPI TestClient.

### Test Coverage

- Health endpoint
- Single transaction request validation
- Fraud prediction response validation
- Batch prediction
- Missing feature validation
- Unexpected feature validation
- Empty batch validation

### Test Results

| Description | Result |
|---|---:|
| Total tests | 7 |
| Passed | 7 |
| Failed | 0 |

The tests validate API behavior and response handling. They do not independently establish the real-world correctness of every individual transaction prediction.

Test report: `reports/api_test_report.json`

---

## Docker Configuration

Docker configuration is included to support containerized deployment.

Files:

- `Dockerfile`
- `.dockerignore`
- `requirements.txt`

### Build Docker Image

```bash
docker build -t financial-fraud-detection:1.0 .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name fraud-api financial-fraud-detection:1.0
```

**Status:** Docker image build, container execution, and API health check successfully verified.
---

## GitHub Actions – Continuous Integration

A GitHub Actions workflow is configured to automate API testing.

Workflow file:

`.github/workflows/ci.yml`

### CI Pipeline

1. Checkout repository
2. Set up Python 3.13
3. Install project dependencies
4. Install Pytest
5. Execute API tests

The workflow is configured to run on pushes and pull requests targeting the `main` branch.

**Status:** GitHub Actions CI workflow successfully completed. API tests passed, Docker image built, and container health check verified.
---

## Project Structure

```text
ML/
└── 04-credit-card-fraud-detection/
    │
    ├── Credit_Card_Fraud_Detection.ipynb
    ├── README.md
    ├── requirements.txt
    ├── Dockerfile
    ├── .dockerignore
    ├── .gitignore
    │
    ├── api/
    │   └── app.py
    │
    ├── models/
    │   ├── final_fraud_detection_model.pkl
    │   ├── final_model_config.json
    │   └── fraud_threshold_config.json
    │
    ├── reports/
    │   ├── final_evaluation_report.json
    │   ├── random_forest_threshold_results.csv
    │   └── api_test_report.json
    │
    ├── tests/
    │   └── test_api.py
    │
    └── .github/
        └── workflows/
            └── ci.yml
```

**Note:** Raw datasets, generated prediction outputs, application logs, and backup README files are excluded from the GitHub project upload.

---

## Key Learning Outcomes

- Handling highly imbalanced classification datasets
- Data cleaning and preprocessing
- Logistic Regression and Random Forest
- Model evaluation and threshold optimization
- Precision-recall trade-off analysis
- Model serialization and configuration management
- Building REST APIs with FastAPI
- Request validation using Pydantic
- Automated API testing using Pytest
- Docker-based deployment preparation
- CI pipeline configuration using GitHub Actions
- Organizing an end-to-end ML project

---

## Future Improvements

- Docker image build and deployment verification
- Cloud deployment
- Database integration for prediction history
- Model monitoring and drift detection
- Authentication and API security
- Structured prediction audit logs
- Automated model retraining pipeline

---

## Author

**AI Engineering Portfolio Project**

Developed as an end-to-end Machine Learning and API engineering portfolio project.

**Project:** Financial Fraud Detection Platform  
**Category:** Machine Learning / Backend API / MLOps Foundations  
**Version:** 1.0.0
