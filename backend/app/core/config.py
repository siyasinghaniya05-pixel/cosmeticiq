from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os
import secrets


class Settings(BaseSettings):
    APP_NAME: str = "CosmeticIQ"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "AI-Powered Cosmetic Safety & Suitability Platform"

    # Database - defaults to SQLite if PostgreSQL not configured
    DATABASE_URL: str = ""

    SECRET_KEY: str = os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    OPENAI_API_KEY: Optional[str] = None
    GEMINI_API_KEY: Optional[str] = None

    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:3001"

    # Production settings
    ENVIRONMENT: str = "development"
    PORT: int = 8000

    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True, extra="ignore")
    
    @property
    def cors_origins_list(self) -> list:
        import re
        return [o.strip().strip('"').strip("'") for o in re.split(r',(?=(?:[^"]*"[^"]*")*[^"]*$)', self.CORS_ORIGINS) if o.strip().strip('"').strip("'")]


settings = Settings()
