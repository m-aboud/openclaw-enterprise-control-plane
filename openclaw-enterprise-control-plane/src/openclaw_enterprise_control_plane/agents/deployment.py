from __future__ import annotations

from ..models import AgentFinding, Evidence, RiskLevel, UserRequest, WorkflowType
from .base import Agent


class DeploymentAgent(Agent):
    name = "Deployment Agent"

    def analyze(self, request: UserRequest) -> AgentFinding:
        text = request.description.lower()
        if request.workflow_type != WorkflowType.CHANGE:
            self.audit.record(self.name, "skip_change_review", reason="not_change_workflow")
            return AgentFinding(
                agent=self.name,
                risk=RiskLevel.LOW,
                summary="No deployment change review required for this workflow.",
                evidence=[Evidence(source="deployment.review", summary="Skipped; workflow is not change-related.")],
                recommendations=[],
            )

        change = self.registry.call("change.inspect", {"change": request.description})
        self.audit.record(self.name, "inspect_change", tool="change.inspect")
        findings = set(change.get("findings", []))

        risk = RiskLevel.LOW
        recommendations = ["Use staged deployment with health checks and rollback verification."]
        summary = "Deployment change appears low risk."

        if "missing_rollback_plan" in findings:
            risk = RiskLevel.HIGH
            summary = "Deployment change is missing a rollback plan."
            recommendations.append("Add explicit rollback plan before production deployment.")
        if "public_network_exposure" in findings or "database_change" in findings:
            risk = RiskLevel.CRITICAL if "public_network_exposure" in findings else RiskLevel.HIGH
            summary = "Deployment change contains high-risk infrastructure patterns."
            recommendations.append("Require infrastructure and security approval before merge.")

        return AgentFinding(
            agent=self.name,
            risk=risk,
            summary=summary,
            evidence=[Evidence(source="change.inspect", summary="Infrastructure change inspection completed.", details=change)],
            recommendations=recommendations,
        )
