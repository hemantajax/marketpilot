from typing import Literal

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from pymongo import ReturnDocument
from pymongo.errors import ConnectionFailure

from app.market_data import Exchange, Instrument, SampleQuote, Symbol, sample_market_data

class Watchlist(BaseModel):
    source: Literal["sample"] = "sample"
    quotes: list[SampleQuote]


router = APIRouter(prefix="/api/watchlists", tags=["watchlist"])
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
        sample_market_data.quote(Instrument.model_validate(entry)) for entry in document["instruments"]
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
