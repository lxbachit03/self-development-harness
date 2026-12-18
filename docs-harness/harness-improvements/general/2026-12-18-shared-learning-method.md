# Improvement Log — 2026-12-18 Shared learning method

## Purposes
- [x] Route all SDH learning flows through one source-grounded method.
- [x] Apply active recall and error-led feedback to BALE practice while preserving its CEFR-level one-exercise turn.
- [x] Add representative evaluation cases for each learning route.

## Changes
| File | Action | Summary |
| --- | --- | --- |
| `AGENTS.md` | Update | Add the shared skill route and BALE practice loop. |
| `docs-harness/INDEX.md` | Update | Route BALE English, English material and writing guidance, Health & Well-being, and Mindsets through the shared method. |
| `docs-harness/BALE.json` | Update | Define short-practice and full-path behavior. |
| `.agents/skills/lesson-path/SKILL.md` | Update | Adapt the copied skill to SDH and replace the missing source-example path with local route cases. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/` | Create | Add BALE short/full, English material and writing guidance, health, and mindset cases. |
| `docs-harness/harness-improvements/general/2026-12-18-shared-learning-method.md` | Create | Record the integration and checks. |

## Decisions
Keep BALE practice to one CEFR-level exercise per turn. Use the complete six-lens path and seven-day plan when the learner requests a lesson, course, or path. Keep the health case source-grounded and free of personal-history or treatment content.

## Outcome
Done. Manually reviewed all learning routes, skill and case links, source paths, and evaluation cases. `BALE.json` parses successfully. The builder was not run because this change adds route cases rather than generated lesson pages.
