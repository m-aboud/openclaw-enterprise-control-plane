from __future__ import annotations

from ..models import AgentFinding, Evidence, RiskLevel, UserRequest, WorkflowType
from .base import Agent


class ObservabilityAgent(Agent):
    name = "Observability Agent"

    def analyze(self, request: UserRequest) -> AgentFinding:
        target = "database" if any(word in request.description.lower() for word in ["db", "database", "postgres", "sql"]) else "api"
        metrics = self.registry.call("metrics.read", {"target": target})
        self.audit.record(self.name, "read_metrics", tool="metrics.read", target=target)

        risk = RiskLevel.LOW
        summary = "Telemetry appears healthy."
        recommendations = ["Continue monitoring service SLOs."]

        if metrics.get("status") == "degraded":
            risk = RiskLevel.HIGH if request.workflow_type == WorkflowType.INCIDENT else RiskLevel.MEDIUM
            summary = f"{target.upper()} telemetry is degraded."
            recommendations = [
                "Correlate degradation with recent deployments or configuration changes.",
                "Collect p95 latency, error rate, and saturation evidence before remediation.",
            ]

        if int(metrics.get("connections_used_pct", 0)) >= 95:
            risk = RiskLevel.HIGH
            summary = "Database connection saturation detected."
            recommendations = [
                "Check application connection pool settings.",
                "Prepare rollback or controlled pool tuning after approval.",
            ]

        return AgentFinding(
            agent=self.name,
            risk=risk,
            summary=summary,
            evidence=[Evidence(source="metrics.read", summary="Metrics retrieved from mock telemetry source.", details=metrics)],
            recommendations=recommendations,
        )
