from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[3] / ".env",
        extra="ignore",
    )

    indmoney_access_token: SecretStr | None = None


class Health(BaseModel):
    status: Literal["ok"] = "ok"


class SampleQuote(BaseModel):
    symbol: str
    exchange: Literal["NASDAQ", "NSE"]
    currency: Literal["USD", "INR"]
    price: float
    daily_change_percent: float


class Watchlist(BaseModel):
    source: Literal["sample"] = "sample"
    quotes: list[SampleQuote]


app = FastAPI(title="MarketPilot API")
app.state.settings = Settings()

SAMPLE_QUOTES = (
    SampleQuote(symbol="AAPL", exchange="NASDAQ", currency="USD",
                price=205.42, daily_change_percent=1.24),
    SampleQuote(symbol="INFY", exchange="NSE", currency="INR",
                price=1542.85, daily_change_percent=-0.68),
)


@app.get("/api/health")
def health() -> Health:
    return Health()


@app.get("/api/watchlists")
def watchlist() -> Watchlist:
    return Watchlist(quotes=list(SAMPLE_QUOTES))
