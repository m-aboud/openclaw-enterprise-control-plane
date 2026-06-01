from __future__ import annotations

import argparse
import json
from pathlib import Path

from .control_plane import EnterpriseControlPlane
from .models import UserRequest, WorkflowType


def infer_workflow_type(description: str) -> WorkflowType:
    text = description.lower()
    if any(word in text for word in ["incident", "latency", "outage", "degraded", "error rate"]):
        return WorkflowType.INCIDENT
    if any(word in text for word in ["terraform", "deploy", "change", "pull request", "release"]):
        return WorkflowType.CHANGE
    return WorkflowType.GENERAL


def run_request(description: str, environment: str = "production") -> str:
    control_plane = EnterpriseControlPlane()
    request = UserRequest(
        description=description,
        workflow_type=infer_workflow_type(description),
        environment=environment,
    )
    report = control_plane.handle(request)
    return report.to_markdown()


def run_demo() -> str:
    scenarios = [
        "Review Terraform change that opens PostgreSQL to 0.0.0.0/0 and increases replicas.",
        "Production incident: API latency increased from 120ms to 4.2s after deployment and database appears degraded.",
    ]
    output: list[str] = []
    for index, scenario in enumerate(scenarios, start=1):
        output.append(f"\n\n--- DEMO SCENARIO {index} ---\n")
        output.append(run_request(scenario))
    return "\n".join(output)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="OpenClaw Enterprise Control Plane demo CLI")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("demo", help="Run deterministic demo scenarios")

    request_parser = subparsers.add_parser("request", help="Run a single request")
    request_parser.add_argument("description", help="Request description")
    request_parser.add_argument("--environment", default="production", help="Target environment")
    request_parser.add_argument("--output", help="Optional markdown output file")

    json_parser = subparsers.add_parser("from-json", help="Run request from JSON file")
    json_parser.add_argument("path", help="Path to JSON file")

    args = parser.parse_args(argv)

    if args.command == "demo" or args.command is None:
        print(run_demo())
        return 0

    if args.command == "request":
        result = run_request(args.description, environment=args.environment)
        if args.output:
            Path(args.output).write_text(result, encoding="utf-8")
        print(result)
        return 0

    if args.command == "from-json":
        payload = json.loads(Path(args.path).read_text(encoding="utf-8"))
        result = run_request(payload["description"], environment=payload.get("environment", "production"))
        print(result)
        return 0

    parser.print_help()
    return 1
