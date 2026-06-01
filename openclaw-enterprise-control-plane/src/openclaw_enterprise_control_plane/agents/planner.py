from __future__ import annotations

from ..models import AgentFinding, Evidence, RiskLevel, UserRequest, WorkflowType
from .base import Agent


class PlannerAgent(Agent):
    name = "Planner Agent"

    def analyze(self, request: UserRequest) -> AgentFinding:
        self.audit.record(self.name, "create_workflow_plan", workflow=request.workflow_type.value)
        steps = ["classify intent", "collect evidence", "run policy checks", "produce decision report"]
        if request.workflow_type == WorkflowType.CHANGE:
            steps.insert(2, "inspect change risk")
        if request.workflow_type == WorkflowType.INCIDENT:
            steps.insert(2, "correlate telemetry and runbook evidence")
        return AgentFinding(
            agent=self.name,
            risk=RiskLevel.LOW,
            summary="Generated controlled workflow plan with policy gate before execution.",
            evidence=[Evidence(source="workflow.plan", summary=" -> ".join(steps), details={"steps": steps})],
            recommendations=["Do not execute write actions until policy evaluation completes."],
        )
