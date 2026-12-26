# Self-Development Harness Index

SDH is the self-development routing hub for BALE. Start here after
[AGENTS.md](../AGENTS.md), then load only the route and source needed for the
request. Shared Base Harness constraints, plans, tickets, templates and tools
remain part of this framework.

## Session retrieval

Every session, including workers, runs these steps in order before any task.
Report unreadable files and pause dependent work. Reuse this INDEX until a
workspace switch, loss of routing context or a User-reported change to a loaded
file.

1. Read and apply [task authority](harness-constraints/0822-user-authority-operation-gate.md)
   and [session role and judgment](harness-constraints/1120-session-role-and-judgment.md).
2. From the repository root, run:
   `python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model <id>`
   with the exact model and host. Open the first answer with `RESULT` and any
   drift rows.
3. Read [PERSONA.md](PERSONA.md) for conversation style.
4. Follow [layers/README.md](layers/README.md) and apply only the selected
   layer and hooks.
5. For Claude or Antigravity sessions, follow the matching instruction route.
6. Read [project constraints](project-constraints/README.md) and all Markdown
   under that folder recursively.
7. Read only metadata for `plans/active/` and active ticket identity files.
8. For BALE English practice, read [BALE.json](BALE.json). For a saved lesson
   or course, resolve it under `Lessons/` and use [lesson-path](../.agents/skills/lesson-path/SKILL.md).

## Folder Tree

```text
docs-harness/
├── BALE.json
├── agy-instructions/
├── harness-constraints/
├── claude-instructions/
│   ├── mods/
│   └── search-worker/
├── harness-improvements/
│   ├── english/
│   └── general/
├── layers/
│   ├── layer-1/
│   │   └── agents/
│   └── layer-2/
│       └── hooks/
│           └── search-worker-gate/
├── mindsets/
│   └── english/
├── domain/
├── formal-verification/
├── onboarding/
├── plans/
│   ├── active/
│   └── completed/
├── project-constraints/
├── proposed-constraints/
├── tickets/
│   ├── active/
│   │   └── 01-sample-ticket/
│   │       └── docs/
│   │           └── prd-research/
│   └── completed/
│       └── TBD-code-graph-pilot-ygz/
│           └── decision/
└── templates/
    ├── {sample-big-ticket}/
    │   ├── {ticket-number}-{ticket-1}/
    │   └── {ticket-number}-{ticket-2}/
    ├── {service-name}/
    │   ├── data-flows/
    │   │   └── {data-flow-name}/
    │   └── schemas/
    └── {ticket-number}-{single-ticket}/
```

Match shared folders on disk, including template scaffolds, in any order.

## SDH learning routes

| Intent | Resource | Guidance |
| :--- | :--- | :--- |
| English practice through BALE | [BALE.json](BALE.json) | Use the learner's CEFR level and topic. Give one exercise and rubric, then wait for the attempt before grading. |
| Saved lesson or course | [Lessons](../Lessons/) and [lesson-path](../.agents/skills/lesson-path/SKILL.md) | Read the course README and course-root `MENTOR.md` before teaching. |
| System design course | [System design](../Lessons/system-design/) | Use the Solution Architect and Senior Web Developer mentor perspectives and the course source boundaries. |
| Computer networking course | [Computer networking](../Lessons/computer-networking/) | Follow the numbered chapter sequence and shared lesson-path method. |
| English writing guidance | [English mindset notes](mindsets/english/README.md) | Choose the relevant collocation, lexical chunk, natural-writing or sentence-mining note from the index. |
| Harness improvement history | [General improvements](harness-improvements/general/README.md) and [English improvements](harness-improvements/english/README.md) | Read only the relevant historical record; current rules remain in their owning guides. |

Direct English writing notes: [Collocations](mindsets/english/collocations.md) · [Lexical chunks](mindsets/english/lexical-chunks.md) · [Natural writing](mindsets/english/natural-fluent-writing.md) · [Sentence mining](mindsets/english/sentence-mining.md). Use the [English notes index](mindsets/english/README.md) to choose among them.

