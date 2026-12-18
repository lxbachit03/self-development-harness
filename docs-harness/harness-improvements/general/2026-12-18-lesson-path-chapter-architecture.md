# Improvement Log — 2026-12-18 Lesson path chapter architecture

## Purposes
- [x] Define a course folder with one direct child folder per chapter.
- [x] Add a single technical-term glossary at the course root.
- [x] Apply the structure to the existing computer-networking learning path.

## Changes
| File | Action | Summary |
| --- | --- | --- |
| `.agents/skills/lesson-path/SKILL.md` | Update | Specify the course index, shared glossary, and one README guide per chapter. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/README.md` | Update | Document course-structure coverage in full-path cases. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/bale-english-path/case.yaml` | Update | Require course index, glossary, course data/page, and chapter folders for requested full paths. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/bale-english-path/graders/01-full-path.md` | Update | Grade the BALE English course structure. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/english-material/case.yaml` | Update | Require the course structure for English learning material paths. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/english-material/graders/01-full-path.md` | Update | Grade the English material course structure. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/english-writing-guidance/case.yaml` | Update | Require the course structure for writing-guidance paths. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/english-writing-guidance/graders/01-full-path.md` | Update | Grade the writing-guidance course structure. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/health-wellbeing/case.yaml` | Update | Require the structure when the selected source supports a path. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/health-wellbeing/graders/01-source-boundary.md` | Update | Grade course structure while preserving source boundaries. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/mindsets/case.yaml` | Update | Require the course structure for Mindsets paths. |
| `.agents/skills/lesson-path/evals/sdh-learning-flows/mindsets/graders/01-full-path.md` | Update | Grade the Mindsets course structure. |
| `.agents/skills/lesson-path/evals/small-folder-path/case.yaml` | Update | Require the structure in the compact path scenario. |
| `.agents/skills/lesson-path/evals/small-folder-path/graders/01-expected-output.md` | Update | Grade course files and per-chapter folders. |
| `Lessons/computer-networking/README.md` | Create | Add course overview and chapter map. |
| `Lessons/computer-networking/technical-terms.md` | Create | Define English technical terms in Vietnamese with chapter and source links. |
| `Lessons/computer-networking/01-network-purpose-and-links/README.md` | Create | Guide the chapter on network purpose and physical links. |
| `Lessons/computer-networking/02-five-layer-model/README.md` | Create | Guide the chapter on the five-layer model. |
| `Lessons/computer-networking/03-packets-and-routing/README.md` | Create | Guide the chapter on packets and routing. |
| `Lessons/computer-networking/04-names-and-dns/README.md` | Create | Guide the chapter on names and DNS. |
| `Lessons/computer-networking/05-transport-and-web-applications/README.md` | Create | Guide the chapter on transport and web applications. |
| `Lessons/computer-networking/06-reliability-and-congestion/README.md` | Create | Guide the chapter on reliability and congestion. |
| `Lessons/computer-networking/07-end-to-end-web-request/README.md` | Create | Guide the chapter tracing an end-to-end web request. |
| `docs-harness/harness-improvements/general/2026-12-18-lesson-path-chapter-architecture.md` | Create | Record the change and its checks. |

## Decisions
Keep one interactive HTML/JSON pair at the course root. Each direct numbered folder is one chapter with a Vietnamese `README.md`. Keep the shared glossary at the course root so each term has one reference definition.

## Outcome
Status: done

The current course has seven chapter folders, a course index, and a shared glossary
with 34 terms. Manual review checked all 51 local links across its nine Markdown
files; each resolves, and all seven chapter folders contain `README.md`. The course
JSON and HTML are present. Skill evaluation cases now check for the same architecture
across the learning routes.
