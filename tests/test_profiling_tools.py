"""Tests for profiling tools."""

from __future__ import annotations

import pandas as pd
import pytest

from agentlens.tools.profiling import check_nulls, describe_column, detect_outliers


@pytest.fixture
def df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "age": [20, 25, 30, 35, 100],
            "city": ["A", "B", None, "A", "C"],
        }
    )


def test_describe_column_numeric(df: pd.DataFrame) -> None:
    result = describe_column(df, "age")
    assert result["dtype"].startswith("int")
    assert result["null_count"] == 0
    assert result["mean"] == pytest.approx(42.0)


def test_describe_column_categorical(df: pd.DataFrame) -> None:
    result = describe_column(df, "city")
    assert result["null_count"] == 1
    assert "top_values" in result


def test_describe_column_missing_raises(df: pd.DataFrame) -> None:
    with pytest.raises(KeyError):
        describe_column(df, "missing")


def test_check_nulls_single_column(df: pd.DataFrame) -> None:
    result = check_nulls(df, "city")
    assert result["null_count"] == 1
    assert result["null_pct"] == pytest.approx(20.0)


def test_check_nulls_all_columns(df: pd.DataFrame) -> None:
    result = check_nulls(df)
    assert "city" in result["columns_with_nulls"]


def test_detect_outliers_finds_extreme_value(df: pd.DataFrame) -> None:
    result = detect_outliers(df, "age")
    assert result["outlier_count"] >= 1
    assert 100 in result["outlier_values"]


def test_detect_outliers_non_numeric_raises(df: pd.DataFrame) -> None:
    with pytest.raises(TypeError):
        detect_outliers(df, "city")
