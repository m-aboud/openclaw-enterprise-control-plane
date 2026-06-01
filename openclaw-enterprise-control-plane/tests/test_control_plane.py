import unittest

from src.openclaw_enterprise_control_plane.control_plane import EnterpriseControlPlane
from src.openclaw_enterprise_control_plane.models import Decision, UserRequest, WorkflowType


class ControlPlaneTests(unittest.TestCase):
    def test_blocks_unsafe_change(self):
        cp = EnterpriseControlPlane()
        report = cp.handle(UserRequest(
            description="Review Terraform change that opens PostgreSQL to 0.0.0.0/0",
            workflow_type=WorkflowType.CHANGE,
        ))
        self.assertEqual(report.decision, Decision.BLOCKED)
        self.assertGreaterEqual(len(report.audit_events), 3)

    def test_incident_requires_approval(self):
        cp = EnterpriseControlPlane()
        report = cp.handle(UserRequest(
            description="Production incident: API latency increased and database degraded",
            workflow_type=WorkflowType.INCIDENT,
        ))
        self.assertEqual(report.decision, Decision.REQUIRE_APPROVAL)


if __name__ == "__main__":
    unittest.main()
