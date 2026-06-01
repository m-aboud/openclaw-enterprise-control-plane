from __future__ import annotations

from ..models import AgentFinding, Evidence, RiskLevel, UserRequest, WorkflowType
from .base import Agent


class ComplianceAgent(Agent):
    name = "Compliance Agent"

    def analyze(self, request: UserRequest) -> AgentFinding:
        text = request.description.lower()
        self.audit.record(self.name, "check_governance_evidence")

        missing: list[str] = []
        if request.workflow_type == WorkflowType.CHANGE and "approval" not in text:
            missing.append("change approval")
        if request.workflow_type == WorkflowType.CHANGE and "rollback" not in text:
            missing.append("rollback plan")
        if request.environment == "production" and "evidence" not in text:
            missing.append("implementation evidence")

        risk = RiskLevel.MEDIUM if missing else RiskLevel.LOW
        if len(missing) >= 2:
            risk = RiskLevel.HIGH

        summary = "Required governance evidence is complete." if not missing else f"Missing governance evidence: {', '.join(missing)}."
        recommendations = [] if not missing else [f"Provide {item}." for item in missing]

        return AgentFinding(
            agent=self.name,
            risk=risk,
            summary=summary,
            evidence=[Evidence(source="governance.check", summary=summary, details={"missing": missing})],
            recommendations=recommendations,
        )
