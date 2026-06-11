"""Profiling tools used by agents and the MCP server."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from agentlens.profilers.data_profiler import DataProfiler

_profiler = DataProfiler()


def load_dataframe(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix == ".parquet":
        return pd.read_parquet(path)
    msg = f"Unsupported file format: {suffix}. Use .csv or .parquet."
    raise ValueError(msg)


def profile_dataset(path: str | Path) -> dict[str, Any]:
    """Load a dataset and return a statistical profile."""
    df = load_dataframe(path)
    return _profiler.profile(df).to_dict()


def describe_column(df: pd.DataFrame, column: str) -> dict[str, Any]:
    """Return descriptive statistics for a single column."""
    if column not in df.columns:
        msg = f"Column '{column}' not found. Available: {list(df.columns)}"
        raise KeyError(msg)

    series = df[column]
    result: dict[str, Any] = {
        "column": column,
        "dtype": str(series.dtype),
        "count": int(series.count()),
        "null_count": int(series.isna().sum()),
        "unique_count": int(series.nunique(dropna=True)),
    }

    if pd.api.types.is_numeric_dtype(series):
        clean = series.dropna()
        if not clean.empty:
            result.update(
                {
                    "mean": float(clean.mean()),
                    "std": float(clean.std(ddof=0)) if len(clean) > 1 else 0.0,
                    "min": float(clean.min()),
                    "max": float(clean.max()),
                }
            )
    else:
        result["top_values"] = series.value_counts(dropna=True).head(5).to_dict()

    return result


def check_nulls(df: pd.DataFrame, column: str | None = None) -> dict[str, Any]:
    """Report null counts for one column or the entire dataset."""
    if column is not None:
        if column not in df.columns:
            msg = f"Column '{column}' not found."
            raise KeyError(msg)
        null_count = int(df[column].isna().sum())
        return {
            "column": column,
            "null_count": null_count,
            "row_count": len(df),
            "null_pct": null_count / max(len(df), 1) * 100,
        }

    null_counts = {str(col): int(df[col].isna().sum()) for col in df.columns}
    return {
        "row_count": len(df),
        "null_counts": null_counts,
        "columns_with_nulls": [c for c, n in null_counts.items() if n > 0],
    }


def detect_outliers(df: pd.DataFrame, column: str, iqr_multiplier: float = 1.5) -> dict[str, Any]:
    """Detect outliers in a numeric column using the IQR method."""
    if column not in df.columns:
        msg = f"Column '{column}' not found."
        raise KeyError(msg)

    series = df[column].dropna()
    if not pd.api.types.is_numeric_dtype(series):
        msg = f"Column '{column}' is not numeric."
        raise TypeError(msg)

    if series.empty:
        return {
            "column": column,
            "outlier_count": 0,
            "lower_bound": None,
            "upper_bound": None,
            "outlier_values": [],
        }

    q1 = float(series.quantile(0.25))
    q3 = float(series.quantile(0.75))
    iqr = q3 - q1
    lower = q1 - iqr_multiplier * iqr
    upper = q3 + iqr_multiplier * iqr
    mask = (series < lower) | (series > upper)
    outliers = series[mask]

    return {
        "column": column,
        "outlier_count": int(mask.sum()),
        "lower_bound": lower,
        "upper_bound": upper,
        "outlier_values": outliers.head(10).tolist(),
    }
