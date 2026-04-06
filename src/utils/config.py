from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # API Configuration
    base_url: str = Field(default="https://dummyjson.com")
    api_timeout: int = Field(default=30)
    api_retry_attempts: int = Field(default=3)

    # LLM Configuration
    groq_api_key: str = Field(default="placeholder")
    llm_model: str = Field(default="llama3-8b-8192")
    llm_max_tokens: int = Field(default=2048)
    llm_temperature: float = Field(default=0.2)

    # Test Configuration
    test_username: str = Field(default="emilys")
    test_password: str = Field(default="emilyspass")
    log_level: str = Field(default="INFO")


settings = Settings()