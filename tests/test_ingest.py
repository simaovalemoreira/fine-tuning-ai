import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_ingest_no_files():
    response = client.post("/ingest/", files=[])
    assert response.status_code == 422

def test_ingest_dummy_file():
    files = {"files": ("dummy.txt", b"Conteudo de teste")}
    response = client.post("/ingest/", files=files)
    assert response.status_code == 200
    assert "job_id" in response.json()
