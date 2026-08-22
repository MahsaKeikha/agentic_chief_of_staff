# Agentic Chief of Staff (F24)

A multi-agent executive coordination workflow for Chief of Staff responsibilities. It turns a weekly executive brief into a structured package covering priorities, calendar focus, decisions, follow-ups, stakeholder context, and an executive briefing, with a human circulation gate before anything is treated as ready for leadership use.

This repository is a reference implementation for agentic executive-operations workflows. It supports coordination and preparation; it does not replace executive judgment, organizational authority, HR or legal review, or formal company systems of record.

## What this system does

Chief of Staff work often requires combining incomplete information across priorities, meetings, decisions, stakeholders, and open commitments. This system separates those concerns across specialized agents so the weekly operating picture is easier to inspect, review, and extend.

The workflow produces:

- a normalized executive-office intake
- a ranked priority stack
- calendar focus and time-allocation notes
- a decision log or decision-ready summary
- follow-up tracking notes
- a stakeholder map
- a draft executive briefing
- a gated Chief of Staff pack for human review

## Architecture

```text
weekly executive brief
         |
         v
     Orchestrator
         |
         +--> Intake Agent
         +--> Priority Agent
         +--> Calendar Agent
         +--> Decision Agent
         +--> Follow-up Agent
         +--> Stakeholder Agent
         +--> Briefing Agent
         |
         v
    Gatekeeper Agent
         |
         v
reviewable Chief of Staff pack
```

`orchestrator.py` coordinates the workflow. Specialized agents are defined under `agents/`, shared state is handled by `memory.py`, checklist behavior lives in `tools/`, and `checklists/circulate_gate.md` defines the explicit circulation boundary.

## Agents

| Agent | Responsibility | Typical artifact |
|---|---|---|
| Intake | Normalize the weekly executive brief and establish shared context | `notes/<week>_intake.md` |
| Priority | Rank and organize executive priorities | `notes/<week>_priority.md` |
| Calendar | Translate priorities into calendar-focus observations | `notes/<week>_calendar.md` |
| Decision | Organize pending, made, or blocked decisions | `notes/<week>_decision.md` |
| Follow-up | Capture open commitments and follow-up items | `notes/<week>_followup.md` |
| Stakeholder | Map relevant internal and external stakeholders | `notes/<week>_stakeholder.md` |
| Briefing | Draft an executive briefing from the accumulated context | `drafts/<week>_briefing.md` |
| Gatekeeper | Assemble the final pack and enforce the circulation checklist | `exports/<week>_cos_pack.md` |

## Workflow

1. Load the weekly executive-office brief.
2. Normalize the source material so all agents operate from the same context.
3. Build the priority stack.
4. Translate those priorities into calendar-focus notes.
5. Organize decision items and unresolved decision blockers.
6. Track follow-ups and outstanding commitments.
7. Build the stakeholder context.
8. Draft the executive briefing.
9. Assemble the Chief of Staff pack.
10. Require authorized human review before circulation.

The separation of responsibilities makes the system easier to audit and adapt. A team can change the priority logic, calendar logic, or stakeholder analysis independently without replacing the entire workflow.

## Quick start

Run the included sample in offline mode:

```bash
python3 run_cos.py --week COS-2026-W34 --offline
```

Offline mode is useful for development, testing, and demonstration without relying on a live model call.

For live model-backed execution, configure the environment described in `.env.example`, then run:

```bash
python3 run_cos.py --week COS-2026-W34 --live
```

Generated materials remain drafts until reviewed by the responsible human owner.

## Inputs and outputs

The sample workspace under `examples/sample_office/` demonstrates the artifact model:

```text
examples/sample_office/
├── briefs/
│   └── COS-2026-W34.md
├── notes/
│   ├── COS-2026-W34_intake.md
│   ├── COS-2026-W34_priority.md
│   ├── COS-2026-W34_calendar.md
│   ├── COS-2026-W34_decision.md
│   ├── COS-2026-W34_followup.md
│   └── COS-2026-W34_stakeholder.md
├── drafts/
│   └── COS-2026-W34_briefing.md
└── exports/
    └── COS-2026-W34_cos_pack.md
```

This file-oriented structure provides a lightweight audit trail from source brief through intermediate analysis to final executive package.

## Evidence and provenance

The system should distinguish source facts from inference. Agents must not invent meeting outcomes, executive commitments, deadlines, stakeholder positions, approvals, or organizational priorities that are not supported by the supplied brief or an approved source.

When information is missing, the correct behavior is to flag the gap for review rather than create a plausible completion.

