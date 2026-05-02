from pathlib import Path
import json
import pandas as pd

from core.config.paths import RAW_DIR, STAGING_DIR, ensure_directories
from ingestion.connectors.excel_loader import ExcelLoader
from ingestion.connectors.csv_loader import CSVLoader
from ingestion.connectors.pdf_loader import PDFLoader
from processing.validation.schema_validator import SchemaValidator
from processing.loading.staging_loader import StagingLoader
from processing.normalization.text_normalizer import TextNormalizer
from processing.transformation.wide_to_long_transformer import WideToLongTransformer
from processing.deduplication.duplicate_detector import DuplicateDetector



class RawToStagingOrchestrator:
    def __init__(self):
        ensure_directories()
        self.excel_loader = ExcelLoader()
        self.csv_loader = CSVLoader()
        self.pdf_loader = PDFLoader()

    def validate_dataframe(self, df: pd.DataFrame, file_name: str) -> list[str]:
        errors = []

        if df.empty:
            errors.append(f"{file_name}: el archivo está vacío")

        if df.shape[1] == 0:
            errors.append(f"{file_name}: no tiene columnas")

        return errors

    def process_excel(self, file_path: Path) -> dict:
        result = {
            "file_name": file_path.name,
            "status": "success",
            "errors": [],
            "output_files": [],
        }

        try:
            sheet_names = self.excel_loader.list_sheets(file_path)

            for sheet in sheet_names:
                df = self.excel_loader.load_file(file_path, sheet_name=sheet)
                errors = self.validate_dataframe(df, f"{file_path.name}::{sheet}")

                if errors:
                    result["errors"].extend(errors)
                    result["status"] = "warning"
                    continue

                clean_sheet_name = sheet.lower().replace(" ", "_")
                output_name = f"{file_path.stem}__{clean_sheet_name}.csv"
                output_path = STAGING_DIR / output_name

                df.to_csv(output_path, index=False, encoding="utf-8")
                result["output_files"].append(str(output_path))

        except Exception as e:
            result["status"] = "error"
            result["errors"].append(str(e))

        return result

    def process_csv(self, file_path: Path) -> dict:
        result = {
            "file_name": file_path.name,
            "status": "success",
            "errors": [],
            "output_files": [],
        }

        try:
            df = self.csv_loader.load_file(file_path)
            errors = self.validate_dataframe(df, file_path.name)

            if errors:
                result["errors"].extend(errors)
                result["status"] = "warning"
                return result

            output_name = f"{file_path.stem}.csv"
            output_path = STAGING_DIR / output_name

            df.to_csv(output_path, index=False, encoding="utf-8")
            result["output_files"].append(str(output_path))

        except Exception as e:
            result["status"] = "error"
            result["errors"].append(str(e))

        return result

    def process_pdf(self, file_path: Path) -> dict:
        result = {
            "file_name": file_path.name,
            "status": "success",
            "errors": [],
            "output_files": [],
        }

        try:
            pdf_content = self.pdf_loader.extract_text(file_path)

            if pdf_content["num_pages"] == 0:
                result["status"] = "warning"
                result["errors"].append(f"{file_path.name}: PDF sin páginas")
                return result

            output_name = f"{file_path.stem}.json"
            output_path = STAGING_DIR / output_name

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(pdf_content, f, ensure_ascii=False, indent=2)

            result["output_files"].append(str(output_path))

        except Exception as e:
            result["status"] = "error"
            result["errors"].append(str(e))

        return result

    def run(self) -> list[dict]:
        results = []

        for file_path in RAW_DIR.iterdir():
            if file_path.is_dir():
                continue

            suffix = file_path.suffix.lower()

            if suffix in [".xlsx", ".xls"]:
                results.append(self.process_excel(file_path))
            elif suffix == ".csv":
                results.append(self.process_csv(file_path))
            elif suffix == ".pdf":
                results.append(self.process_pdf(file_path))
            else:
                results.append({
                    "file_name": file_path.name,
                    "status": "skipped",
                    "errors": [f"Extensión no soportada: {suffix}"],
                    "output_files": [],
                })

        return results


if __name__ == "__main__":
    orchestrator = RawToStagingOrchestrator()
    execution_results = orchestrator.run()

    for result in execution_results:
        print(result)