from __future__ import annotations

from ..models import AgentFinding, Evidence, RiskLevel
from ..policy import RISK_ORDER


class RiskAgent:
    name = "Risk Agent"

    def score(self, findings: list[AgentFinding]) -> AgentFinding:
        risk = max((finding.risk for finding in findings), key=lambda r: RISK_ORDER[r], default=RiskLevel.LOW)
        high_findings = [f.agent for f in findings if RISK_ORDER[f.risk] >= RISK_ORDER[RiskLevel.HIGH]]
        summary = "Overall workflow risk is acceptable." if risk in {RiskLevel.LOW, RiskLevel.MEDIUM} else f"High-risk signals from: {', '.join(high_findings)}."
        recommendations = []
        if risk in {RiskLevel.HIGH, RiskLevel.CRITICAL}:
            recommendations = [
                "Require human approval before execution.",
                "Prefer reversible remediation and collect evidence before change.",
            ]
        return AgentFinding(
            agent=self.name,
            risk=risk,
            summary=summary,
            evidence=[Evidence(source="risk.score", summary=f"Max risk={risk.value}", details={"high_risk_agents": high_findings})],
            recommendations=recommendations,
        )