## Shared learning method

For a requested lesson, course, learning path, return session or review, use the shared
[lesson-path skill](../.agents/skills/lesson-path/SKILL.md). It is the source of
truth for the six lenses, active recall, error-led feedback, gap checks and the
seven-day application plan. Use its [Teach guide](../.agents/skills/lesson-path/references/teach.md)
for learner-controlled review and [Visual Explainer](../.agents/skills/visual-explainer/SKILL.md)
for illustrated lessons. Routine BALE English practice stays one exercise per
turn according to `BALE.json`.

Use [Anatomy](../.agents/skills/anatomy/SKILL.md) for a requested interactive
isometric figure. Keep the lesson builder and mentor reveal timing for saved
courses. For explicit [matt-teach](../.agents/skills/matt-teach/SKILL.md)
requests, ask for a private workspace outside repositories and shared Vaults
before writing personal records. Keep shared `Lessons/` and BALE handoffs
free of personal learning history.

## Shared Harness routes

## TAG: [CONSTRAINTS]

Before creating, editing, moving or validating constrained files, consult
[Harness rules](harness-constraints/README.md) and [project rules](project-constraints/README.md).

- [Risk and proposed response constraint](harness-constraints/0812-risk-proposal-suggestion-cross-link.md) — `#001_CONSTRAINTS_0812`, `PRIORITY: [MEDIUM]`
- [Task authority for local work and explicit external boundaries](harness-constraints/0822-user-authority-operation-gate.md) — `#009_CONSTRAINTS_0822`, `PRIORITY: [CRITIAL]`
- [Session role, evidence and judgment, and documentation ownership](harness-constraints/1120-session-role-and-judgment.md) — `#074_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [Work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md) — `#075_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [User authority for writing unit tests](project-constraints/1115-unit-test-authority.md) — `#058_CONSTRAINTS_1115`, `PRIORITY: [MEDIUM]`

Read [proposals](proposed-constraints/README.md) only for User review.
They await approval and do not apply.

- [Commit on main; branch or open a pull request only when the User asks](proposed-constraints/1210-commit-on-main.md) — `#143_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`
- [Keep fresh-session replays cheap and state their cost and gaps first](proposed-constraints/1210-cheap-replays.md) — `#144_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`

| Folder | Read when |
| :--- | :--- |
| [Harness improvements](../harness-improvements/README.md) | Changing Harness guidance, tools, routing or workflows. |
| [plans](plans/README.md) | Work spans sessions, contributors or dependencies, or needs recovery. |
| [plans/active](plans/active/README.md) | Resuming or coordinating work. |
| [Networking demonstrations](plans/active/1220-networking-interactive-lessons.md) | Deferred rollout across 50 chapters. |
| [plans/completed](plans/completed/README.md) | Relevant execution history is required. |
| [tickets](tickets/README.md) | A ticket or ticket-solving workflow is in scope. |
| [layers](layers/README.md) | Model layers or hooks are in scope. |
| [claude-instructions](claude-instructions/README.md) | A Claude model or platform is in scope. |
| [agy-instructions](agy-instructions/README.md) | Antigravity is in scope. |
| [domain](domain/README.md) | Check domain claims and change impact. |
| [formal-verification](formal-verification/README.md) | Check registry coverage and evidence. |
| [onboarding](onboarding/README.md) | An onboarding flow is requested. |
| [templates](templates/README.md) | Creating resources or checking IDs and metadata. |

## Root resources

- [AGENTS.md](../AGENTS.md) — SDH identity, privacy and operating boundaries.
- [BALE.json](BALE.json) — English practice and full-path protocol.
- [Harness constraints](harness-constraints/README.md) — task authority and completion proof.
- [Project constraints](project-constraints/README.md) — project-wide active rules.
- [Lesson-path skill](../.agents/skills/lesson-path/SKILL.md) — source-based learning method.
- [Lessons](../Lessons/) — saved courses, mentors and chapter guides.
