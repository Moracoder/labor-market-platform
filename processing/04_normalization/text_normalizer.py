"""text_normalizer processing step."""
import re
import unicodedata
import pandas as pd


class TextNormalizer:
    def __init__(self):
        pass

    def remove_accents(self, text: str) -> str:
        text = unicodedata.normalize("NFKD", text)
        return "".join(char for char in text if not unicodedata.combining(char))

    def normalize_text(self, value) -> str:
        if pd.isna(value):
            return ""

        text = str(value).strip()
        text = self.remove_accents(text)
        text = text.lower()
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def normalize_text_keep_case(self, value) -> str:
        if pd.isna(value):
            return ""

        text = str(value).strip()
        text = self.remove_accents(text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def normalize_dataframe_text(
        self,
        df: pd.DataFrame,
        columns: list[str] | None = None,
        keep_case: bool = False
    ) -> pd.DataFrame:
        df = df.copy()

        target_columns = columns if columns else df.select_dtypes(include=["object"]).columns

        for col in target_columns:
            if col in df.columns:
                if keep_case:
                    df[col] = df[col].apply(self.normalize_text_keep_case)
                else:
                    df[col] = df[col].apply(self.normalize_text)

        return df

    def standardize_catalog_values(
        self,
        df: pd.DataFrame,
        column_name: str,
        replacements: dict
    ) -> pd.DataFrame:
        df = df.copy()

        if column_name not in df.columns:
            return df

        normalized_replacements = {
            self.normalize_text(k): v for k, v in replacements.items()
        }

        df[column_name] = df[column_name].apply(
            lambda x: normalized_replacements.get(self.normalize_text(x), x)
        )

        return df