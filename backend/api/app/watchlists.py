from datetime import datetime, timezone
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, StringConstraints
from pymongo import ReturnDocument
from pymongo.errors import ConnectionFailure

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


class Watchlist(BaseModel):
    source: Literal["sample"] = "sample"
    quotes: list[SampleQuote]


class SampleMarketData:
    _quoted_at = datetime(2026, 1, 2, 15, 0, tzinfo=timezone.utc)
    _prices = {("NASDAQ", "AAPL"): (205.42, 1.24), ("NSE", "INFY"): (1542.85, -0.68)}

    def quote(self, instrument: Instrument) -> SampleQuote:
        currency = "USD" if instrument.exchange == "NASDAQ" else "INR"
        prices = self._prices.get((instrument.exchange, instrument.symbol))
        if prices is None:
            return SampleQuote(**instrument.model_dump(), currency=currency)
        price, change = prices
        return SampleQuote(
            **instrument.model_dump(), currency=currency, price=price,
            daily_change_percent=change, quoted_at=self._quoted_at,
        )


router = APIRouter(prefix="/api/watchlists", tags=["watchlist"])
market_data = SampleMarketData()
WATCHLIST_ID = "default"
STARTER_INSTRUMENTS = [
    Instrument(symbol="AAPL", exchange="NASDAQ").model_dump(),
    Instrument(symbol="INFY", exchange="NSE").model_dump(),
]


def update_watchlist(request: Request, update: dict | None = None) -> Watchlist:
    collection = request.app.state.database.watchlists
    try:
        document = collection.find_one_and_update(
            {"_id": WATCHLIST_ID},
            {"$setOnInsert": {"instruments": STARTER_INSTRUMENTS}},
            upsert=True,
            return_document=ReturnDocument.AFTER,
        )
        if update is not None:
            document = collection.find_one_and_update(
                {"_id": WATCHLIST_ID}, update, return_document=ReturnDocument.AFTER
            )
    except ConnectionFailure as exc:
        raise HTTPException(status_code=503, detail="Watchlist database unavailable") from exc

    return Watchlist(quotes=[
        market_data.quote(Instrument.model_validate(entry)) for entry in document["instruments"]
    ])


@router.get("")
def get_watchlist(request: Request) -> Watchlist:
    return update_watchlist(request)


@router.post("")
def add_instrument(request: Request, instrument: Instrument) -> Watchlist:
    return update_watchlist(request, {"$addToSet": {"instruments": instrument.model_dump()}})


@router.delete("/{exchange}/{symbol}")
def remove_instrument(request: Request, exchange: Exchange, symbol: Symbol) -> Watchlist:
    instrument = Instrument(exchange=exchange, symbol=symbol)
    return update_watchlist(request, {"$pull": {"instruments": instrument.model_dump()}})
