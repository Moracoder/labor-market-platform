"""Load data from Excel sources into staging or domain pipeline."""
from pathlib import Path
import pandas as pd

from core.config.settings import settings
from core.config.paths import RAW_DIR


class ExcelLoader:
    def __init__(self, source_dir: Path = RAW_DIR):
        self.source_dir = Path(source_dir)

    def validate_extension(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in [".xlsx", ".xls"]

    def list_sheets(self, file_path: str | Path) -> list[str]:
        file_path = Path(file_path)

        if not self.validate_extension(file_path):
            raise ValueError(f"Archivo no válido para Excel: {file_path.name}")

        excel_file = pd.ExcelFile(file_path)
        return excel_file.sheet_names

    def load_file(self, file_path: str | Path, sheet_name: str | None = None) -> pd.DataFrame:
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

        if not self.validate_extension(file_path):
            raise ValueError(f"Archivo no válido para Excel: {file_path.name}")

        if sheet_name:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
        else:
            df = pd.read_excel(file_path)

        return df

    def load_from_raw(self, filename: str, sheet_name: str | None = None) -> pd.DataFrame:
        file_path = self.source_dir / filename
        return self.load_file(file_path, sheet_name=sheet_name)

    def get_file_metadata(self, file_path: str | Path) -> dict:
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

        return {
            "file_name": file_path.name,
            "file_path": str(file_path),
            "file_size_bytes": file_path.stat().st_size,
            "extension": file_path.suffix.lower(),
            "allowed_extensions": settings.ALLOWED_EXTENSIONS,
        }