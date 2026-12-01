from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_watchlist_identifies_sample_data_and_keeps_currencies_distinct():
    response = client.get("/api/watchlists")

    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "sample"
    assert {(quote["exchange"], quote["currency"]) for quote in body["quotes"]} == {
        ("NASDAQ", "USD"),
        ("NSE", "INR"),
    }
