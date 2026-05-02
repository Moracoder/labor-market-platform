"""duplicate_detector processing step."""
import pandas as pd


class DuplicateDetector:
    def __init__(self):
        pass

    def find_duplicates(
        self,
        df: pd.DataFrame,
        subset: list[str] | None = None,
        keep: str | bool = "first"
    ) -> pd.DataFrame:
        df = df.copy()

        duplicate_mask = df.duplicated(subset=subset, keep=keep)
        duplicates = df[duplicate_mask].copy()

        return duplicates.reset_index(drop=True)

    def remove_duplicates(
        self,
        df: pd.DataFrame,
        subset: list[str] | None = None,
        keep: str = "first"
    ) -> pd.DataFrame:
        df = df.copy()
        deduplicated_df = df.drop_duplicates(subset=subset, keep=keep)
        return deduplicated_df.reset_index(drop=True)

    def get_duplicate_summary(
        self,
        df: pd.DataFrame,
        subset: list[str] | None = None
    ) -> dict:
        total_rows = len(df)
        duplicate_rows = df.duplicated(subset=subset, keep=False).sum()
        unique_rows = total_rows - self.find_duplicates(df, subset=subset, keep="first").shape[0]

        return {
            "total_rows": total_rows,
            "duplicate_rows": int(duplicate_rows),
            "unique_rows_after_first_keep": int(unique_rows)
        }

    def split_unique_and_duplicates(
        self,
        df: pd.DataFrame,
        subset: list[str] | None = None,
        keep: str = "first"
    ) -> tuple[pd.DataFrame, pd.DataFrame]:
        df = df.copy()

        duplicate_mask_all = df.duplicated(subset=subset, keep=False)
        duplicates_df = df[duplicate_mask_all].copy()

        unique_df = df.drop_duplicates(subset=subset, keep=keep).copy()

        return (
            unique_df.reset_index(drop=True),
            duplicates_df.reset_index(drop=True)
        )