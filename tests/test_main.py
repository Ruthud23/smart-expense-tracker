from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200

def test_add_expense():
    expense = {
        "id": 1,
        "title": "Lunch",
        "amount": 200,
        "category": "Food",
        "date": "2026-07-31"
    }

    response = client.post("/expenses", json=expense)

    assert response.status_code == 200
    assert response.json()["title"] == "Lunch"

def test_get_expenses():
    response = client.get("/expenses")

    assert response.status_code == 200