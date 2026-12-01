from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from math import sin
from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints

Exchange = Literal["NASDAQ", "NSE"]
Symbol = Annotated[
    str,
    StringConstraints(strip_whitespace=True, to_upper=True,
                      pattern=r"^[A-Za-z0-9][A-Za-z0-9.&-]{0,19}$"),
]


class Instrument(BaseModel):
    symbol: Symbol
    exchange: Exchange


class SampleQuote(Instrument):
    currency: Literal["USD", "INR"]
    price: float | None = None
    daily_change_percent: float | None = None
    quoted_at: datetime | None = None


@dataclass(frozen=True)
class Candle:
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: int


class SampleMarketData:
    _quoted_at = datetime(2026, 1, 2, 15, 0, tzinfo=timezone.utc)
    _prices = {("NASDAQ", "AAPL"): (205.42, 1.24), ("NSE", "INFY"): (1542.85, -0.68)}

    def quote(self, instrument: Instrument) -> SampleQuote:
        currency = "USD" if instrument.exchange == "NASDAQ" else "INR"
        prices = self._prices.get((instrument.exchange, instrument.symbol))
        if prices is None:
            return SampleQuote(symbol=instrument.symbol, exchange=instrument.exchange, currency=currency)
        price, change = prices
        return SampleQuote(
            symbol=instrument.symbol, exchange=instrument.exchange, currency=currency, price=price,
            daily_change_percent=change, quoted_at=self._quoted_at,
        )

    def daily_candles(self, instrument: Instrument) -> list[Candle]:
        quote = self.quote(instrument)
        if quote.price is None or quote.quoted_at is None or quote.daily_change_percent is None:
            return []

        # Deterministic synthetic bars ending at the existing sample quote.
        count = 220
        closes = [
            quote.price * (0.82 + 0.18 * index / (count - 1) + 0.025 * sin(index / 5))
            for index in range(count)
        ]
        closes[-2] = quote.price / (1 + quote.daily_change_percent / 100)
        closes[-1] = quote.price
        return [
            Candle(
                timestamp=quote.quoted_at - timedelta(days=count - 1 - index),
                open=opening,
                high=max(opening, close) * 1.004,
                low=min(opening, close) * 0.996,
                close=close,
                volume=800_000 + (index * 73_983) % 400_000,
            )
            for index, (opening, close) in enumerate(zip([closes[0], *closes[:-1]], closes))
        ]


sample_market_data = SampleMarketData()
