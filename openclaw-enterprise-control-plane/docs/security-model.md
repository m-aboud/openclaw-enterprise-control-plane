# Security Model

The control plane is designed around conservative automation.

## Safety controls

### 1. Tool allow-list

Agents can only use registered tools.

### 2. Read/write separation

Read-only tools may be auto-approved. Write tools require policy evaluation.

### 3. Policy gates

High-risk workflows require approval. Critical workflows may be blocked.

### 4. Audit trail

Each decision and tool call is recorded.

### 5. Dry-run execution

The default executor uses dry-run mode to avoid unintended production changes.

## Example blocked actions

- Public database exposure
- Wildcard admin permissions
- Destructive production actions without approval

## Example approval-required actions

- Production incident remediation
- Infrastructure changes without rollback plan
- Security-sensitive firewall/IAM changes
