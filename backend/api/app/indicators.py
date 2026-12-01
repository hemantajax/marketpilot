from collections.abc import Sequence
from datetime import datetime
from statistics import fmean
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.market_data import Candle, Exchange, Instrument, Symbol, sample_market_data


class IndicatorValues(BaseModel):
    ema_20: float | None
    ema_50: float | None
    ema_200: float | None
    rsi_14: float | None
    macd: float | None
    macd_signal: float | None
    macd_histogram: float | None
    atr_14: float | None
    relative_volume_20: float | None


class Analysis(Instrument):
    source: Literal["sample"] = "sample"
    interval: Literal["1d"] = "1d"
    currency: Literal["USD", "INR"]
    as_of: datetime
    indicators: IndicatorValues


def smoothed_series(values: Sequence[float], period: int, alpha: float) -> list[float]:
    if len(values) < period:
        return []
    series = [fmean(values[:period])]
    for value in values[period:]:
        series.append(series[-1] + alpha * (value - series[-1]))
    return series


def ema(values: Sequence[float], period: int) -> list[float]:
    return smoothed_series(values, period, 2 / (period + 1))


def last(values: Sequence[float]) -> float | None:
    return values[-1] if values else None


def rsi(closes: Sequence[float], period: int = 14) -> float | None:
    changes = [current - previous for previous, current in zip(closes, closes[1:])]
    if len(changes) < period:
        return None
    gains = smoothed_series([max(change, 0) for change in changes], period, 1 / period)[-1]
    losses = smoothed_series([max(-change, 0) for change in changes], period, 1 / period)[-1]
    if gains == losses == 0:
        return 50.0
    return 100 * gains / (gains + losses)


def calculate_indicators(candles: Sequence[Candle]) -> IndicatorValues:
    closes = [candle.close for candle in candles]
    fast_period, slow_period = 12, 26
    short, long = ema(closes, fast_period), ema(closes, slow_period)
    macd = [fast - slow for fast, slow in zip(short[slow_period - fast_period:], long)]
    signal = last(ema(macd, 9))
    macd_value = last(macd)
    true_ranges = [
        max(candle.high - candle.low, abs(candle.high - previous), abs(candle.low - previous))
        for candle, previous in zip(candles, closes[:1] + closes[:-1])
    ]
    average_volume = fmean(candle.volume for candle in candles[-21:-1]) if len(candles) >= 21 else 0
    return IndicatorValues(
        ema_20=last(ema(closes, 20)),
        ema_50=last(ema(closes, 50)),
        ema_200=last(ema(closes, 200)),
        rsi_14=rsi(closes),
        macd=macd_value,
        macd_signal=signal,
        macd_histogram=macd_value - signal if macd_value is not None and signal is not None else None,
        atr_14=last(smoothed_series(true_ranges, 14, 1 / 14)),
        relative_volume_20=candles[-1].volume / average_volume if average_volume else None,
    )


router = APIRouter(prefix="/api/market", tags=["market"])


@router.get("/indicators/{exchange}/{symbol}")
def get_indicators(exchange: Exchange, symbol: Symbol) -> Analysis:
    instrument = Instrument(exchange=exchange, symbol=symbol)
    candles = sample_market_data.daily_candles(instrument)
    if not candles:
        raise HTTPException(status_code=404, detail="Sample candle history unavailable")
    return Analysis(
        **instrument.model_dump(),
        currency=sample_market_data.quote(instrument).currency,
        as_of=candles[-1].timestamp,
        indicators=calculate_indicators(candles),
    )
