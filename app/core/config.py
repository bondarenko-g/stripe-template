# app/core/config.py

from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    STRIPE_SECRET_KEY: str
    STRIPE_PUBLISHABLE_KEY: str
    STRIPE_WEBHOOK_SECRET: str

    PRICE_PAYG: str
    PRICE_SUB: str

    APP_URL: str = "http://localhost:5173"

    DATABASE_URL: str

    class Config:
        env_file = ".env"


@lru_cache(maxsize=1)
def get_settings():
    return Settings()


settings = get_settings()
