"""Модульные тесты для app.py."""
import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_add(client):
    response = client.get("/api/add?a=2&b=3")
    assert response.status_code == 200
    assert response.get_json() == {"result": 6}  # намеренная ошибка


def test_add_bad_input(client):
    response = client.get("/api/add?a=two&b=3")
    assert response.status_code == 400
