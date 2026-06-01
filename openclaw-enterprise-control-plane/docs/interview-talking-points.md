# Interview Talking Points

## Why I built it

I wanted to show how agentic AI can be used safely in enterprise environments. Instead of building another chatbot, I built a control-plane pattern that coordinates agents, tools, policy, approval gates, and audit trails.

## What makes it enterprise-grade

- Separation of duties across agents
- Policy gate before execution
- Audit trail for every decision
- Read-only vs write tool distinction
- Dry-run execution by default
- Extendable MCP-style tool contracts

## How it maps to OpenClaw

The repo includes `SOUL.md` and agent-specific instruction files. These can be mapped into OpenClaw skills/tools so the control plane behaves consistently across workflows.

## How it maps to MCP

The tool registry models MCP-style tool exposure: each tool has a name, description, schema, and handler. Mock handlers can be replaced with real MCP servers.
