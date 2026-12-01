from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from pymongo import MongoClient

from app.main import Settings, app, create_app


@pytest.fixture
def watchlist_app():
    settings = Settings(mongodb_database=f"marketpilot_test_{uuid4().hex}")
    yield create_app(settings)

    with MongoClient(settings.mongodb_uri.get_secret_value(), timeoutMS=3000) as client:
        client.drop_database(settings.mongodb_database)


def test_health():
    with TestClient(app) as client:
        response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_watchlist_identifies_sample_data_and_keeps_currencies_distinct(watchlist_app):
    with TestClient(watchlist_app) as client:
        response = client.get("/api/watchlists")

    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "sample"
    assert {(quote["exchange"], quote["currency"]) for quote in body["quotes"]} == {
        ("NASDAQ", "USD"),
        ("NSE", "INR"),
    }
    assert all(quote["quoted_at"] for quote in body["quotes"])


def test_watchlist_changes_persist_and_retries_are_idempotent(watchlist_app):
    with TestClient(watchlist_app) as client:
        duplicate = client.post("/api/watchlists", json={"symbol": "aapl", "exchange": "NASDAQ"})
        assert duplicate.status_code == 200
        assert [quote["symbol"] for quote in duplicate.json()["quotes"]].count("AAPL") == 1

        instrument = {"symbol": "  msft ", "exchange": "NASDAQ"}
        assert client.post("/api/watchlists", json=instrument).status_code == 200
        added = client.post("/api/watchlists", json=instrument)
        quotes = [quote for quote in added.json()["quotes"] if quote["symbol"] == "MSFT"]
        assert len(quotes) == 1
        assert quotes[0]["price"] is None
        assert client.post("/api/watchlists", json={"symbol": "?", "exchange": "NSE"}).status_code == 422

    with TestClient(watchlist_app) as client:
        persisted = client.get("/api/watchlists")
        assert "MSFT" in [quote["symbol"] for quote in persisted.json()["quotes"]]
        assert client.delete("/api/watchlists/NASDAQ/msft").status_code == 200
        removed = client.delete("/api/watchlists/NASDAQ/MSFT")
        assert removed.status_code == 200
        assert "MSFT" not in [quote["symbol"] for quote in removed.json()["quotes"]]


def test_scanner_uses_the_saved_watchlist(watchlist_app):
    with TestClient(watchlist_app) as client:
        assert client.post("/api/watchlists", json={"exchange": "NASDAQ", "symbol": "MSFT"}).status_code == 200
        response = client.get("/api/scanner")

    assert response.status_code == 200
    results = response.json()
    assert results["source"] == "sample"
    by_symbol = {candidate["symbol"]: candidate for candidate in results["candidates"]}
    assert set(by_symbol) == {"AAPL", "INFY", "MSFT"}
    assert by_symbol["MSFT"]["signal"] == "NO_TRADE"
    assert by_symbol["INFY"]["signal"] == "WATCH"
