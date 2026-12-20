from agents.base import BaseAgent, AgentResult

SYSTEM = """You are Intake for Chief of Staff. Normalize the week brief."""


class IntakeAgent(BaseAgent):
    name = "intake"

    def run(self, week_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_brief(week_id)
        if not raw:
            result.ok = False
            result.output = f"missing {week_id}"
            return result
        resp = self._complete(SYSTEM, f"Week {week_id}:\n\n{raw}")
        path = self.memory.write_note(f"{week_id}_intake", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
