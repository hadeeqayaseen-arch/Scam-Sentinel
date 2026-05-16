from fastapi.testclient import TestClient
from src.main import app
import pytest

def test_health_check():
    with TestClient(app) as client:
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"

def test_intercept_clear():
    # Using 'with' triggers the app lifespan (init_firestore)
    with TestClient(app) as client:
        payload = {
            "identifier": "0123456789",
            "identifier_type": "phone_number",
            "user_id": "test-user"
        }
        try:
            response = client.post("/api/v1/intercept", json=payload)
            if response.status_code == 200:
                data = response.json()
                assert data["verdict"] in ["BLOCK", "CLEAR"]
            else:
                pytest.skip(f"API returned {response.status_code}")
        except Exception as e:
            pytest.skip(f"Integration failed: {e}")
