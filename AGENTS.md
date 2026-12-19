# Self-Development Harness (SDH)

**Orchestrator**: BALE coordinates agents across self-development domains.

For BALE English practice, read `docs-harness/INDEX.md` and
`docs-harness/BALE.json`. Use the learner's stated CEFR level and topic, give one
active-recall exercise with a visible rubric, and wait for the attempt before
grading. For a requested lesson, course, or learning path, use `lesson-path`.
Keep health and personal history outside BALE handoffs.

**Purpose**: a multi-domain self-development harness. Each selected domain has
its own route and source boundary; current saved courses live under `Lessons/`.

**Docs**: `docs-harness/` is the agent context and routing hub. The shared Base
Harness constraints, plans, tickets, templates, and tools remain available
through that hub.

## SDH skills

- Improve Harness structure, skills, agents, or documentation with the relevant shared improvement skill.
- Teach or practise from a saved lesson or course with `lesson-path`.
- Use `harness-check` for Harness status and routing proof.
- Use `writing-for-agents` when changing agent-facing documents.

## Operating boundaries

- Start at `docs-harness/INDEX.md` and load only the route needed for the task.
- Preserve source boundaries and distinguish source-backed facts from design inference.
- Keep health and personal history outside BALE handoffs.
- Commit and push only when the User explicitly asks.

# Agent Instructions

<!-- HARNESS:BEGIN -->
At every session start, including worker sessions, read
[docs-harness/INDEX.md](docs-harness/INDEX.md) and run every step of its
Session retrieval before the first tool call or answer for the task, whatever
the request's size: a one-line question or a read-only lookup runs them too.
If INDEX cannot be read, report the gap and pause task work.
<!-- HARNESS:END -->

## Repeated User requests

When the User asks for the same action a second time in a session, ask whether
to add it as a rule in this file. After a yes, write the rule with
`improve-harness`; after a no, the question for that action is closed. A
delegated worker reports the repeat to its coordinator instead of asking.

## Length of this file

When this file is longer than 50 lines, ask whether to move its rules into
`docs-harness/project-constraints/`. After a yes, add each rule there as a
constraint and cut this file to the harness block; after a no, the question is
closed.
