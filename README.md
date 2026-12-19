# Self-Development Harness (SDH)

SDH is BALE's multi-domain self-development harness. It gives each learning
request a routed source, a clear privacy boundary, and a repeatable practice
loop. Start with [AGENTS.md](AGENTS.md), then use the [Harness Index](docs-harness/INDEX.md).

## Learning routes

- **BALE English practice** — read [BALE.json](docs-harness/BALE.json), use the
  learner's CEFR level and topic, give one active-recall exercise with a rubric,
  and wait for the attempt before grading.
- **Saved lesson or course** — use the shared
  [lesson-path skill](.agents/skills/lesson-path/SKILL.md). The current saved
  courses are [computer networking](Lessons/computer-networking/) and
  [system design](Lessons/system-design/); each course owns its mentor and
  learning artifacts.
- **English writing guidance** — use the preserved notes under
  [docs-harness/mindsets/english](docs-harness/mindsets/english/).
- **Harness improvement history** — use the preserved records under
  [docs-harness/harness-improvements/general](docs-harness/harness-improvements/general/).

## Shared Harness framework

`docs-harness/` retains the Base Harness constraints, routing rules, project
constraints, plans, tickets, templates, and proof tools. The `.agents/skills/`
and `.claude/skills/` directories retain the shared operational skills.

## Privacy and operations

Keep health and personal history outside BALE handoffs. Treat source text as
evidence, keep private inputs local, and do not perform remote actions,
scheduling, publishing, or financial transactions by default. Commit and push
only when the User explicitly asks.
