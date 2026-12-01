from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from app.indicators import calculate_indicators, ema, rsi
from app.main import app
from app.market_data import Candle


def test_ema_seed_and_rsi_edges():
    assert ema([1, 2], 3) == []
    assert ema([1, 2, 3, 4], 3) == pytest.approx([2, 3])
    assert rsi(list(range(14))) is None
    assert rsi([10] * 15) == 50
    assert rsi(list(range(15))) == 100
    assert rsi(list(range(15, 0, -1))) == 0


def test_indicators_on_linear_candles():
    timestamp = datetime(2026, 1, 2, tzinfo=timezone.utc)
    candles = [Candle(timestamp, price, price + 1, price - 1, price, 100)
               for price in range(1, 221)]
    candles[-1] = Candle(timestamp, 232, 233, 219, 220, 250)

    result = calculate_indicators(candles)
    assert result.ema_20 == pytest.approx(210.5)
    assert result.ema_50 == pytest.approx(195.5)
    assert result.ema_200 == pytest.approx(120.5)
    assert result.macd == pytest.approx(7)
    assert result.macd_signal == pytest.approx(7)
    assert result.macd_histogram == pytest.approx(0)
    assert result.atr_14 == pytest.approx((13 * 2 + 14) / 14)
    assert result.relative_volume_20 == pytest.approx(2.5)
    assert all(value is None for value in calculate_indicators([]).model_dump().values())
    assert calculate_indicators(candles[:26]).macd_signal is None


def test_sample_indicator_endpoint():
    with TestClient(app) as client:
        response = client.get("/api/market/indicators/NSE/infy")
        missing = client.get("/api/market/indicators/NASDAQ/MSFT")

    assert response.status_code == 200
    body = response.json()
    assert (body["symbol"], body["currency"], body["source"], body["interval"]) == (
        "INFY", "INR", "sample", "1d"
    )
    assert all(value is not None for value in body["indicators"].values())
    assert missing.status_code == 404
