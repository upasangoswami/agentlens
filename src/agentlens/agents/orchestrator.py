"""Top-level orchestrator that coordinates specialist agents."""

from __future__ import annotations

from typing import Any

import pandas as pd

from agentlens.agents.anomaly import AnomalyAgent
from agentlens.agents.profiler import ProfilerAgent
from agentlens.agents.remediation import RemediationAgent
from agentlens.agents.schema import SchemaAgent
from agentlens.profilers.data_profiler import ProfileReport


class AssessmentReport:
    """Structured output from a full data quality assessment."""

    def __init__(
        self,
        *,
        profile: ProfileReport,
        schema: dict[str, Any],
        anomalies: dict[str, Any],
        issues: list[dict[str, Any]],
        remediations: dict[str, Any],
    ) -> None:
        self.profile = profile
        self.schema = schema
        self.anomalies = anomalies
        self.issues = issues
        self.remediations = remediations

    def to_dict(self) -> dict[str, Any]:
        return {
            "summary": {
                "row_count": self.profile.row_count,
                "column_count": self.profile.column_count,
                "issue_count": len(self.issues),
            },
            "profile": self.profile.to_dict(),
            "schema": self.schema,
            "anomalies": self.anomalies,
            "issues": self.issues,
            "remediations": self.remediations,
        }


class OrchestratorAgent:
    """Plans and runs specialist agents, then synthesizes a unified report."""

    def __init__(self) -> None:
        self._profiler = ProfilerAgent()
        self._schema = SchemaAgent()
        self._anomaly = AnomalyAgent()
        self._remediation = RemediationAgent()

    def assess(self, df: pd.DataFrame) -> AssessmentReport:
        profile = self._profiler.run(df)
        schema = self._schema.run(df)
        anomalies = self._anomaly.run(df)
        issues = self._derive_issues(profile, anomalies)
        remediations = self._remediation.run(df, issues)
        return AssessmentReport(
            profile=profile,
            schema=schema,
            anomalies=anomalies,
            issues=issues,
            remediations=remediations,
        )

    def _derive_issues(
        self,
        profile: ProfileReport,
        anomalies: dict[str, Any],
    ) -> list[dict[str, Any]]:
        issues: list[dict[str, Any]] = []

        for column, null_count in profile.null_counts.items():
            if null_count == 0:
                continue
            severity = "high" if null_count / max(profile.row_count, 1) > 0.3 else "medium"
            issues.append(
                {
                    "type": "missing_values",
                    "severity": severity,
                    "column": column,
                    "description": f"{null_count} missing values in '{column}'",
                }
            )

        for finding in anomalies.get("outlier_findings", []):
            issues.append(
                {
                    "type": "outliers",
                    "severity": "medium",
                    "column": finding["column"],
                    "description": (
                        f"{finding['outlier_count']} outliers in '{finding['column']}'"
                    ),
                }
            )

        return issues
