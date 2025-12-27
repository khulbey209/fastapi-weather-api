import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import AsyncMock, patch
from fastapi import HTTPException

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"]

@patch("app.routes.weather.fetch_weather", new_callable=AsyncMock)
def test_weather_success(mock_fetch):
    mock_fetch.return_value = {
        "city": "Delhi",
        "temperature": 30,
        "humidity": 50,
        "description": "clear sky"
    }

    response = client.get("/weather?city=Delhi")

    assert response.status_code == 200
    data = response.json()

    assert data["city"] == "Delhi"
    assert "temperature" in data


@patch("app.routes.weather.fetch_weather", new_callable=AsyncMock)
def test_weather_city_not_found(mock_fetch):
    mock_fetch.side_effect = HTTPException(status_code=404, detail="City not found")

    response = client.get("/weather?city=UnknownCity")

    assert response.status_code == 404
    assert response.json()["detail"] == "City not found"
