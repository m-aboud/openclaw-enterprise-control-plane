from __future__ import annotations

from ..models import AgentFinding, Evidence, RiskLevel, UserRequest
from .base import Agent


class SecurityAgent(Agent):
    name = "Security Agent"

    def analyze(self, request: UserRequest) -> AgentFinding:
        text = request.description.lower()
        events = self.registry.call("security.events", {"scope": request.environment})
        self.audit.record(self.name, "query_security_events", tool="security.events")

        risk = RiskLevel.LOW
        summary = "No critical security events detected."
        recommendations = ["Continue monitoring security events during workflow execution."]

        if "0.0.0.0/0" in text:
            risk = RiskLevel.CRITICAL
            summary = "Public network exposure pattern detected in requested change."
            recommendations = [
                "Block public exposure to production services.",
                "Restrict source CIDR to approved private ranges or trusted VPN paths.",
            ]
        elif "firewall" in text or "iam" in text or "admin" in text:
            risk = RiskLevel.HIGH
            summary = "Security-sensitive change requires additional review."
            recommendations = ["Attach security approval and verify least-privilege configuration."]

        return AgentFinding(
            agent=self.name,
            risk=risk,
            summary=summary,
            evidence=[Evidence(source="security.events", summary="Security event query completed.", details=events)],
            recommendations=recommendations,
        )
