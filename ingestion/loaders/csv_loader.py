"""Load data from CSV sources into staging or domain pipeline."""
from pathlib import Path
import pandas as pd

from core.config.settings import settings
from core.config.paths import RAW_DIR


class CSVLoader:
    def __init__(self, source_dir: Path = RAW_DIR):
        self.source_dir = Path(source_dir)

    def validate_extension(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".csv"

    def load_file(
        self,
        file_path: str | Path,
        separator: str | None = None,
        encoding: str | None = None
    ) -> pd.DataFrame:
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

        if not self.validate_extension(file_path):
            raise ValueError(f"Archivo no válido para CSV: {file_path.name}")

        sep = separator or settings.DEFAULT_CSV_SEPARATOR
        enc = encoding or settings.DEFAULT_ENCODING

        df = pd.read_csv(file_path, sep=sep, encoding=enc)
        return df

    def load_from_raw(
        self,
        filename: str,
        separator: str | None = None,
        encoding: str | None = None
    ) -> pd.DataFrame:
        file_path = self.source_dir / filename
        return self.load_file(file_path, separator=separator, encoding=encoding)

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