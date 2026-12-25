from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_short_message_rejected():
    response = client.post(
        "/api/v1/chat",
        json={"message": "a"}
    )
    assert response.status_code == 422


def test_no_evidence():
    response = client.post(
        "/api/v1/chat",
        json={"message": "Explain an unknown medical topic"}
    )
    assert response.status_code == 200
    assert response.json()["evidence_found"] is False


def test_urgent_message():
    response = client.post(
        "/api/v1/chat",
        json={"message": "I have severe chest pain"}
    )
    assert response.status_code == 200
    assert response.json()["safety_flags"]


def test_extra_field_rejected():
    response = client.post(
        "/api/v1/chat",
        json={"message": "hello there", "extra": 1}
    )
    assert response.status_code == 422


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
