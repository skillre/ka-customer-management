"""
Application configuration using Pydantic Settings.
All sensitive values are loaded from environment variables.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Supabase
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""
    SUPABASE_SERVICE_KEY: str = ""

    # LLM Provider (支持 OpenAI 及兼容 API)
    OPENAI_API_KEY: str = ""
    OPENAI_BASE_URL: str = ""  # 兼容 API 的 base_url (NVIDIA、DeepSeek 等)
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    ANTHROPIC_API_KEY: str = ""
    ANTHROPIC_MODEL: str = "claude-3-opus-20240229"

    # App
    APP_ENV: str = "development"
    APP_SECRET_KEY: str = ""
    APP_DEBUG: bool = False

    # Authentication
    AUTH_WHITELIST: str = ""

    # External APIs
    TENDER_API_URL: str = ""
    TENDER_API_KEY: str = ""

    @property
    def is_production(self) -> bool:
        return self.APP_ENV == "production"

    @property
    def auth_whitelist_list(self) -> list[str]:
        return [email.strip() for email in self.AUTH_WHITELIST.split(",") if email.strip()]


settings = Settings()