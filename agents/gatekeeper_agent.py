from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are Gatekeeper for CoS pack."""


class GatekeeperAgent(BaseAgent):
    name = "gate"

    def run(self, week_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        resp = self._complete(SYSTEM, f"Week {week_id} gate")
        items = load_checklist("circulate_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{week_id}_cos_pack.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        return result
