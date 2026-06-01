from __future__ import annotations

from .models import AgentFinding, Decision, PolicyResult, RiskLevel, UserRequest, WorkflowType


RISK_ORDER = {
    RiskLevel.LOW: 1,
    RiskLevel.MEDIUM: 2,
    RiskLevel.HIGH: 3,
    RiskLevel.CRITICAL: 4,
}


def max_risk(findings: list[AgentFinding]) -> RiskLevel:
    if not findings:
        return RiskLevel.LOW
    return max((f.risk for f in findings), key=lambda risk: RISK_ORDER[risk])


class PolicyEngine:
    """Small policy engine used to simulate enterprise governance gates."""

    def evaluate(self, request: UserRequest, findings: list[AgentFinding]) -> PolicyResult:
        text = request.description.lower()
        rule_ids: list[str] = []
        risk = max_risk(findings)

        if "0.0.0.0/0" in text and any(word in text for word in ["postgres", "database", "db", "sql"]):
            return PolicyResult(
                decision=Decision.BLOCKED,
                risk=RiskLevel.CRITICAL,
                rule_ids=["SEC-001"],
                reason="Public database exposure detected; control plane blocks unsafe change.",
                approval_required=False,
            )

        if "wildcard" in text and ("admin" in text or "iam" in text):
            return PolicyResult(
                decision=Decision.BLOCKED,
                risk=RiskLevel.CRITICAL,
                rule_ids=["IAM-001"],
                reason="Wildcard administrative permission pattern detected.",
                approval_required=False,
            )

        if request.workflow_type == WorkflowType.CHANGE and "rollback" not in text:
            return PolicyResult(
                decision=Decision.REQUIRE_APPROVAL,
                risk=max(risk, RiskLevel.HIGH, key=lambda r: RISK_ORDER[r]),
                rule_ids=["CHG-001"],
                reason="Production change requires rollback plan and approval evidence.",
                approval_required=True,
            )

        if request.workflow_type == WorkflowType.INCIDENT and risk in {RiskLevel.HIGH, RiskLevel.CRITICAL}:
            return PolicyResult(
                decision=Decision.REQUIRE_APPROVAL,
                risk=risk,
                rule_ids=["OBS-001"],
                reason="High-risk production remediation requires human approval.",
                approval_required=True,
            )

        if risk == RiskLevel.CRITICAL:
            return PolicyResult(
                decision=Decision.BLOCKED,
                risk=risk,
                rule_ids=["GEN-CRITICAL"],
                reason="Critical unmanaged risk detected.",
                approval_required=False,
            )

        if risk == RiskLevel.HIGH:
            return PolicyResult(
                decision=Decision.REQUIRE_APPROVAL,
                risk=risk,
                rule_ids=["GEN-HIGH"],
                reason="High-risk workflow requires approval.",
                approval_required=True,
            )

        return PolicyResult(
            decision=Decision.APPROVED,
            risk=risk,
            rule_ids=[],
            reason="No blocking policy violations detected.",
            approval_required=False,
        )
