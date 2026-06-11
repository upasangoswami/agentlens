"""Semantic anomaly detection agent (stub for Week 5)."""

from __future__ import annotations

from typing import Any

import pandas as pd

from agentlens.tools.profiling import detect_outliers


class AnomalyAgent:
    """Finds statistical and semantic anomalies."""

    def run(self, df: pd.DataFrame) -> dict[str, Any]:
        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        outliers: list[dict[str, Any]] = []
        for column in numeric_cols:
            result = detect_outliers(df, column)
            if result["outlier_count"] > 0:
                outliers.append(result)
        return {"numeric_columns_checked": len(numeric_cols), "outlier_findings": outliers}
