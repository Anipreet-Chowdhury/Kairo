from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_undefined_route():
    response = client.get("/undefined-route")
    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}
