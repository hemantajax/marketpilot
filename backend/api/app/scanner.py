from typing import Literal

from fastapi import APIRouter, Request
from pydantic import BaseModel

from app.indicators import calculate_indicators
from app.market_data import Instrument, sample_market_data
from app.watchlists import get_watchlist


class Candidate(Instrument):
    signal: Literal["BUY_CANDIDATE", "WATCH", "NO_TRADE"]
    reason: str


class ScanResults(BaseModel):
    source: Literal["sample"] = "sample"
    candidates: list[Candidate]


def scan_instrument(instrument: Instrument) -> Candidate:
    identity = {"symbol": instrument.symbol, "exchange": instrument.exchange}
    candles = sample_market_data.daily_candles(instrument)
    if not candles:
        return Candidate(**identity, signal="NO_TRADE", reason="Sample candle history is unavailable.")

    indicators = calculate_indicators(candles)
    trend = indicators.ema_20 is not None and candles[-1].close > indicators.ema_20
    momentum = indicators.rsi_14 is not None and 50 <= indicators.rsi_14 <= 70
    volume = indicators.relative_volume_20 is not None and indicators.relative_volume_20 >= 1.2

    if trend and momentum and volume:
        return Candidate(
            **identity, signal="BUY_CANDIDATE",
            reason="Sample price, RSI, and volume meet the scanner rules.",
        )
    if trend:
        missing = ", ".join(label for label, passed in (("RSI", momentum), ("volume", volume)) if not passed)
        return Candidate(
            **identity, signal="WATCH", reason=f"Sample price is above EMA 20. Await confirmation from {missing}.",
        )
    return Candidate(**identity, signal="NO_TRADE", reason="Sample price is below or equal to EMA 20.")


router = APIRouter(prefix="/api/scanner", tags=["scanner"])


@router.get("")
def get_scan_results(request: Request) -> ScanResults:
    watchlist = get_watchlist(request)
    return ScanResults(candidates=[scan_instrument(quote) for quote in watchlist.quotes])
