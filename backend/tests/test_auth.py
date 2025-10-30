import sys
import os
from fastapi.testclient import TestClient
from unittest.mock import patch

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from app.database import SessionLocal, engine
from app import models

client = TestClient(app)

def setup_module(module):
    models.Base.metadata.create_all(bind=engine)

def teardown_module(module):
    models.Base.metadata.drop_all(bind=engine)

def test_register_user():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "password",
            "full_name": "Test User",
            "date_of_birth": "2000-01-01",
            "gender": "other",
            "user_type": "patient"
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "access_token" in data
    assert "refresh_token" in data

def test_register_duplicate_user():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "password",
            "full_name": "Test User",
            "date_of_birth": "2000-01-01",
            "gender": "other",
            "user_type": "patient"
        },
    )
    assert response.status_code == 400

def test_login_user():
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "test@example.com", "password": "password"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data

def test_refresh_token():
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "test@example.com", "password": "password"},
    )
    data = response.json()
    refresh_token = data["refresh_token"]

    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": refresh_token}
    )
    assert response.status_code == 200
    new_data = response.json()
    assert "access_token" in new_data

@patch('app.api.auth.add_to_blacklist')
@patch('app.auth.security.is_blacklisted', return_value=False)
def test_logout_user(mock_is_blacklisted, mock_add_to_blacklist):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "test@example.com", "password": "password"},
    )
    data = response.json()
    access_token = data["access_token"]

    response = client.post(
        "/api/v1/auth/logout",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    assert response.status_code == 200
    mock_add_to_blacklist.assert_called_once()
