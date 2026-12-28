
import os
import json
import joblib
import pandas as pd
import numpy as np
import logging

from typing import Dict, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

PROJECT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    PROJECT_PATH, "models", "final_fraud_detection_model.pkl"
)

CONFIG_PATH = os.path.join(
    PROJECT_PATH, "models", "final_model_config.json"
)

model = joblib.load(MODEL_PATH)

with open(CONFIG_PATH, "r") as file:
    config = json.load(file)

FEATURES = config["features"]
THRESHOLD = config["threshold"]

logging.basicConfig(
    filename=os.path.join(PROJECT_PATH, "logs", "api.log"),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("fraud_api")

app = FastAPI(
    title="Financial Fraud Detection API",
    description="Machine Learning based financial fraud prediction",
    version="1.0.0"
)


@app.middleware("http")
async def log_requests(request, call_next):
    response = await call_next(request)

    logger.info(
        "Method=%s Path=%s Status=%s",
        request.method,
        request.url.path,
        response.status_code
    )

    return response


class FraudPredictionRequest(BaseModel):
    features: Dict[str, float]


class BatchFraudPredictionRequest(BaseModel):
    transactions: List[Dict[str, float]]


def validate_transaction(features):

    expected_features = set(FEATURES)
    received_features = set(features.keys())

    missing_features = expected_features - received_features
    extra_features = received_features - expected_features

    if missing_features:
        raise ValueError(f"Missing features: {list(missing_features)}")

    if extra_features:
        raise ValueError(f"Unexpected features: {list(extra_features)}")

    transaction_df = pd.DataFrame([features], columns=FEATURES)

    if not np.isfinite(transaction_df.values).all():
        raise ValueError("Features must contain finite numeric values.")

    return transaction_df


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Financial Fraud Detection Platform",
        "model_loaded": True,
        "threshold": THRESHOLD
    }


@app.post("/predict")
def predict_fraud(request: FraudPredictionRequest):

    try:
        transaction_df = validate_transaction(request.features)

        fraud_probability = float(
            model.predict_proba(transaction_df)[0][1]
        )

        predicted_class = int(fraud_probability >= THRESHOLD)

        logger.info(
            "Prediction completed | Status=%s | Probability=%.4f",
            "FRAUD" if predicted_class == 1 else "GENUINE",
            fraud_probability
        )

        return {
            "fraud_probability": round(fraud_probability, 4),
            "predicted_class": predicted_class,
            "prediction_status": (
                "FRAUD" if predicted_class == 1 else "GENUINE"
            ),
            "threshold": THRESHOLD
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/predict-batch")
def predict_batch(request: BatchFraudPredictionRequest):

    if not request.transactions:
        raise HTTPException(
            status_code=400,
            detail="At least one transaction is required."
        )

    try:
        transaction_dfs = [
            validate_transaction(transaction)
            for transaction in request.transactions
        ]

        batch_df = pd.concat(transaction_dfs, ignore_index=True)
        probabilities = model.predict_proba(batch_df)[:, 1]

        results = []

        for probability in probabilities:
            predicted_class = int(probability >= THRESHOLD)

            results.append({
                "fraud_probability": round(float(probability), 4),
                "predicted_class": predicted_class,
                "prediction_status": (
                    "FRAUD" if predicted_class == 1 else "GENUINE"
                )
            })

        return {
            "total_transactions": len(results),
            "predicted_fraud": sum(
                result["predicted_class"] for result in results
            ),
            "results": results
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
        
