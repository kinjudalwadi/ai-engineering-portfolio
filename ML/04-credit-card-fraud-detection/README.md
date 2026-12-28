
# Credit Card Fraud Detection — Enterprise ML Platform

An end-to-end Machine Learning project demonstrating credit card fraud detection, model evaluation, threshold optimization, REST API development, automated testing, and Docker deployment configuration.

## Project Overview

This project evolved from an initial Logistic Regression classification experiment into an enterprise-style Financial Fraud Detection Platform.

It contains two development stages:

1. **Initial ML implementation:** Logistic Regression, exploratory data analysis, class imbalance analysis, and threshold comparison.
2. **Enterprise implementation:** Random Forest classification, FastAPI prediction services, input validation, logging, automated tests, Docker configuration, and GitHub Actions CI.

## Stage 1 — Initial Machine Learning Implementation

**Notebook:** `Credit_Card_Fraud_Detection.ipynb`

### Dataset

- Dataset: Credit Card Fraud Detection
- Original records: 284,807
- Genuine transactions: 284,315
- Fraud transactions: 492
- Features: 30
- Target: `Class`

### Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Google Colab

### Workflow

1. Data loading and exploratory data analysis
2. Missing-value and duplicate analysis
3. Class distribution analysis
4. Train-test split
5. Feature scaling for Time and Amount
6. Logistic Regression training
7. Fraud prediction and evaluation
8. Confusion matrix analysis
9. Classification threshold comparison

### Logistic Regression Results

Default threshold: 0.50

| Metric | Score |
|---|---:|
| Accuracy | 97.55% |
| Precision | 6.10% |
| Recall | 91.84% |
| F1 Score | 11.44% |
| ROC-AUC | 97.22% |

Confusion Matrix:

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 55,478 | 1,386 |
| Actual Fraud | 8 | 90 |

### Threshold Comparison

| Threshold | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| 0.30 | 2.73% | 91.84% | 5.30% |
| 0.50 | 6.10% | 91.84% | 11.44% |
| 0.70 | 12.14% | 90.82% | 21.42% |

The initial implementation demonstrated the impact of class imbalance and the trade-off between precision and recall.

## Stage 2 — Enterprise Fraud Detection Platform

### Machine Learning Model

- Algorithm: Random Forest Classifier
- Dataset: Credit Card Fraud Detection
- Classification threshold: 0.40
- Model: `models/final_fraud_detection_model.pkl`
- Configuration: `models/final_model_config.json`

The dataset was cleaned and split into training, validation, and test sets. The validation set was used for threshold selection, and the final evaluation was performed on the held-out test set.

### Final Random Forest Test Results

| Metric | Score |
|---|---:|
| Precision | 0.9577 |
| Recall | 0.7158 |
| F1 Score | 0.8193 |
| ROC-AUC | 0.9297 |
| PR-AUC | 0.8029 |

Confusion Matrix:

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 56,648 | 3 |
| Actual Fraud | 27 | 68 |

Test set: 56,746 transactions.

The model detected 68 of 95 fraudulent transactions, with 3 false positives.

**Note:** These metrics are specific to this anonymized dataset and test split. They do not guarantee performance on real banking transactions.

## Enterprise Platform Features

- Single transaction fraud prediction
- Batch transaction prediction
- Fraud probability scoring
- Configurable classification threshold
- Input feature validation
- Invalid and non-finite input handling
- API request and prediction logging
- Automated API testing
- Docker deployment configuration
- GitHub Actions CI workflow

## API Documentation

Built using FastAPI, Pydantic, and Uvicorn.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API health check |
| POST | `/predict` | Single transaction prediction |
| POST | `/predict-batch` | Batch transaction prediction |
| GET | `/docs` | Interactive Swagger documentation |
| GET | `/redoc` | ReDoc documentation |

## Testing

Framework: Pytest

API test coverage includes:

- Health endpoint
- Genuine transaction request validation
- Fraud transaction request validation
- Batch prediction
- Missing features
- Unexpected features
- Empty batch requests

Latest test result:

- Passed: 7
- Failed: 0

## Docker Configuration

The project includes:

- `Dockerfile`
- `.dockerignore`
- `requirements.txt`

Docker image build and deployment remain pending verification in a Docker Desktop environment.

## GitHub Actions CI

Workflow location:

`.github/workflows/ci.yml`

The workflow is configured to:

1. Run on pushes to the main branch and pull requests targeting main.
2. Set up Python 3.13.
3. Install project dependencies and Pytest.
4. Execute API tests.

The workflow will execute after the project is uploaded to GitHub.

## Project Structure

```text
04-credit-card-fraud-detection/
│
├── Credit_Card_Fraud_Detection.ipynb
├── README.md
├── README_previous_backup.md
│
├── api/
│   └── app.py
│
├── models/
│   ├── final_fraud_detection_model.pkl
│   └── final_model_config.json
│
├── tests/
│   └── test_api.py
│
├── reports/
│   ├── final_evaluation_report.json
│   └── api_test_report.json
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
└── requirements.txt
```

Dataset files, generated predictions, and runtime logs are excluded from GitHub using `.gitignore`.

## Limitations

- Dataset features are anonymized.
- The model has not been validated on live banking transactions.
- False negatives remain a concern.
- No authentication or rate limiting has been implemented.
- Docker image build and cloud deployment are pending.
- Model monitoring and drift detection are future enhancements.

## Future Enhancements

- Model explainability using SHAP
- Database integration
- API authentication and rate limiting
- Model drift monitoring
- CI/CD deployment automation
- Cloud deployment
- Fraud monitoring dashboard

## Project Status

| Component | Status |
|---|---|
| Initial Logistic Regression | Complete |
| Random Forest model | Complete |
| Model evaluation | Complete |
| FastAPI | Complete |
| API testing | 7 tests passed |
| Logging | Complete |
| Docker configuration | Complete |
| Docker image build | Pending |
| GitHub Actions workflow | Created, execution pending |
| Cloud deployment | Pending |

## Author

AI Engineering Portfolio — Machine Learning Project 04
