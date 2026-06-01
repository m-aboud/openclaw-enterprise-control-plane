from __future__ import annotations

from .agents import ComplianceAgent, DeploymentAgent, ExecutorAgent, ObservabilityAgent, PlannerAgent, SecurityAgent
from .agents.risk import RiskAgent
from .audit import AuditTrail
from .models import AgentFinding, ControlPlaneReport, Decision, UserRequest
from .policy import PolicyEngine
from .tools.mock_mcp_tools import build_default_registry


class EnterpriseControlPlane:
    """Coordinates agents, tools, policies, execution gates, and audit trail."""

    def __init__(self) -> None:
        self.audit = AuditTrail()
        self.registry = build_default_registry()
        self.policy = PolicyEngine()
        self.agents = [
            PlannerAgent(self.registry, self.audit),
            SecurityAgent(self.registry, self.audit),
            ComplianceAgent(self.registry, self.audit),
            ObservabilityAgent(self.registry, self.audit),
            DeploymentAgent(self.registry, self.audit),
        ]
        self.risk_agent = RiskAgent()
        self.executor = ExecutorAgent(self.registry, self.audit)

    def handle(self, request: UserRequest) -> ControlPlaneReport:
        self.audit.record("Control Plane", "request_received", workflow=request.workflow_type.value)
        findings: list[AgentFinding] = []
        for agent in self.agents:
            findings.append(agent.analyze(request))

        risk_finding = self.risk_agent.score(findings)
        findings.append(risk_finding)
        self.audit.record("Risk Agent", "score_workflow", decision=risk_finding.risk.value)

        policy_result = self.policy.evaluate(request, findings)
        self.audit.record("Policy Engine", "evaluate", decision=policy_result.decision.value, rules=policy_result.rule_ids)

        executor_result = self.executor.execute(policy_result, action="controlled_remediation")
        recommended_actions = self._recommended_actions(findings, policy_result.decision)
        recommended_actions.append(str(executor_result["message"]))

        summary = self._summary(policy_result.decision, policy_result.risk.value)
        return ControlPlaneReport(
            request=request,
            decision=policy_result.decision,
            risk=policy_result.risk,
            summary=summary,
            findings=findings,
            policy_result=policy_result,
            recommended_actions=recommended_actions,
            audit_events=self.audit.events,
        )

    def _recommended_actions(self, findings: list[AgentFinding], decision: Decision) -> list[str]:
        actions: list[str] = []
        for finding in findings:
            for rec in finding.recommendations:
                if rec not in actions:
                    actions.append(rec)
        if decision == Decision.BLOCKED:
            actions.insert(0, "Do not proceed until blocking risk is removed.")
        elif decision == Decision.REQUIRE_APPROVAL:
            actions.insert(0, "Route workflow to human approver with evidence package.")
        else:
            actions.insert(0, "Proceed with dry-run execution and monitor guardrails.")
        return actions

    def _summary(self, decision: Decision, risk: str) -> str:
        if decision == Decision.BLOCKED:
            return f"Control plane blocked the workflow because risk is {risk}."
        if decision == Decision.REQUIRE_APPROVAL:
            return f"Control plane requires human approval before execution because risk is {risk}."
        return f"Control plane approved the workflow with risk level {risk}."
