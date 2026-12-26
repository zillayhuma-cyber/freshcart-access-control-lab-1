import os
import pytest

os.environ.setdefault("SECRET_KEY", "test-only-secret-key")

import app as freshcart


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test_freshcart.db"

    monkeypatch.setattr(freshcart, "DATABASE", str(test_db))
    freshcart.app.config.update(
        TESTING=True,
        SECRET_KEY="test-only-secret-key"
    )

    freshcart.init_db()

    # Test database mein order 1 manager ka aur baqi cashier ke hain
    import sqlite3
    db = sqlite3.connect(test_db)
    db.execute("UPDATE orders SET owner_id = 2 WHERE id = 1")
    db.commit()
    db.close()

    with freshcart.app.test_client() as test_client:
        yield test_client


def login(client, username, password):
    return client.post(
        "/login",
        data={"username": username, "password": password},
        follow_redirects=True
    )


def test_anonymous_cannot_access_orders(client):
    response = client.get("/orders")
    assert response.status_code == 302


def test_cashier_cannot_access_staff(client):
    login(client, "cashier", "CashierDemo123!")
    response = client.get("/staff")
    assert response.status_code == 403


def test_manager_can_access_staff(client):
    login(client, "manager", "ManagerDemo123!")
    response = client.get("/staff")
    assert response.status_code == 200


def test_cashier_can_access_own_orders_only(client):
    login(client, "cashier", "CashierDemo123!")
    response = client.get("/orders")

    assert response.status_code == 200
    assert b"Milk (sample)" in response.data
    assert b"Bread (sample)" in response.data
    assert b"Apples (sample)" not in response.data


def test_cashier_cannot_update_order(client):
    login(client, "cashier", "CashierDemo123!")
    response = client.post(
        "/orders/2/status",
        data={"status": "Completed"}
    )
    assert response.status_code == 403


def test_manager_can_update_order(client):
    login(client, "manager", "ManagerDemo123!")
    response = client.post(
        "/orders/1/status",
        data={"status": "Processing"}
    )
    assert response.status_code == 302

def test_old_session_invalid_after_logout(client):
    login(client, "cashier", "CashierDemo123!")

    cookie_name = freshcart.app.config.get(
        "SESSION_COOKIE_NAME", "session"
    )
    old_cookie = client.get_cookie(cookie_name)

    assert old_cookie is not None

    client.post("/logout")

    # Purani session cookie dobara use karne ki koshish
    client.set_cookie(cookie_name, old_cookie.value)

    response = client.get("/orders")
    assert response.status_code == 302