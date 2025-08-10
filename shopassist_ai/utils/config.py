"""Configuration management for ShopAssist AI."""

import os
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field

from dotenv import load_dotenv

load_dotenv(override=True)  # Load environment variables from .env file

try:
    from pydantic_settings import BaseSettings
except ImportError:
    # Fallback for older pydantic versions
    from pydantic import BaseSettings


class OpenAIConfig(BaseModel):
    """OpenAI API configuration."""

    api_key: str = Field(description="OpenAI API key")
    model: str = Field(default="gpt-4-0613", description="OpenAI model to use")
    temperature: float = Field(default=0.0, description="Response randomness")
    max_tokens: int = Field(default=500, description="Maximum response tokens")


class AppConfig(BaseSettings):
    """Application configuration."""

    # OpenAI settings
    openai_api_key: str = Field(description="OpenAI API key")
    openai_model: str = Field(default="gpt-4-0613")
    openai_temperature: float = Field(default=0.0)
    openai_max_tokens: int = Field(default=500)

    # Application settings
    debug: bool = Field(default=False)
    log_level: str = Field(default="INFO")

    # Data paths
    data_dir: Path = Field(default=Path("data"))
    laptop_data_file: str = Field(default="updated_laptop.csv")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @property
    def openai_config(self) -> OpenAIConfig:
        """Get OpenAI configuration."""
        return OpenAIConfig(
            api_key=self.openai_api_key,
            model=self.openai_model,
            temperature=self.openai_temperature,
            max_tokens=self.openai_max_tokens,
        )

    @property
    def laptop_data_path(self) -> Path:
        """Get full path to laptop data file."""
        return self.data_dir / self.laptop_data_file


# Global configuration instance
_config: Optional[AppConfig] = None


def get_config() -> AppConfig:
    """Get application configuration singleton."""
    global _config
    if _config is None:
        _config = AppConfig()
    return _config
