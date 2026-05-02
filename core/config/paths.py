"""Filesystem paths and path resolution."""

from __future__ import annotations

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

APPS_DIR = BASE_DIR / "apps"
AUDIT_DIR = BASE_DIR / "audit"
CORE_DIR = BASE_DIR / "core"
DATA_DIR = BASE_DIR / "data"
DOCS_DIR = BASE_DIR / "docs"
DOMAINS_DIR = BASE_DIR / "domains"
INGESTION_DIR = BASE_DIR / "ingestion"
ORCHESTRATION_DIR = BASE_DIR / "orchestration"
PROCESSING_DIR = BASE_DIR / "processing"
QUALITY_DIR = BASE_DIR / "quality"
TESTS_DIR = BASE_DIR / "tests"

RAW_DIR = DATA_DIR / "raw"
STAGING_DIR = DATA_DIR / "staging"
WAREHOUSE_DIR = DATA_DIR / "warehouse"
REJECTED_DIR = DATA_DIR / "rejected"
ARCHIVE_DIR = DATA_DIR / "archive"

LOGS_DIR = BASE_DIR / "logs"
TMP_DIR = BASE_DIR / "tmp"

INGESTION_LOADERS_DIR = INGESTION_DIR / "loaders"
INGESTION_CONNECTORS_DIR = INGESTION_DIR / "connectors"
INGESTION_EXCEL_DIR = INGESTION_DIR / "excel"
INGESTION_CSV_DIR = INGESTION_DIR / "csv"
INGESTION_PDF_DIR = INGESTION_DIR / "pdf"

_DATA_SOURCE_KEYS = (
    "competencias_mercado_laboral",
    "monitor_competencias",
    "otras_fuentes",
)

_WAREHOUSE_TABLE_DIRS = (
    "dim_fuente",
    "dim_competencia",
    "dim_ocupacion",
    "dim_area",
    "fact_ocupacion_competencia",
    "fact_tendencia_competencia",
)

_AUDIT_SUBDIRS = (
    "lineage",
    "versioning",
    "change_log",
    "traceability",
    "compliance",
)


def ensure_directories() -> None:
    """Create the expected on-disk layout under the project root (idempotent)."""

    required_dirs: list[Path] = [
        APPS_DIR,
        AUDIT_DIR,
        CORE_DIR,
        DATA_DIR,
        DOCS_DIR,
        DOMAINS_DIR,
        INGESTION_DIR,
        ORCHESTRATION_DIR,
        PROCESSING_DIR,
        QUALITY_DIR,
        TESTS_DIR,
        RAW_DIR,
        STAGING_DIR,
        WAREHOUSE_DIR,
        REJECTED_DIR,
        ARCHIVE_DIR,
        LOGS_DIR,
        TMP_DIR,
        INGESTION_LOADERS_DIR,
        INGESTION_CONNECTORS_DIR,
        INGESTION_EXCEL_DIR / "competencias",
        INGESTION_EXCEL_DIR / "monitor",
        INGESTION_EXCEL_DIR / "otros",
        INGESTION_CSV_DIR / "raw_data",
        INGESTION_CSV_DIR / "exports",
        INGESTION_PDF_DIR / "exports",
    ]

    required_dirs.extend(AUDIT_DIR / name for name in _AUDIT_SUBDIRS)
    required_dirs.extend(RAW_DIR / name for name in _DATA_SOURCE_KEYS)
    required_dirs.extend(STAGING_DIR / name for name in _DATA_SOURCE_KEYS)
    required_dirs.extend(WAREHOUSE_DIR / name for name in _WAREHOUSE_TABLE_DIRS)

    for directory in required_dirs:
        directory.mkdir(parents=True, exist_ok=True)


ensure_directories()
