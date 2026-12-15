import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user():
    """GET /users/1 — позитивный тест"""
    response = requests.get(f"{BASE_URL}/users/1")

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == 1
    assert "name" in data
    assert "email" in data
    assert "@" in data["email"]


def test_create_user():
    """POST /users — позитивный тест"""
    payload = {
        "name": "Maria Test",
        "username": "maria",
        "email": "maria@example.com"
    }
    response = requests.post(f"{BASE_URL}/users", json=payload)

    assert response.status_code == 201
    data = response.json()

    assert "id" in data
    assert isinstance(data["id"], int)
    assert data["name"] == "Maria Test"


def test_update_user():
    """PUT /users/1 — позитивный тест"""
    payload = {
        "name": "Maria Updated",
        "username": "maria",
        "email": "maria@example.com"
    }
    response = requests.put(f"{BASE_URL}/users/1", json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data["name"] == "Maria Updated"
    assert "@" in data["email"]


def test_get_nonexistent_user():
    """GET /users/99999 — негативный тест"""
    response = requests.get(f"{BASE_URL}/users/99999")

    assert response.status_code == 404
    assert response.json() == {}