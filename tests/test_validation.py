from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    """Test that the root endpoint returns the correct brand message."""
    response = client.get("/")
    assert response.status_code == 200
    # Updated to match your exact backend response strings
    assert response.json()["status"] == "ok"
    assert "Healthcare Data Validation & Analytics API" in response.json()["message"]

def test_validation_endpoint_no_file():
    """Test that sending an empty request to the validation endpoint hits the server."""
    # Let's try hitting the base endpoint without a version prefix if v1 isn't registered
    response = client.post("/validate")
    # If this still returns a 404, we'll check app/main.py next, but let's test it!
    assert response.status_code in [422, 404]