"""staging_loader processing step."""
from pathlib import Path
import json
import pandas as pd

from core.config.paths import STAGING_DIR


class StagingLoader:
    def __init__(self, base_dir: Path = STAGING_DIR):
        self.base_dir = Path(base_dir)

    def _build_target_dir(self, source_name: str, file_type: str) -> Path:
        target_dir = self.base_dir / source_name / file_type
        target_dir.mkdir(parents=True, exist_ok=True)
        return target_dir

    def save_dataframe(
        self,
        df: pd.DataFrame,
        source_name: str,
        output_name: str,
        file_type: str = "tabular"
    ) -> Path:
        target_dir = self._build_target_dir(source_name, file_type)
        output_path = target_dir / output_name

        df.to_csv(output_path, index=False, encoding="utf-8")
        return output_path

    def save_json(
        self,
        data: dict,
        source_name: str,
        output_name: str,
        file_type: str = "document"
    ) -> Path:
        target_dir = self._build_target_dir(source_name, file_type)
        output_path = target_dir / output_name

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return output_path