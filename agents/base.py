from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List
from config import AgentConfig
from llm_client import LLMClient, LLMResponse
from memory import OfficeMemory
@dataclass
class AgentResult:
    ok: bool; output: str
    artifacts: Dict[str, Any] = field(default_factory=dict)
    log: List[str] = field(default_factory=list)
class BaseAgent:
    name = "base"
    def __init__(self, config, memory, llm=None):
        self.config = config; self.memory = memory; self.llm = llm or LLMClient(config)
    def _complete(self, system, user):
        return self.llm.complete(system, user)
