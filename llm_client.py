from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        s = system.lower()
        m = re.search(r"(COS-[\w-]+)", user)
        wid = m.group(1) if m else "COS-XXXX"
        if "intake" in s:
            t = f"## Intake ({wid})\n- Priorities from brief\n"
        elif "priority" in s:
            t = f"## Priority stack ({wid})\n1. Customer launch\n2. Hiring critical role\n3. Board prep\n"
        elif "calendar" in s:
            t = f"## Calendar focus ({wid})\n- Protect deep work blocks\n- Cluster 1:1s\n"
        elif "decision" in s:
            t = f"## Decision log ({wid})\n- Pending: pricing exception policy\n"
        elif "follow" in s:
            t = f"## Follow ups ({wid})\n- Owner: ops on vendor SLA\n"
        elif "brief" in s:
            t = f"## Briefing note ({wid})\nFocus this week on launch readiness and one hiring decision.\n"
        elif "stakeholder" in s:
            t = f"## Stakeholders ({wid})\n- Product, Sales, Ops\n"
        else:
            t = f"## Gate ({wid})\n- Ready for CoS review\n"
        return LLMResponse(
            text=t,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(t.split())},
        )
