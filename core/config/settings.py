"""Central application settings."""
from dataclasses import dataclass, field
from typing import List
import os


@dataclass
class Settings:
    PROJECT_NAME: str = "observatorio_laboral_unisabana"
    PROJECT_TITLE: str = "Observatorio Laboral Automatizado"
    PROJECT_VERSION: str = "0.1.0"
    ENV: str = os.getenv("ENV", "dev")
    DEBUG: bool = os.getenv("DEBUG", "true").lower() == "true"

    UNIVERSITY_NAME: str = "Universidad de La Sabana"

    ALLOWED_EXTENSIONS: List[str] = field(
        default_factory=lambda: [".xlsx", ".xls", ".csv", ".pdf"]
    )

    PIPELINE_BATCH_SIZE: int = int(os.getenv("PIPELINE_BATCH_SIZE", 5000))
    DEFAULT_ENCODING: str = os.getenv("DEFAULT_ENCODING", "utf-8")
    DEFAULT_CSV_SEPARATOR: str = os.getenv("DEFAULT_CSV_SEPARATOR", ",")
    TIMEZONE: str = os.getenv("TIMEZONE", "America/Bogota")

    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    DEFAULT_SOURCE_NAME: str = "fuente_desconocida"
    ENABLE_DATA_QUALITY_CHECKS: bool = (
        os.getenv("ENABLE_DATA_QUALITY_CHECKS", "true").lower() == "true"
    )
    ENABLE_AUDIT_TRACE: bool = (
        os.getenv("ENABLE_AUDIT_TRACE", "true").lower() == "true"
    )


settings = Settings()