"""Load data from PDF exports into staging or domain pipeline."""
from pathlib import Path
from pypdf import PdfReader

from core.config.settings import settings
from core.config.paths import RAW_DIR


class PDFLoader:
    def __init__(self, source_dir: Path = RAW_DIR):
        self.source_dir = Path(source_dir)

    def validate_extension(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".pdf"

    def extract_text(self, file_path: str | Path) -> dict:
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

        if not self.validate_extension(file_path):
            raise ValueError(f"Archivo no válido para PDF: {file_path.name}")

        reader = PdfReader(str(file_path))
        pages_text = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            pages_text.append({
                "page_number": page_number,
                "text": text.strip()
            })

        return {
            "file_name": file_path.name,
            "file_path": str(file_path),
            "num_pages": len(reader.pages),
            "pages": pages_text,
        }

    def extract_from_raw(self, filename: str) -> dict:
        file_path = self.source_dir / filename
        return self.extract_text(file_path)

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