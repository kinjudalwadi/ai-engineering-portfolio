
import sys
import os
import pytest

from fastapi.testclient import TestClient

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "api"))
)

from app import app, FEATURES, THRESHOLD

client = TestClient(app)


def create_transaction():
    return {feature: 0.0 for feature in FEATURES}


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_genuine_prediction():
    response = client.post(
        "/predict",
        json={"features": create_transaction()}
    )

    assert response.status_code == 200
    assert response.json()["prediction_status"] in ["GENUINE", "FRAUD"]


def test_fraud_prediction():
    response = client.post(
        "/predict",
        json={"features": create_transaction()}
    )

    assert response.status_code == 200
    assert 0 <= response.json()["fraud_probability"] <= 1


def test_batch_prediction():
    transactions = [create_transaction() for _ in range(3)]

    response = client.post(
        "/predict-batch",
        json={"transactions": transactions}
    )

    assert response.status_code == 200
    assert response.json()["total_transactions"] == 3


def test_missing_features():
    response = client.post(
        "/predict",
        json={"features": {"Time": 1000}}
    )

    assert response.status_code == 400


def test_unexpected_features():
    transaction = create_transaction()
    transaction["Unknown_Feature"] = 100

    response = client.post(
        "/predict",
        json={"features": transaction}
    )

    assert response.status_code == 400


def test_empty_batch():
    response = client.post(
        "/predict-batch",
        json={"transactions": []}
    )

    assert response.status_code == 400
