from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    APP_ENV: str = "development"
    
    # Model Settings
    MODEL_CACHE_DIR: str = "./model_cache"
    DEFAULT_SUMMARIZATION_MODEL: str = "facebook/bart-large-cnn"
    DEFAULT_QA_MODEL: str = "deepset/roberta-base-squad2"
    MAX_LENGTH: int = 1024
    MIN_LENGTH: int = 50
    
    # API Settings
    API_PREFIX: str = "/api/v1"
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]
    
    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"
    }

settings = Settings()