from functools import lru_cache
import os
from pathlib import Path
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "JobMatch AI"
    database_url: str = "sqlite:///./jobmatch.db"
    redis_url: str = "redis://redis:6379/0"
    upload_dir: Path = Path("uploads")
    embedding_model: str = "all-MiniLM-L6-v2"


@lru_cache
def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME", "JobMatch AI"),
        database_url=os.getenv("DATABASE_URL", "sqlite:///./jobmatch.db"),
        redis_url=os.getenv("REDIS_URL", "redis://redis:6379/0"),
        upload_dir=Path(os.getenv("UPLOAD_DIR", "uploads")),
        embedding_model=os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2"),
    )
