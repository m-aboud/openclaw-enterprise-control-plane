from __future__ import annotations

from abc import ABC, abstractmethod

from ..audit import AuditTrail
from ..models import AgentFinding, UserRequest
from ..tools.registry import ToolRegistry


class Agent(ABC):
    name: str

    def __init__(self, registry: ToolRegistry, audit: AuditTrail) -> None:
        self.registry = registry
        self.audit = audit

    @abstractmethod
    def analyze(self, request: UserRequest) -> AgentFinding:
        raise NotImplementedError
