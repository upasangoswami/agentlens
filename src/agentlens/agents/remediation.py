"""Remediation suggestions agent (stub for Week 7)."""

from __future__ import annotations

from typing import Any

import pandas as pd

from agentlens.profilers.data_profiler import DataProfiler


class RemediationAgent:
    """Suggests fixes for detected quality issues."""

    def __init__(self, profiler: DataProfiler | None = None) -> None:
        self._profiler = profiler or DataProfiler()

    def run(self, df: pd.DataFrame, findings: list[dict[str, Any]]) -> dict[str, Any]:
        profile = self._profiler.profile(df)
        suggestions: list[dict[str, str]] = []

        for column, null_count in profile.null_counts.items():
            if null_count == 0:
                continue
            pct = null_count / max(profile.row_count, 1) * 100
            if pct > 30:
                strategy = "Consider dropping the column or investigating upstream source."
            elif profile.dtypes.get(column) in {"float64", "int64"}:
                strategy = "Impute with median or flag rows for review."
            else:
                strategy = "Impute with mode or use a dedicated 'unknown' category."
            suggestions.append(
                {
                    "issue": f"{null_count} null values in '{column}' ({pct:.1f}%)",
                    "remediation": strategy,
                }
            )

        for finding in findings:
            if finding.get("type") == "outliers":
                suggestions.append(
                    {
                        "issue": finding.get("description", "Outliers detected"),
                        "remediation": "Cap values at IQR bounds or investigate data entry errors.",
                    }
                )

        return {"suggestion_count": len(suggestions), "suggestions": suggestions}
