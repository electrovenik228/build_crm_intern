import pytest
from fastapi.testclient import TestClient
from main import app, user_profiles_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    """Эта фикстура сбрасывает состояние 'БД' перед каждым тестом"""
    user_profiles_db[1] = {
        "id": 1,
        "username": "baktybek",
        "email": "baktybek@example.com",
        "age": 25,
        "bio": "Developer"
    }


def test_get_profile_success():
    response = client.get("/api/v1/profile/1")
    assert response.status_code == 200
    assert response.json()["username"] == "baktybek"


def test_get_profile_not_found():
    response = client.get("/api/v1/profile/999")
    assert response.status_code == 404


def test_update_profile_success():
    payload = {"username": "newname", "age": 30}
    response = client.put("/api/v1/profile/1", json=payload)
    assert response.status_code == 200
    assert response.json()["username"] == "newname"
    assert response.json()["age"] == 30


def test_update_profile_validation_error():
    # Имя слишком короткое (2 символа вместо минимум 3)
    payload = {"username": "jo", "age": 10}
    response = client.put("/api/v1/profile/1", json=payload)
    assert response.status_code == 422