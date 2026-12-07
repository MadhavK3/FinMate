from datetime import datetime, timezone
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_register_login_and_crud():
    email = f"user_{int(datetime.now(timezone.utc).timestamp() * 1000)}@example.com"
    password = "StrongPassword123!"

    reg = client.post(
        "/auth/register",
        json={"email": email, "password": password, "full_name": "Test User"},
    )
    assert reg.status_code == 201, reg.text

    login = client.post(
        "/auth/login",
        data={"username": email, "password": password},
    )
    assert login.status_code == 200, login.text
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create and list transaction
    tx = client.post(
        "/api/transactions",
        json={"description": "Groceries", "amount": 42.5, "category": "Food", "tx_type": "expense"},
        headers=headers,
    )
    assert tx.status_code == 201, tx.text
    tx_list = client.get("/api/transactions", headers=headers)
    assert tx_list.status_code == 200
    assert len(tx_list.json()) >= 1

    # Create and list budget
    budget = client.post(
        "/api/budgets",
        json={"category": "Food", "monthly_limit": 500.0},
        headers=headers,
    )
    assert budget.status_code == 201, budget.text

    # Create and toggle reminder
    rem = client.post(
        "/api/reminders",
        json={"title": "Pay Rent", "due_at": datetime.now(timezone.utc).isoformat(), "amount": 1200.0},
        headers=headers,
    )
    assert rem.status_code == 201, rem.text
    rem_id = rem.json()["id"]

    toggled = client.patch(f"/api/reminders/{rem_id}/toggle", headers=headers)
    assert toggled.status_code == 200
    assert toggled.json()["is_completed"] is True
