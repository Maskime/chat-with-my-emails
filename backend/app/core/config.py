from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # App settings
    app_name: str = "Chat with My Emails"
    debug: bool = False
    version: str = "1.0.0"
    
    # Database settings
    database_url: str = "postgresql://postgres:password@localhost:5432/chat_emails"
    
    # Google OAuth settings
    google_client_id: str
    google_client_secret: str
    google_redirect_uri: str = "http://localhost:8000/api/v1/auth/google/callback"
    
    # OpenAI settings
    openai_api_key: str
    openai_model: str = "gpt-4"
    openai_embedding_model: str = "text-embedding-3-large"
    
    # JWT settings
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Redis settings (for Celery)
    redis_url: str = "redis://localhost:6379/0"
    
    # CORS settings
    allowed_origins: list[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    # Email processing settings
    chunk_size: int = 1000
    chunk_overlap: int = 200
    max_emails_per_sync: int = 1000
    
    class Config:
        env_file = ".env"


settings = Settings()