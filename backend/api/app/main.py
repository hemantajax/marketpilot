from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from pymongo import MongoClient

from app.indicators import router as indicators_router
from app.scanner import router as scanner_router
from app.watchlists import router as watchlist_router


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[3] / ".env",
        extra="ignore",
    )

    mongodb_uri: SecretStr = SecretStr("mongodb://127.0.0.1:27017")
    mongodb_database: str = "marketpilot"
    indmoney_access_token: SecretStr | None = None


class Health(BaseModel):
    status: Literal["ok"] = "ok"


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = app.state.settings
    with MongoClient(
        settings.mongodb_uri.get_secret_value(),
        connect=False,
        timeoutMS=3000,
    ) as client:
        app.state.database = client[settings.mongodb_database]
        yield


def health() -> Health:
    return Health()


def create_app(settings: Settings | None = None) -> FastAPI:
    app = FastAPI(title="MarketPilot API", lifespan=lifespan)
    app.state.settings = settings if settings is not None else Settings()
    app.add_api_route("/api/health", health, methods=["GET"])
    app.include_router(watchlist_router)
    app.include_router(indicators_router)
    app.include_router(scanner_router)
    return app


app = create_app()
