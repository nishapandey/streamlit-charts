from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    snowflake_user: str
    snowflake_password: Optional[str] = None
    snowflake_account: str
    snowflake_warehouse: Optional[str] = None
    snowflake_database: Optional[str] = None
    snowflake_schema: Optional[str] = None
    snowflake_authenticator: Optional[str] = None

    model_config = SettingsConfigDict(
        env_file="sandbox.env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


settings = Settings()


def log_loaded_settings() -> None:
    loaded = {
        "SNOWFLAKE_ACCOUNT": settings.snowflake_account,
        "SNOWFLAKE_USER": settings.snowflake_user,
        "SNOWFLAKE_WAREHOUSE": settings.snowflake_warehouse,
        "SNOWFLAKE_DATABASE": settings.snowflake_database,
        "SNOWFLAKE_SCHEMA": settings.snowflake_schema,
        "SNOWFLAKE_AUTHENTICATOR": settings.snowflake_authenticator,
        "SNOWFLAKE_PASSWORD": "***" if settings.snowflake_password else None,
    }
    sanitized = {k: v for k, v in loaded.items() if v is not None}
    print("Loaded Snowflake settings from sandbox.env:", sanitized)
