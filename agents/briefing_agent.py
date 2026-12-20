from agents.base import BaseAgent, AgentResult

SYSTEM = """You are Briefing note agent. Short CoS note for the principal."""


class BriefingAgent(BaseAgent):
    name = "briefing"

    def run(self, week_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = f"Week {week_id}\n## Priorities\n{self.memory.read_note(f'{week_id}_priority')}\n## Decisions\n{self.memory.read_note(f'{week_id}_decision')}"
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{week_id}_briefing", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
