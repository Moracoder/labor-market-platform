"""column_cleaner processing step."""
import re
import unicodedata
import pandas as pd


class ColumnCleaner:
    def __init__(self):
        pass

    def _remove_accents(self, text: str) -> str:
        text = unicodedata.normalize("NFKD", text)
        return "".join(char for char in text if not unicodedata.combining(char))

    def _normalize_column_name(self, column_name: str) -> str:
        column_name = str(column_name).strip().lower()
        column_name = self._remove_accents(column_name)
        column_name = re.sub(r"[^\w\s]", "", column_name)
        column_name = re.sub(r"\s+", "_", column_name)
        column_name = re.sub(r"_+", "_", column_name)
        return column_name.strip("_")

    def clean_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df.columns = [self._normalize_column_name(col) for col in df.columns]
        return df

    def get_column_mapping(self, df: pd.DataFrame) -> dict:
        original_columns = list(df.columns)
        cleaned_columns = [self._normalize_column_name(col) for col in original_columns]

        return {
            "original_to_cleaned": dict(zip(original_columns, cleaned_columns)),
            "cleaned_columns": cleaned_columns,
        }

    def rename_columns_by_mapping(
        self,
        df: pd.DataFrame,
        custom_mapping: dict
    ) -> pd.DataFrame:
        df = df.copy()
        normalized_mapping = {
            self._normalize_column_name(k): v for k, v in custom_mapping.items()
        }

        cleaned_columns = []
        for col in df.columns:
            normalized_col = self._normalize_column_name(col)
            cleaned_columns.append(normalized_mapping.get(normalized_col, normalized_col))

        df.columns = cleaned_columns
        return df