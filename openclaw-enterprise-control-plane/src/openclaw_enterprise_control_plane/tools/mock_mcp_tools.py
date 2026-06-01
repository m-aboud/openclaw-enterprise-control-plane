from __future__ import annotations

from .registry import ToolContract, ToolRegistry


def read_metrics(payload: dict[str, object]) -> dict[str, object]:
    target = str(payload.get("target", "api"))
    if "database" in target or "db" in target or "postgres" in target:
        return {
            "target": target,
            "cpu": 62,
            "memory": 71,
            "connections_used_pct": 98,
            "slow_queries": 42,
            "status": "degraded",
        }
    return {
        "target": target,
        "latency_ms_p95": 4200,
        "error_rate_pct": 3.8,
        "throughput_rps": 120,
        "status": "degraded",
    }


def inspect_change(payload: dict[str, object]) -> dict[str, object]:
    change_text = str(payload.get("change", "")).lower()
    findings: list[str] = []
    if "0.0.0.0/0" in change_text:
        findings.append("public_network_exposure")
    if "postgres" in change_text or "database" in change_text or "db" in change_text:
        findings.append("database_change")
    if "rollback" not in change_text:
        findings.append("missing_rollback_plan")
    if "iam" in change_text and "*" in change_text:
        findings.append("wildcard_iam")
    return {
        "findings": findings,
        "files_changed": ["infra/database.tf", "infra/security-group.tf"],
        "blast_radius": "production",
    }


def query_security_events(payload: dict[str, object]) -> dict[str, object]:
    scope = str(payload.get("scope", "production"))
    return {
        "scope": scope,
        "events": [
            {"severity": "medium", "summary": "Multiple failed admin login attempts from unusual ASN"},
            {"severity": "low", "summary": "New firewall rule change detected"},
        ],
        "critical_alerts": 0,
    }


def fetch_runbook(payload: dict[str, object]) -> dict[str, object]:
    topic = str(payload.get("topic", "incident"))
    if "database" in topic or "db" in topic:
        return {
            "topic": topic,
            "steps": [
                "Confirm DB connection saturation from metrics.",
                "Check recent deployment or connection-pool configuration changes.",
                "Prepare rollback plan before applying production remediation.",
                "Scale read replicas or tune connection pool if rollback is not sufficient.",
            ],
        }
    return {
        "topic": topic,
        "steps": [
            "Collect evidence.",
            "Classify severity.",
            "Identify recent changes.",
            "Recommend reversible remediation.",
        ],
    }


def simulate_executor(payload: dict[str, object]) -> dict[str, object]:
    action = str(payload.get("action", "noop"))
    dry_run = bool(payload.get("dry_run", True))
    return {
        "action": action,
        "dry_run": dry_run,
        "executed": False if dry_run else True,
        "message": "Dry-run execution complete." if dry_run else "Action executed in simulated environment.",
    }


def build_default_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(ToolContract(
        name="metrics.read",
        description="Read service or database metrics from mock Prometheus source.",
        input_schema={"target": "string"},
        output_schema={"status": "string"},
        read_only=True,
        handler=read_metrics,
    ))
    registry.register(ToolContract(
        name="change.inspect",
        description="Inspect infrastructure or application changes for risk signals.",
        input_schema={"change": "string"},
        output_schema={"findings": "array"},
        read_only=True,
        handler=inspect_change,
    ))
    registry.register(ToolContract(
        name="security.events",
        description="Query mock security events for suspicious activity.",
        input_schema={"scope": "string"},
        output_schema={"events": "array"},
        read_only=True,
        handler=query_security_events,
    ))
    registry.register(ToolContract(
        name="runbook.fetch",
        description="Fetch operational runbook guidance.",
        input_schema={"topic": "string"},
        output_schema={"steps": "array"},
        read_only=True,
        handler=fetch_runbook,
    ))
    registry.register(ToolContract(
        name="executor.simulate",
        description="Simulate approved remediation execution.",
        input_schema={"action": "string", "dry_run": "boolean"},
        output_schema={"executed": "boolean"},
        read_only=False,
        handler=simulate_executor,
    ))
    return registry
