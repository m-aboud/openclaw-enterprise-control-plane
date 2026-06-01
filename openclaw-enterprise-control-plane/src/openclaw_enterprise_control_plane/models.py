from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


class RiskLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class Decision(str, Enum):
    APPROVED = "APPROVED"
    REQUIRE_APPROVAL = "REQUIRE_APPROVAL"
    BLOCKED = "BLOCKED"


class WorkflowType(str, Enum):
    INCIDENT = "incident"
    CHANGE = "change"
    GENERAL = "general"


@dataclass(slots=True)
class Evidence:
    source: str
    summary: str
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class UserRequest:
    description: str
    workflow_type: WorkflowType = WorkflowType.GENERAL
    environment: str = "production"
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class AgentFinding:
    agent: str
    risk: RiskLevel
    summary: str
    evidence: list[Evidence] = field(default_factory=list)
    recommendations: list[str] = field(default_factory=list)


@dataclass(slots=True)
class PolicyResult:
    decision: Decision
    risk: RiskLevel
    rule_ids: list[str]
    reason: str
    approval_required: bool


@dataclass(slots=True)
class AuditEvent:
    event_id: str
    timestamp: str
    actor: str
    action: str
    decision: str | None = None
    details: dict[str, Any] = field(default_factory=dict)

    @staticmethod
    def create(actor: str, action: str, decision: str | None = None, **details: Any) -> "AuditEvent":
        return AuditEvent(
            event_id=str(uuid4()),
            timestamp=datetime.now(timezone.utc).isoformat(),
            actor=actor,
            action=action,
            decision=decision,
            details=details,
        )


@dataclass(slots=True)
class ControlPlaneReport:
    request: UserRequest
    decision: Decision
    risk: RiskLevel
    summary: str
    findings: list[AgentFinding]
    policy_result: PolicyResult
    recommended_actions: list[str]
    audit_events: list[AuditEvent]

    def to_markdown(self) -> str:
        lines: list[str] = []
        lines.append(f"# Control Plane Decision Report")
        lines.append("")
        lines.append(f"**Request:** {self.request.description}")
        lines.append(f"**Workflow:** {self.request.workflow_type.value}")
        lines.append(f"**Environment:** {self.request.environment}")
        lines.append(f"**Decision:** {self.decision.value}")
        lines.append(f"**Risk:** {self.risk.value}")
        lines.append("")
        lines.append("## Summary")
        lines.append(self.summary)
        lines.append("")
        lines.append("## Agent Findings")
        for finding in self.findings:
            lines.append(f"### {finding.agent}")
            lines.append(f"- Risk: {finding.risk.value}")
            lines.append(f"- Finding: {finding.summary}")
            if finding.evidence:
                lines.append("- Evidence:")
                for ev in finding.evidence:
                    lines.append(f"  - {ev.source}: {ev.summary}")
            if finding.recommendations:
                lines.append("- Recommendations:")
                for rec in finding.recommendations:
                    lines.append(f"  - {rec}")
            lines.append("")
        lines.append("## Policy Result")
        lines.append(f"- Decision: {self.policy_result.decision.value}")
        lines.append(f"- Risk: {self.policy_result.risk.value}")
        lines.append(f"- Rules: {', '.join(self.policy_result.rule_ids) or 'None'}")
        lines.append(f"- Reason: {self.policy_result.reason}")
        lines.append(f"- Approval Required: {self.policy_result.approval_required}")
        lines.append("")
        lines.append("## Recommended Actions")
        for action in self.recommended_actions:
            lines.append(f"- {action}")
        lines.append("")
        lines.append("## Audit Events")
        for ev in self.audit_events:
            lines.append(f"- `{ev.timestamp}` {ev.actor}::{ev.action} decision={ev.decision or 'n/a'}")
        return "\n".join(lines)
