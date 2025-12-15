from pydantic_settings import BaseSettings
from typing import Optional, List
import os


class Settings(BaseSettings):
    """Application configuration settings"""
    
    # Application
    APP_NAME: str = "Talk To Database Engine"
    APP_VERSION: str = "1.0.0"
    DEBUG_MODE: bool = True
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:2626@localhost:5432/talk_to_db_engine"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "talk_to_db_engine"
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "2626"
    
    # API Keys
    GEMINI_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    
    # Server
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    FRONTEND_URL: str = "http://localhost:5173"
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    # Embedding Settings
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    
    # NLP Settings
    MAX_SQL_LENGTH: int = 5000
    ENABLE_FALLBACK_NLP: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()


def get_database_url() -> str:
    """Get formatted database URL"""
    return f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