For production use, every material recommendation should retain enough provenance for a human reviewer to understand which source information it came from.

## Tools and integrations

The current implementation keeps tools intentionally simple and inspectable. `tools/checklist_tools.py` supports the review gate.

A production implementation can connect to approved calendar, task-management, project-management, CRM, document, or messaging systems. Such integrations should preserve least-privilege access and should not automatically turn planning outputs into external actions.

For example, a calendar integration can read scheduling context while still requiring human approval before moving meetings. A task integration can draft follow-up items while leaving assignment and due-date authority with the responsible owner.

## Memory and shared context

`memory.py` allows downstream agents to build on earlier outputs while maintaining role separation. In production, this layer should include source identifiers, timestamps, versioning, data-retention rules, and access controls suitable for sensitive executive information.

Chief of Staff workflows frequently involve confidential personnel, strategy, finance, or board information. Context from one executive, business unit, or time period should not leak into another.

## Human approval and escalation

The gatekeeper is an orchestration control, not delegated executive authority.

Before circulation, the responsible human reviewer should verify:

- whether priorities reflect actual executive intent
- calendar observations against the real calendar
- decision status and accountable decision owner
- follow-ups, owners, and deadlines
- stakeholder descriptions for accuracy and sensitivity
- confidential or privileged information handling
- tone and audience of the briefing
- any HR, legal, finance, security, or governance implications

High-impact or sensitive items should be escalated to the appropriate accountable executive or professional rather than resolved autonomously.

## Safety and governance boundaries

This system should not autonomously:

- commit an executive to a decision
- accept or decline meetings
- change calendars
- assign employees to work
- communicate confidential strategy externally
- make employment or compensation decisions
- make legal, financial, or governance commitments
- represent a draft briefing as an official executive statement

Production implementations should add explicit authorization scopes, audit logs, approval identities, secrets management, and organization-specific policy controls.

## Evaluation and observability

Useful evaluation dimensions include:

- priority traceability to source material
- unsupported-claim rate
- decision-status accuracy
- follow-up completeness
- stakeholder fidelity
- contradiction rate across agents
- briefing consistency with intermediate artifacts
- circulation-gate compliance

Production observability should capture source versions, agent execution state, generated artifacts, model configuration, latency, failures, human edits, and approval events.

Evaluate intermediate artifacts as well as the final pack. A correct-looking executive briefing can still hide a priority or decision error introduced earlier in the pipeline.

## Failure behavior

The workflow should fail visibly when the required weekly brief is missing or when critical context is ambiguous.

It should not silently fabricate priorities, meeting decisions, stakeholder views, owners, or deadlines to make the package appear complete.

Prefer explicit states such as:

- `source missing`
- `executive confirmation required`
- `decision owner unclear`
- `deadline not provided`
- `sensitive item requires review`

## Extending the system

Common extensions include:

- approved calendar connectors
- task and action-item integrations
- decision-register persistence
- stakeholder relationship history
- meeting preparation agents
- initiative dependency analysis
- executive communication review
- structured JSON outputs
- regression test fixtures
- organization-specific approval policies

Keep new agents specialized, give them only the tools and context needed for their role, preserve provenance, and route consequential actions through explicit human authorization.

## Example use cases

This architecture can support:

- weekly executive-office reviews
- leadership meeting preparation
- priority and time-allocation reviews
- executive decision tracking
- cross-functional follow-up management
- stakeholder preparation
- launch or transformation program coordination
- executive briefing preparation

## Repository map

```text
agents/                  specialized Chief of Staff agents
checklists/              circulation approval criteria
examples/sample_office/  sample inputs and generated artifacts
tools/                   checklist utilities
config.py                runtime configuration
llm_client.py            model access layer
memory.py                shared workflow context
orchestrator.py          multi-agent coordination
run_cos.py               command-line entry point
```

## Design principles

1. Separate executive coordination concerns into specialist agents.
2. Preserve traceability from source brief to final briefing.
3. Make uncertainty and missing context visible.
4. Keep consequential authority with accountable humans.
5. Use inspectable intermediate artifacts.
6. Support offline execution for development and demonstration.
7. Keep integrations least-privilege and approval-aware.
8. Make the system modular enough for individual agents to be evaluated and replaced independently.

## Responsible use

Use this repository as an executive-operations workflow and multi-agent architecture reference. Validate outputs against authoritative calendars, decision records, project systems, and organizational policies before acting on them. The Chief of Staff, executive, or designated human owner remains responsible for every priority, decision, commitment, and communication.