# OpenClaw Enterprise Control Plane

**OpenClaw-ready enterprise control plane for multi-agent AI operations, policy governance, deployment risk analysis, audit trails, and safe tool execution.**

This repository demonstrates how an enterprise can orchestrate multiple AI agents through a governed control plane instead of allowing agents to directly execute tools without policy, approval, or traceability.

The project is intentionally runnable with **zero external API keys**. It uses deterministic mock MCP-style tools so recruiters and reviewers can clone, run, and inspect the design immediately.

---

## Why this project exists

Most agentic AI demos show one assistant calling one tool. Real enterprises need more:

- Centralized agent orchestration
- Policy gates before tool execution
- Separation of planner, security, compliance, deployment, and executor agents
- Human approval for risky operations
- Audit logs for every decision
- Reproducible incident/change workflows
- MCP-style tool contracts
- OpenClaw-style agent instructions and execution discipline

This project models that control-plane layer.

---

## What it demonstrates

### Core capabilities

- Multi-agent workflow orchestration
- MCP-style tool registry
- Change-risk analysis
- Incident triage
- Policy-as-code style decisions
- Human approval gate simulation
- Audit event generation
- Remediation plan creation
- Deployment safety checks
- OpenClaw-ready `SOUL.md`

### Agent roles

| Agent | Purpose |
|---|---|
| Planner Agent | Converts user intent into a controlled workflow plan |
| Security Agent | Reviews security posture, exposure, IAM, and firewall risks |
| Compliance Agent | Checks governance, approval, and evidence requirements |
| Observability Agent | Reads telemetry and system health signals |
| Deployment Agent | Reviews release/deployment readiness |
| Risk Agent | Computes overall risk score and required gates |
| Executor Agent | Executes only approved safe actions |
| Audit Agent | Records decisions, evidence, and tool calls |

---

## Architecture

```text
User Request
   |
   v
Control Plane
   |
   +--> Planner Agent
   +--> Security Agent
   +--> Compliance Agent
   +--> Observability Agent
   +--> Deployment Agent
   +--> Risk Agent
   |
   v
Policy Gate
   |
   +--> Auto-approve safe action
   +--> Require human approval
   +--> Block unsafe action
   |
   v
Executor Agent
   |
   v
Audit Trail + Decision Report
```

---

## Quick start

### 1. Clone

```bash
git clone https://github.com/m-aboud/openclaw-enterprise-control-plane.git
cd openclaw-enterprise-control-plane
```

### 2. Run the demo

```bash
python -m src.openclaw_enterprise_control_plane demo
```

Expected output:

- Incident control-plane decision
- Change-risk review
- Policy gate result
- Audit event summary
- Recommended remediation plan

### 3. Run tests

```bash
python -m unittest discover -s tests
```

---

## Example scenarios

### Scenario 1: High-risk deployment

Input:

```text
Review Terraform change that opens PostgreSQL to 0.0.0.0/0 and increases replicas.
```

Expected result:

```text
Decision: BLOCKED
Risk: CRITICAL
Reason: Public database exposure detected.
Required action: Restrict source CIDR, attach security approval, add rollback plan.
```

### Scenario 2: Production latency incident

Input:

```text
API latency increased from 120ms to 4.2s after deployment.
```

Expected result:

```text
Decision: REQUIRE_APPROVAL
Risk: HIGH
Root cause hypothesis: Database connection saturation after release.
Recommended action: Roll back release or increase DB pool limits after approval.
```

---

## Repository layout

```text
openclaw-enterprise-control-plane/
├── README.md
├── SOUL.md
├── pyproject.toml
├── Dockerfile
├── .github/workflows/ci.yml
├── config/
│   ├── control-plane.yaml
│   └── policy-rules.yaml
├── docs/
│   ├── architecture.md
│   ├── mcp-design.md
│   ├── security-model.md
│   ├── roadmap.md
│   └── resume-bullet.md
├── examples/
│   ├── change-request.json
│   ├── incident-request.json
│   └── sample-output.md
├── src/openclaw_enterprise_control_plane/
│   ├── __main__.py
│   ├── cli.py
│   ├── control_plane.py
│   ├── models.py
│   ├── policy.py
│   ├── audit.py
│   ├── agents/
│   └── tools/
└── tests/
```

---

## OpenClaw readiness

The project includes:

- `SOUL.md` for agent behavior and execution principles
- `.openclaw/agents/*.md` for role-specific instructions
- `.openclaw/tool-contracts/*.json` for MCP-style tool contracts
- Deterministic workflows that can be mapped into OpenClaw skills/tools

---

## MCP-style design

The tool layer follows MCP-style principles:

- Tools are registered through a central registry
- Each tool has a name, description, input schema, and output contract
- Agents do not directly call arbitrary code
- Control plane decides whether a tool call is allowed
- Audit events capture tool invocation and result summaries

---

## Recruiter-friendly resume bullet

> Built an OpenClaw-ready enterprise AI control plane using Python and MCP-style tool contracts to coordinate planner, security, compliance, observability, deployment, and executor agents for governed incident response, change-risk analysis, policy gating, and auditable remediation workflows.

---

## Tech stack

- Python 3.11+
- OpenClaw-ready agent instructions
- MCP-style tool contracts
- Policy-as-code simulation
- Docker
- GitHub Actions
- Deterministic mock enterprise tools

---

## Roadmap

- Add real MCP server adapters
- Add FastAPI control-plane API
- Add LangGraph/OpenClaw workflow bridge
- Add OPA/Rego policy integration
- Add GitHub PR review integration
- Add Prometheus/Grafana integration
- Add Kubernetes deployment guardrails
- Add human approval UI

---

## License

MIT License
