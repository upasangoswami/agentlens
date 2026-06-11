"""Command-line interface for AgentLens."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

from agentlens.agents.orchestrator import OrchestratorAgent


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentlens",
        description="Agentic AI for automated data quality assessment",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    assess = subparsers.add_parser("assess", help="Run a data quality assessment")
    assess.add_argument("path", type=Path, help="Path to CSV or Parquet file")
    assess.add_argument(
        "--report",
        choices=["json", "text"],
        default="text",
        help="Output format",
    )
    assess.add_argument(
        "--output",
        type=Path,
        help="Write report to file instead of stdout",
    )

    return parser


def _load_dataset(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix == ".parquet":
        return pd.read_parquet(path)
    msg = f"Unsupported format: {suffix}"
    raise ValueError(msg)


def _format_text_report(report_dict: dict) -> str:
    summary = report_dict["summary"]
    lines = [
        "AgentLens Assessment Report",
        "===========================",
        f"Rows: {summary['row_count']}",
        f"Columns: {summary['column_count']}",
        f"Issues found: {summary['issue_count']}",
        "",
        "Issues:",
    ]
    for issue in report_dict["issues"]:
        lines.append(f"  [{issue['severity']}] {issue['description']}")
    lines.append("")
    lines.append("Remediation suggestions:")
    for suggestion in report_dict["remediations"]["suggestions"]:
        lines.append(f"  - {suggestion['issue']}")
        lines.append(f"    → {suggestion['remediation']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "assess":
        df = _load_dataset(args.path)
        report = OrchestratorAgent().assess(df).to_dict()
        output = json.dumps(report, indent=2) if args.report == "json" else _format_text_report(report)

        if args.output:
            args.output.write_text(output)
        else:
            print(output)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
