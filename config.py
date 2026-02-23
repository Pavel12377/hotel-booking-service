import os

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


def _detect_env_encoding(path: str) -> str:
    """
    .env на Windows часто в cp1251/ANSI или содержит 'невидимые' символы.
    Пробуем UTF-8, если не получается — падаем назад на cp1251.
    """
    try:
        with open(path, "rb") as f:
            f.read().decode("utf-8")
        return "utf-8"
    except Exception:
        return "cp1251"


class Settings(BaseSettings):
    _env_file = os.getenv("ENV_FILE", ".env")

    model_config = SettingsConfigDict(
        env_file=_env_file,
        env_file_encoding=_detect_env_encoding(_env_file) if os.path.exists(_env_file) else "utf-8",
        extra="ignore",
    )

    DJANGO_SECRET_KEY: str = "dev-secret"
    DJANGO_DEBUG: bool = True
    DJANGO_ALLOWED_HOSTS: str = "localhost,127.0.0.1,0.0.0.0"

    POSTGRES_DB: str = "hotel"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_HOST: str = "127.0.0.1"  # локально по умолчанию
    POSTGRES_PORT: int = 5432

    @field_validator("DJANGO_ALLOWED_HOSTS")
    @classmethod
    def normalize_hosts(cls, v: str) -> str:
        return ",".join([h.strip() for h in str(v).split(",") if h.strip()])


settings = Settings()
