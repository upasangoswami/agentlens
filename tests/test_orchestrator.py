"""Tests for the orchestrator agent."""

from __future__ import annotations

import pandas as pd

from agentlens.agents.orchestrator import OrchestratorAgent


def test_assess_returns_structured_report() -> None:
    df = pd.DataFrame(
        {
            "id": [1, 2, 3],
            "value": [10.0, None, 1000.0],
        }
    )
    report = OrchestratorAgent().assess(df)
    data = report.to_dict()
    assert data["summary"]["row_count"] == 3
    assert data["summary"]["issue_count"] >= 1
    assert "remediations" in data
