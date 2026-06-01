from __future__ import annotations

from .models import AuditEvent


class AuditTrail:
    """In-memory audit trail for deterministic demos and tests."""

    def __init__(self) -> None:
        self._events: list[AuditEvent] = []

    def record(self, actor: str, action: str, decision: str | None = None, **details: object) -> AuditEvent:
        event = AuditEvent.create(actor=actor, action=action, decision=decision, **details)
        self._events.append(event)
        return event

    @property
    def events(self) -> list[AuditEvent]:
        return list(self._events)
