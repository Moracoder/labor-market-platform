"""wide_to_long_transformer processing step."""
import pandas as pd


class WideToLongTransformer:
    def __init__(self):
        pass

    def transform(
        self,
        df: pd.DataFrame,
        id_columns: list[str],
        value_columns: list[str] | None = None,
        variable_name: str = "variable",
        value_name: str = "value",
        drop_nulls: bool = True,
        drop_zero_values: bool = False
    ) -> pd.DataFrame:
        df = df.copy()

        if not all(col in df.columns for col in id_columns):
            missing = [col for col in id_columns if col not in df.columns]
            raise ValueError(
                f"Faltan columnas identificadoras requeridas: {missing}"
            )

        if value_columns is None:
            value_columns = [col for col in df.columns if col not in id_columns]

        missing_value_columns = [col for col in value_columns if col not in df.columns]
        if missing_value_columns:
            raise ValueError(
                f"Faltan columnas de valores requeridas: {missing_value_columns}"
            )

        long_df = pd.melt(
            df,
            id_vars=id_columns,
            value_vars=value_columns,
            var_name=variable_name,
            value_name=value_name
        )

        if drop_nulls:
            long_df = long_df.dropna(subset=[value_name])

        if drop_zero_values:
            long_df = long_df[long_df[value_name] != 0]

        return long_df.reset_index(drop=True)

    def transform_competency_matrix(
        self,
        df: pd.DataFrame,
        id_columns: list[str] | None = None,
        competency_column_name: str = "competencia",
        value_column_name: str = "valor",
        drop_nulls: bool = True,
        drop_zero_values: bool = True
    ) -> pd.DataFrame:
        df = df.copy()

        if id_columns is None:
            possible_id_columns = [
                "area",
                "subarea",
                "ocupacion",
                "cargo",
                "sector",
                "fuente"
            ]
            id_columns = [col for col in possible_id_columns if col in df.columns]

        if not id_columns:
            raise ValueError(
                "No se detectaron columnas identificadoras para transformar la matriz."
            )

        return self.transform(
            df=df,
            id_columns=id_columns,
            variable_name=competency_column_name,
            value_name=value_column_name,
            drop_nulls=drop_nulls,
            drop_zero_values=drop_zero_values
        )

    def add_metadata(
        self,
        df: pd.DataFrame,
        source_name: str | None = None,
        sheet_name: str | None = None,
        file_name: str | None = None
    ) -> pd.DataFrame:
        df = df.copy()

        if source_name is not None:
            df["source_name"] = source_name

        if sheet_name is not None:
            df["sheet_name"] = sheet_name

        if file_name is not None:
            df["file_name"] = file_name

        return df

    def filter_positive_values(
        self,
        df: pd.DataFrame,
        value_column: str = "value",
        positive_values: list = None
    ) -> pd.DataFrame:
        df = df.copy()

        if positive_values is None:
            positive_values = [1, "1", "sí", "si", "x", "X", True]

        if value_column not in df.columns:
            raise ValueError(
                f"La columna '{value_column}' no existe en el dataframe."
            )

        return df[df[value_column].isin(positive_values)].reset_index(drop=True)