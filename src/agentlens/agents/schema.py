"""Schema drift and type inference agent (stub for Week 4)."""

from __future__ import annotations

from typing import Any

import pandas as pd


class SchemaAgent:
    """Detects type mismatches and naming inconsistencies."""

    def run(self, df: pd.DataFrame) -> dict[str, Any]:
        columns: list[dict[str, Any]] = []
        for name in df.columns:
            series = df[name]
            columns.append(
                {
                    "name": str(name),
                    "dtype": str(series.dtype),
                    "null_count": int(series.isna().sum()),
                    "sample_values": series.dropna().head(3).tolist(),
                }
            )
        return {"column_count": len(columns), "columns": columns}
