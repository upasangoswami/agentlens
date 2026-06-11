"""Tests for DataProfiler."""

from __future__ import annotations

import pandas as pd
import pytest
from hypothesis import given
from hypothesis import strategies as st

from agentlens.profilers.data_profiler import DataProfiler


@pytest.fixture
def profiler() -> DataProfiler:
    return DataProfiler()


@pytest.fixture
def sample_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "id": [1, 2, 3, 4, 5],
            "name": ["Alice", "Bob", None, "Diana", "Eve"],
            "age": [30, 25, 45, 28, 35],
            "score": [88.5, 92.0, 75.5, None, 90.0],
        }
    )


def test_profile_row_and_column_counts(profiler: DataProfiler, sample_df: pd.DataFrame) -> None:
    report = profiler.profile(sample_df)
    assert report.row_count == 5
    assert report.column_count == 4


def test_profile_null_counts(profiler: DataProfiler, sample_df: pd.DataFrame) -> None:
    report = profiler.profile(sample_df)
    assert report.null_counts["name"] == 1
    assert report.null_counts["score"] == 1
    assert report.null_counts["id"] == 0


def test_profile_cardinality(profiler: DataProfiler, sample_df: pd.DataFrame) -> None:
    report = profiler.profile(sample_df)
    assert report.cardinality["id"] == 5
    assert report.cardinality["name"] == 4


def test_profile_numeric_stats(profiler: DataProfiler, sample_df: pd.DataFrame) -> None:
    report = profiler.profile(sample_df)
    assert report.numeric_stats["age"]["min"] == 25.0
    assert report.numeric_stats["age"]["max"] == 45.0
    assert report.numeric_stats["score"]["mean"] == pytest.approx(86.5)


def test_empty_dataframe(profiler: DataProfiler) -> None:
    df = pd.DataFrame({"a": pd.Series(dtype="float64"), "b": pd.Series(dtype="object")})
    report = profiler.profile(df)
    assert report.row_count == 0
    assert report.column_count == 2
    assert report.null_counts == {"a": 0, "b": 0}


def test_single_row(profiler: DataProfiler) -> None:
    df = pd.DataFrame({"x": [42]})
    report = profiler.profile(df)
    assert report.row_count == 1
    assert report.numeric_stats["x"]["std"] == 0.0


def test_all_null_column(profiler: DataProfiler) -> None:
    df = pd.DataFrame({"x": [float("nan"), float("nan"), float("nan")]})
    report = profiler.profile(df)
    assert report.null_counts["x"] == 3
    assert report.cardinality["x"] == 0
    assert report.numeric_stats["x"]["mean"] is None


@given(
    st.lists(
        st.one_of(st.none(), st.floats(allow_nan=False, allow_infinity=False)),
        min_size=0,
        max_size=100,
    )
)
def test_null_count_never_exceeds_row_count(values: list) -> None:
    df = pd.DataFrame({"col": values})
    report = DataProfiler().profile(df)
    assert report.null_counts["col"] <= report.row_count
