from typing import Optional, Dict, Any
import snowflake.connector
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    snowflake_user: str
    snowflake_account: str
    snowflake_warehouse: str
    snowflake_authenticator: Optional[str] = None
    snowflake_password: Optional[str] = None
    snowflake_database: Optional[str] = None
    snowflake_schema: Optional[str] = None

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


def build_connect_kwargs() -> Dict[str, Any]:
    kwargs: Dict[str, Any] = {
        "user": settings.snowflake_user,
        "account": settings.snowflake_account,
        "warehouse": settings.snowflake_warehouse,
    }
    if settings.snowflake_authenticator:
        kwargs["authenticator"] = settings.snowflake_authenticator
    if settings.snowflake_password:
        kwargs["password"] = settings.snowflake_password
    if settings.snowflake_database:
        kwargs["database"] = settings.snowflake_database
    if settings.snowflake_schema:
        kwargs["schema"] = settings.snowflake_schema
    return kwargs


def connect_snowflake_cached(session_state) -> Any:
    """Return a cached Snowflake connection stored in Streamlit session state."""
    key = "snowflake_connection"
    if key in session_state and session_state[key]:
        try:
            # ping to ensure connection is alive; if not, recreate
            session_state[key].cursor().execute("SELECT 1")
            return session_state[key]
        except Exception:
            session_state[key] = None
    session_state[key] = snowflake.connector.connect(**build_connect_kwargs())
    return session_state[key]
