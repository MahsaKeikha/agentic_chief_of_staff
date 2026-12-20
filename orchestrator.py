from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import OfficeMemory
from llm_client import LLMClient
from agents.intake_agent import IntakeAgent
from agents.priority_agent import PriorityAgent
from agents.calendar_agent import CalendarAgent
from agents.decision_agent import DecisionAgent
from agents.followup_agent import FollowupAgent
from agents.briefing_agent import BriefingAgent
from agents.stakeholder_agent import StakeholderAgent
from agents.gatekeeper_agent import GatekeeperAgent


@dataclass
class RunReport:
    week_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[chief-of-staff] {msg}")


class CoSOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = OfficeMemory()
        self.llm = LLMClient(self.config)
        self.pipeline = [
            ("intake", IntakeAgent(self.config, self.memory, self.llm)),
            ("priority", PriorityAgent(self.config, self.memory, self.llm)),
            ("calendar", CalendarAgent(self.config, self.memory, self.llm)),
            ("decision", DecisionAgent(self.config, self.memory, self.llm)),
            ("followup", FollowupAgent(self.config, self.memory, self.llm)),
            ("briefing", BriefingAgent(self.config, self.memory, self.llm)),
            ("stakeholder", StakeholderAgent(self.config, self.memory, self.llm)),
            ("gatekeeper", GatekeeperAgent(self.config, self.memory, self.llm)),
        ]

    def run(self, week_id: str, *, ship: bool = False) -> RunReport:
        report = RunReport(week_id=week_id)
        for name, agent in self.pipeline:
            r = agent.run(week_id)
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(f"{week_id}_APPROVED.txt", f"Approved {week_id}\n")
            report.log("APPROVED")
        else:
            report.log("HUMAN GATE: review cos_pack.md then --ship")
        return report
