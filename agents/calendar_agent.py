from agents.base import BaseAgent, AgentResult

SYSTEM = """You are Calendar focus agent. Suggest focus blocks."""


class CalendarAgent(BaseAgent):
    name = "calendar"

    def run(self, week_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = f"Week {week_id}\n## Brief\n{self.memory.read_brief(week_id)}\n## Intake\n{self.memory.read_note(f'{week_id}_intake')}"
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{week_id}_calendar", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
