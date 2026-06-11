"""End-to-end mini prototype: load data, assess quality, print structured JSON."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

from agentlens.agents.orchestrator import OrchestratorAgent

SAMPLE_PATH = Path(__file__).parent / "sample_data" / "employees.csv"


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLE_PATH
    df = pd.read_csv(path)
    report = OrchestratorAgent().assess(df)
    print(json.dumps(report.to_dict(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
