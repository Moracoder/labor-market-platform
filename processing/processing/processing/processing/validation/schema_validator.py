"""schema_validator processing step."""
from dataclasses import dataclass, field
from typing import List, Dict
import pandas as pd


@dataclass
class ValidationResult:
    is_valid: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    detected_columns: List[str] = field(default_factory=list)
    missing_required_columns: List[str] = field(default_factory=list)
    extra_columns: List[str] = field(default_factory=list)


class SchemaValidator:
    def __init__(self, schema_config: Dict[str, Dict[str, List[str]]] | None = None):
        self.schema_config = schema_config or {}

    def normalize_columns(self, columns: List[str]) -> List[str]:
        return [str(col).strip().lower().replace(" ", "_") for col in columns]

    def validate_required_columns(
        self,
        df: pd.DataFrame,
        required_columns: List[str]
    ) -> ValidationResult:
        detected_columns = self.normalize_columns(df.columns.tolist())
        normalized_required = self.normalize_columns(required_columns)

        missing = [col for col in normalized_required if col not in detected_columns]
        extra = [col for col in detected_columns if col not in normalized_required]

        errors = []
        warnings = []

        if missing:
            errors.append(f"Faltan columnas requeridas: {missing}")

        return ValidationResult(
            is_valid=len(missing) == 0,
            errors=errors,
            warnings=warnings,
            detected_columns=detected_columns,
            missing_required_columns=missing,
            extra_columns=extra,
        )

    def validate_schema_by_source(
        self,
        df: pd.DataFrame,
        source_name: str
    ) -> ValidationResult:
        source_schema = self.schema_config.get(source_name, {})
        required_columns = source_schema.get("required_columns", [])
        optional_columns = source_schema.get("optional_columns", [])

        detected_columns = self.normalize_columns(df.columns.tolist())
        normalized_required = self.normalize_columns(required_columns)
        normalized_optional = self.normalize_columns(optional_columns)

        allowed_columns = set(normalized_required + normalized_optional)

        missing = [col for col in normalized_required if col not in detected_columns]
        extra = [col for col in detected_columns if col not in allowed_columns]

        errors = []
        warnings = []

        if missing:
            errors.append(
                f"[{source_name}] Faltan columnas requeridas: {missing}"
            )

        if extra:
            warnings.append(
                f"[{source_name}] Columnas no mapeadas en el esquema: {extra}"
            )

        return ValidationResult(
            is_valid=len(missing) == 0,
            errors=errors,
            warnings=warnings,
            detected_columns=detected_columns,
            missing_required_columns=missing,
            extra_columns=extra,
        )