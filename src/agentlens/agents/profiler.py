"""Statistical and schema profiling agents."""

from __future__ import annotations

from typing import Any

import pandas as pd

from agentlens.profilers.data_profiler import DataProfiler, ProfileReport
from agentlens.tools.profiling import describe_column, check_nulls, detect_outliers


class ProfilerAgent:
    """Runs statistical profiling over a dataset."""

    def __init__(self, profiler: DataProfiler | None = None) -> None:
        self._profiler = profiler or DataProfiler()

    def run(self, df: pd.DataFrame) -> ProfileReport:
        return self._profiler.profile(df)

    def describe_column(self, df: pd.DataFrame, column: str) -> dict[str, Any]:
        return describe_column(df, column)

    def check_nulls(self, df: pd.DataFrame, column: str | None = None) -> dict[str, Any]:
        return check_nulls(df, column)

    def detect_outliers(self, df: pd.DataFrame, column: str) -> dict[str, Any]:
        return detect_outliers(df, column)
