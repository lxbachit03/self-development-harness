# Improvement Log — 2026-12-18 Lesson-path mentors

## Purposes
- [x] Give each full lesson course a domain-specific mentor profile at the course root.
- [x] Define how a mentor uses the course source, adapts to the learner, and keeps chapter scope consistent.
- [x] Preserve one-exercise BALE practice without creating course artifacts.

## Changes
| File | Action | Summary |
| --- | --- | --- |
| `.agents/skills/lesson-path/SKILL.md` | Update | Add one course-root `MENTOR.md`, inherited by chapters, and a follow-up mentoring workflow. |
| `.claude/skills/lesson-path/SKILL.md` | Create | Point Claude to the canonical `.agents` implementation. |
| `.agents/skills/lesson-path/evals/` | Update | Require tailored mentors for full paths and no mentor/course files for BALE one-exercise practice. |
| `Lessons/<slug>/MENTOR.md` | Create | Define mentor roles, teaching loop, evidence boundaries, and any domain limits. |
| `Lessons/<slug>/README.md` | Update | Link each course index to its mentor file. |

## Decisions
Use one mentor file per course, with chapters inheriting it. A mentor is a teaching perspective, not a claim of human credentials or an added knowledge source. Create a chapter-specific override only when the specialty differs materially. Keep one-off practice in its existing interaction flow.

## Outcome
Status: done

Full-course and near-miss evaluation cases describe both behaviors. Manual review confirms the two current course roots link to `MENTOR.md`, the role profiles match their course subjects, and 149 local links resolve with no broken targets. The full-path JSON/HTML data was not changed by this structural update.