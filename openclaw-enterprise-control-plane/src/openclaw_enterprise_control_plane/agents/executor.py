from __future__ import annotations

from ..audit import AuditTrail
from ..models import Decision, PolicyResult
from ..tools.registry import ToolRegistry


class ExecutorAgent:
    name = "Executor Agent"

    def __init__(self, registry: ToolRegistry, audit: AuditTrail) -> None:
        self.registry = registry
        self.audit = audit

    def execute(self, policy_result: PolicyResult, action: str) -> dict[str, object]:
        if policy_result.decision == Decision.BLOCKED:
            self.audit.record(self.name, "execution_blocked", decision=policy_result.decision.value, reason=policy_result.reason)
            return {"executed": False, "message": "Execution blocked by policy.", "action": action}

        if policy_result.decision == Decision.REQUIRE_APPROVAL:
            self.audit.record(self.name, "execution_waiting_approval", decision=policy_result.decision.value, reason=policy_result.reason)
            return {"executed": False, "message": "Execution requires human approval.", "action": action}

        result = self.registry.call("executor.simulate", {"action": action, "dry_run": True})
        self.audit.record(self.name, "execution_simulated", decision=policy_result.decision.value, tool="executor.simulate")
        return result
