import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_query_empty():
    payload = {"client_id": "test", "query_text": ""}
    response = client.post("/query", json=payload)
    assert response.status_code == 422

def test_query_dummy():
    payload = {"client_id": "test", "query_text": "Qual é a missão da empresa?"}
    response = client.post("/query", json=payload)
    assert response.status_code == 200
    json_data = response.json()
    assert "answer" in json_data
    assert "sources" in json_data
