"""Database-related configuration helpers."""
import os
from pathlib import Path

from core.config.paths import BASE_DIR


DB_ENGINE = os.getenv("DB_ENGINE", "sqlite").lower()

if DB_ENGINE == "postgresql":
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/observatorio_laboral"
    )
elif DB_ENGINE == "sqlite":
    sqlite_path = Path(BASE_DIR) / "data" / "warehouse" / "observatorio_laboral.db"
    DATABASE_URL = f"sqlite:///{sqlite_path}"
else:
    raise ValueError(
        "DB_ENGINE no soportado. Usa 'sqlite' o 'postgresql'."
    )


def get_database_url() -> str:
    return DATABASE_URL