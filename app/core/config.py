from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Base de datos
    DATABASE_URL: str = "postgresql+asyncpg://petro_user:petro_secret@db:5432/petroglyph"

    # Redis / Celery
    REDIS_URL: str = "redis://redis:6379/0"
    CELERY_BROKER_URL: str = "redis://redis:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://redis:6379/1"

    # Google AI
    GOOGLE_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-1.5-flash"
    GEMINI_EMBED_MODEL: str = "text-embedding-004"
    GEMINI_LITE_MODEL: str = "gemini-1.5-flash-8b"

    # Pipeline
    MAX_PIPELINE_MINUTES: int = 45
    RAG_TOP_K: int = 5
    YOLO_CONFIDENCE_THRESHOLD: float = 0.45

    # GAN Module
    GAN_ENDPOINT: str = "http://localhost:8001/reconstruct"
    GAN_MOCK_MODE: bool = True

    # Storage
    STORAGE_BACKEND: str = "minio"
    MINIO_ENDPOINT: str = "http://localhost:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin"
    MINIO_BUCKET: str = "petroglyphs"

    # Telegram
    TELEGRAM_BOT_TOKEN: str = ""

    # App
    APP_ENV: str = "development"
    APP_SECRET_KEY: str = "change_this_in_production"
    CORS_ORIGINS: List[str] = ["http://localhost:4200", "http://localhost:3000"]

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
