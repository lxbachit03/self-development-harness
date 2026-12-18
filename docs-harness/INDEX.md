# Self-Development Harness Index

The self-development harness uses docs-harness/ for agent guidance and docs/ for domain knowledge. This file is the navigation hub. Start here after [AGENTS.md](../AGENTS.md), then follow the route that matches the request.

## Session retrieval

For each request:

1. Follow [AGENTS.md](../AGENTS.md) and this index.
2. For BALE English practice, read [BALE.json](BALE.json), use the learner’s stated CEFR level and topic, and follow `learning_method.short_practice`. For a requested course or path, use the shared lesson-path method.
3. For another domain, read its selected overview and only the supporting material needed for the task.
4. Keep health and personal history outside BALE handoffs.

## Folder Tree

    docs/
    ├── english/
    │   ├── listening/
    │   ├── mindsets/
    │   ├── practical-experience/
    │   ├── reading/
    │   ├── speaking/
    │   ├── tenses/
    │   └── writing/
    ├── health/
    └── mindsets/

    docs-harness/
    ├── BALE.json
    ├── INDEX.md
    ├── harness-improvements/
    │   ├── english/
    │   └── general/
    └── mindsets/
        └── english/

## Routing

| Intent                            | Resource                                                                                                                                                                                                                                 | Guidance                                                                                                |
| :-------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------ |
| English practice through BALE     | [BALE.json](BALE.json)                                                                                                                                                                                                                   | Use the stated level and topic. Give one exercise and rubric, then wait for the attempt before grading. |
| English learning material         | [English domain](../docs/english/)                                                                                                                                                                                                       | Select only the relevant area: tenses, listening, reading, speaking, writing, or practical experience.  |
| Health and well-being             | [Health overview](../docs/health/README.md)                                                                                                                                                                                              | Read this domain overview and only the related notes needed for the request.                            |
| General self-development mindsets | [Mindsets overview](../docs/mindsets/README.md)                                                                                                                                                                                          | Start with the overview and follow its links for the selected mindset.                                  |
| English writing guidance          | [Natural fluent writing](mindsets/english/natural-fluent-writing.md), [collocations](mindsets/english/collocations.md), [lexical chunks](mindsets/english/lexical-chunks.md), and [sentence mining](mindsets/english/sentence-mining.md) | Load only the guidance relevant to the writing task.                                                    |
| Harness improvement history       | [General improvements](harness-improvements/general/), [English improvements](harness-improvements/english/), and [audit template](harness-improvements/general/_TEMPLATE.md)                                                            | Read an existing audit when it is directly relevant. Use the template only when creating an audit.      |

## Shared learning method

For learning requests across BALE English, English learning material, English writing guidance, Health & Well-being, and Mindsets, follow the selected route above and use the shared [lesson-path skill](../.agents/skills/lesson-path/SKILL.md). That skill is the source of truth for the six-lens method, active recall, feedback, gap checks, and seven-day application. BALE’s short-practice format follows `BALE.json`; use the full path when requested.

## Root resources

- [AGENTS.md](../AGENTS.md) — domain roles, privacy, and operating rules.
- [BALE.json](BALE.json) — English exercise examples and rubric.
- [lesson-path skill](../.agents/skills/lesson-path/SKILL.md) — shared source-based learning method.
- [English domain](../docs/english/) — English learning material.
- [Health overview](../docs/health/README.md) — health and well-being material.
- [Mindsets overview](../docs/mindsets/README.md) — general mindset index.
