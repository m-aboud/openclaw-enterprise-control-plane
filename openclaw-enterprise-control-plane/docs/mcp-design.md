# MCP-Style Tool Design

This project uses MCP-style tool contracts to demonstrate how agents can interact with enterprise systems safely.

## Tool contract fields

Each tool includes:

- `name`
- `description`
- `input_schema`
- `output_schema`
- `read_only`
- `handler`

## Included mock tools

| Tool | Purpose |
|---|---|
| `metrics.read` | Reads mock service/database telemetry |
| `change.inspect` | Reviews change text for risk signals |
| `security.events` | Returns mock security events |
| `runbook.fetch` | Returns operational runbook steps |
| `executor.simulate` | Simulates dry-run execution |

## Why mock tools?

The repo is intended to be immediately runnable by reviewers. Mock tools show the architecture without requiring real credentials for GitHub, Grafana, Kubernetes, or cloud providers.

## Extension path

Replace mock handlers with real MCP server adapters:

- GitHub MCP
- Kubernetes MCP
- Prometheus/Grafana MCP
- PostgreSQL MCP
- Jira MCP
- ServiceNow MCP
- Terraform Cloud MCP
