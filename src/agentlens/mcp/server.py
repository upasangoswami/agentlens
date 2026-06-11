"""MCP server exposing AgentLens data quality tools."""

from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from agentlens.tools.profiling import check_nulls as _check_nulls_df
from agentlens.tools.profiling import profile_dataset

mcp = FastMCP("AgentLens")


@mcp.tool()
def profile_dataset_tool(path: str) -> dict[str, Any]:
    """Profile a CSV or Parquet dataset and return statistical summary."""
    return profile_dataset(path)


@mcp.tool()
def check_nulls(path: str, column: str | None = None) -> dict[str, Any]:
    """Check null counts for a dataset file, optionally scoped to one column."""
    from agentlens.tools.profiling import load_dataframe

    df = load_dataframe(path)
    return _check_nulls_df(df, column)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
