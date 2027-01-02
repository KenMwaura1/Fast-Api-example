from functools import lru_cache

from pydantic import field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = (
        "postgresql+asyncpg://hello_fastapi:hello_fastapi@localhost/hello_fastapi_dev"
    )
    environment: str = "development"
    allowed_origins: str = (
        "http://localhost,http://localhost:8080,http://localhost:5173"
    )
    db_pool_size: int = 5
    db_max_overflow: int = 10
    secret_key: str = "your-secret-key-for-jwt-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    @field_validator("allowed_origins")
    @classmethod
    def normalize_allowed_origins(cls, value: str) -> str:
        origins = [origin.strip() for origin in value.split(",") if origin.strip()]
        if not origins:
            raise ValueError("ALLOWED_ORIGINS must contain at least one origin")
        return ",".join(origins)

    @model_validator(mode="after")
    def validate_production_settings(self):
        if self.environment.lower() in {"production", "prod"}:
            if self.secret_key.startswith("your-secret-key"):
                raise ValueError(
                    "SECRET_KEY must be set to a strong value in production"
                )
            if len(self.secret_key) < 32:
                raise ValueError("SECRET_KEY must be at least 32 characters")
            if "localhost" in self.allowed_origins:
                raise ValueError(
                    "ALLOWED_ORIGINS cannot contain localhost in production"
                )
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
