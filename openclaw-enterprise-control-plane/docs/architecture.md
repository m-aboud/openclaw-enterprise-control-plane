# Architecture

The control plane is designed around a simple enterprise principle:

> Agents should not directly execute tools in production. They should operate through a governed control plane.

## Layers

### 1. Request Intake

The user submits a natural-language request such as an incident, deployment review, or operational task.

### 2. Planner

The Planner Agent converts the request into an explicit workflow plan.

### 3. Specialist Agents

Specialist agents collect evidence and produce findings:

- Security Agent
- Compliance Agent
- Observability Agent
- Deployment Agent

### 4. Policy Engine

The Policy Engine evaluates findings against governance rules.

Possible decisions:

- `APPROVED`
- `REQUIRE_APPROVAL`
- `BLOCKED`

### 5. Executor

The Executor Agent performs only approved actions. In this demo, execution is simulated in dry-run mode.

### 6. Audit Trail

Every major step is recorded as an audit event.

---

## Design goals

- Safe-by-default automation
- Separation of duties
- Human approval for risky actions
- Deterministic demo behavior
- Clear extension path toward real MCP servers
- OpenClaw-compatible agent instructions
