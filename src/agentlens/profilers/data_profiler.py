"""Core statistical profiling engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import pandas as pd


@dataclass
class ProfileReport:
    """Statistical summary of a tabular dataset."""

    row_count: int
    column_count: int
    null_counts: dict[str, int]
    dtypes: dict[str, str]
    cardinality: dict[str, int]
    numeric_stats: dict[str, dict[str, float | None]] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "row_count": self.row_count,
            "column_count": self.column_count,
            "null_counts": self.null_counts,
            "dtypes": self.dtypes,
            "cardinality": self.cardinality,
            "numeric_stats": self.numeric_stats,
        }


class DataProfiler:
    """Computes statistical profiles for pandas DataFrames."""

    def profile(self, df: pd.DataFrame) -> ProfileReport:
        if df.empty:
            return ProfileReport(
                row_count=0,
                column_count=len(df.columns),
                null_counts={str(col): 0 for col in df.columns},
                dtypes={str(col): str(df[col].dtype) for col in df.columns},
                cardinality={str(col): 0 for col in df.columns},
            )

        null_counts = {str(col): int(df[col].isna().sum()) for col in df.columns}
        dtypes = {str(col): str(df[col].dtype) for col in df.columns}
        cardinality = {str(col): int(df[col].nunique(dropna=True)) for col in df.columns}
        numeric_stats: dict[str, dict[str, float | None]] = {}

        for col in df.select_dtypes(include="number").columns:
            series = df[col].dropna()
            if series.empty:
                numeric_stats[str(col)] = {
                    "mean": None,
                    "std": None,
                    "min": None,
                    "max": None,
                }
                continue
            numeric_stats[str(col)] = {
                "mean": float(series.mean()),
                "std": float(series.std(ddof=0)) if len(series) > 1 else 0.0,
                "min": float(series.min()),
                "max": float(series.max()),
            }

        return ProfileReport(
            row_count=len(df),
            column_count=len(df.columns),
            null_counts=null_counts,
            dtypes=dtypes,
            cardinality=cardinality,
            numeric_stats=numeric_stats,
        )
