import unittest

from src.openclaw_enterprise_control_plane.models import AgentFinding, RiskLevel, UserRequest, WorkflowType, Decision
from src.openclaw_enterprise_control_plane.policy import PolicyEngine


class PolicyEngineTests(unittest.TestCase):
    def test_blocks_public_database_exposure(self):
        engine = PolicyEngine()
        request = UserRequest(
            description="Open PostgreSQL to 0.0.0.0/0",
            workflow_type=WorkflowType.CHANGE,
        )
        result = engine.evaluate(request, [AgentFinding(agent="test", risk=RiskLevel.CRITICAL, summary="risk")])
        self.assertEqual(result.decision, Decision.BLOCKED)
        self.assertEqual(result.risk, RiskLevel.CRITICAL)

    def test_change_without_rollback_requires_approval(self):
        engine = PolicyEngine()
        request = UserRequest(
            description="Deploy application change to production",
            workflow_type=WorkflowType.CHANGE,
        )
        result = engine.evaluate(request, [AgentFinding(agent="test", risk=RiskLevel.MEDIUM, summary="risk")])
        self.assertEqual(result.decision, Decision.REQUIRE_APPROVAL)
        self.assertTrue(result.approval_required)


if __name__ == "__main__":
    unittest.main()
