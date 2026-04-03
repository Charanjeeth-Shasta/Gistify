from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
import json


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    MONGODB_URL: str
    MONGODB_DB_NAME: str = "gistifyDB"
    QDRANT_URL: str
    QDRANT_API_KEY: str
    GEMINI_API_KEY: str
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_DAYS: int = 3
    ALLOWED_ORIGINS: list[str] = Field(default_factory=list)
    MAX_FILE_SIZE_MB: int = 10


settings = Settings()
