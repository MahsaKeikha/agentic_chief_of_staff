#!/usr/bin/env python3
from __future__ import annotations
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import AgentConfig
from orchestrator import CoSOrchestrator


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--week", required=True)
    p.add_argument("--offline", action="store_true", default=True)
    p.add_argument("--live", action="store_true")
    p.add_argument("--ship", action="store_true")
    a = p.parse_args()
    cfg = AgentConfig(offline=not a.live, api_key=os.getenv("ANTHROPIC_API_KEY"))
    rep = CoSOrchestrator(cfg).run(a.week, ship=a.ship)
    print("ok:", rep.ok)
    return 0 if rep.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
