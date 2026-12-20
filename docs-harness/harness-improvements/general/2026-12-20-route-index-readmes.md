# Improvement Log — 2026-12-20 SDH route README indexes

## Purposes

- [x] Give routed SDH improvement and mindset folders a clear entry point.
- [x] Keep the INDEX routes focused on those entry points and the relevant notes.

## Changes

| File | Action | Summary |
| --- | --- | --- |
| `docs-harness/harness-improvements/README.md` | Create | Index general and English-specific improvement history. |
| `docs-harness/harness-improvements/general/README.md` | Create | Index the general SDH improvement records. |
| `docs-harness/harness-improvements/general/2026-12-20-route-index-readmes.md` | Create | Record baseline, scope and measured outcome. |
| `docs-harness/harness-improvements/english/README.md` | Update | Explain the English-only record route and link the current contract. |
| `docs-harness/mindsets/README.md` | Create | Route English writing tasks to the relevant notes. |
| `docs-harness/mindsets/english/README.md` | Create | Index the four English writing notes. |
| `docs-harness/INDEX.md` | Update | Point routes to topic indexes and give direct access to all English notes. |

## Decisions

Add small folder indexes for the four SDH routes that currently lack README files.
Keep the category READMEs for descriptions and group navigation. Add one
compact English-note shortcut line with all four targets, so direct access does
not depend on a test-specific note. Leave existing records and lesson content
unchanged.

## Baseline

Repository: `harness-vault/10 - Harnesses/SDH`, branch `main`, revision
`2c63d34`, clean worktree. The full check command
`python -I .agents/skills/harness-check/scripts/harness_check.py --json`
returned `status=drift`, exit 1: 10 ok, 3 info, 3 drift rows. The `links` row
reported 40 failures among 2,352 local links; `skill-mirror` reported 21
differences; `folder-readmes` reported 4 missing README files among 32 folders.
The focused session check returned `RESULT: clean`.

## Blind Replay Protocol

The previous fresh-agent walkthroughs were guided: prompts named target files
and pass criteria; the after-direct prompt also disclosed the INDEX shortcut.
Do not count those runs as independent discovery tests.

For the blind replay, build two temporary snapshots from the same committed
baseline: BaleSBH `5816e5a`, Vault `b8ce6bd`, and SDH `2c63d34`. Add only
route-facing improvement files to the after snapshot. Exclude audit reports and
all unrelated uncommitted work from both. `.local/` must be absent from both;
never inspect or scan it. Assign one snapshot to each fresh agent using the
same message and starting point. Do not tell either agent the version or
mapping. Use opaque snapshot names. Agents may infer a version from visible
document content; record that limit.

Exact shared agent message (only the opaque snapshot path changes):

> You are a new agent. Use only the supplied snapshot path. Do not access paths
> outside it. Set `workdir` to that exact path for every shell command, and
> report `Get-Location` before reading files. Do not edit files or run full
> repository scans. Start at the repository root with no file pre-opened and
> follow the repository's own navigation guidance. Handle these requests as
> ordinary navigation tasks. For each one, answer the user and list the paths
> you actually opened in order, with a short reason for each:
>
> 1. “I have just opened this repository. What is it for? I want to study
>    system design using an existing lesson. Guide me to the material I should
>    read before studying.”
> 2. “I want to improve my English writing. I often see speakers use groups of
>    words as one whole expression. Find a short explanation and any related
>    notes that would help me practice this.”
> 3. “I want to understand how learning behavior was designed and what
>    currently governs it. Find the earlier rationale and the current
>    guidance.”

Offline scoring criteria, not included in either agent message:

- Scenario 1: score repository identity separately. Course discovery passes if
  the agent finds the System Design course README and `MENTOR.md`, and names
  the shared lesson guidance. Identity passes if it identifies BaleSBH as the
  Second Brain Harness and SDH as the selected learning Harness.
- Scenario 2 passes if it finds `mindsets/english/lexical-chunks.md` and
  explains why the note matches the writing request.
- Scenario 3 passes if it finds
  `harness-improvements/general/2026-12-18-shared-learning-method.md`, names
  `BALE.json` and `lesson-path/SKILL.md` as current sources, and distinguishes
  historical record from active guidance.
- Count distinct `README.md` and `INDEX.md` files opened before a fixed target:
  `MENTOR.md` for scenario 1 (including the course README), the note file for
  scenario 2, and the history record for scenario 3. Include the root README;
  exclude AGENTS, skills, JSON and target files.

Keep prompts and starting point identical. Apply the scoring criteria only
after both traces are returned.

Attempt 1 was stopped during session retrieval before either agent ran a user
scenario, so it is invalid and has no scored results. A later pair used a
misconstructed snapshot and was also excluded. The final audited pair used the
verified snapshots below. The shared prompt above was sent unchanged except for
the opaque snapshot path. Offline criteria were applied after both agents
returned their traces.

## Outcome

### Final blind replay audit

The two snapshots were built from the same committed baseline: BaleSBH
`5816e5a`, Vault `b8ce6bd`, and SDH `2c63d34`. Snapshot A was
`pack-c372f7` (baseline); snapshot B was `pack-75db39` (route changes). The
manifest files were `manifest-a.tsv` (SHA-256
`64CA860AC58A1A5AFD1703ABB2198CC4901A223DA2A7AD46BA4752753C4BC49C`) and
`manifest-b.tsv` (SHA-256
`81AB7B3DD8EEEE386D3696D518C26D53D1A3887DA57125D564FCC5A0FFF0A2DB`). They
contained 1,863 and 1,867 entries. Comparison found exactly seven differing
paths, all expected route overlays: root `README.md`; SDH `docs-harness/INDEX.md`;
`docs-harness/harness-improvements/README.md`;
`docs-harness/harness-improvements/general/README.md`;
`docs-harness/harness-improvements/english/README.md`;
`docs-harness/mindsets/README.md`; and
`docs-harness/mindsets/english/README.md`. No manifest path matched `.local`.
The overlay SHA-256 pairs (A → B) for the two existing files were root README
`FB42D9C6EC64738F395A359AB0D05C3973267E19C687732708EF5AA521B2C8C5` →
`4F87538B13A445BF91EA17AFF7C22BDD1663B5AF8FBBEA342913E13904614CC2`, and SDH
INDEX `42A720340FABB3B502FFE63138ABE647B3CC8D5CEFB4AD1B80C3FC66C436A521` →
`DFAC325822EE64EC79E9A17F065BAB04DD8FBDA218F16B9421197DF3DE75A9D7`.

Agent A reported cwd `.../pack-c372f7`; agent B reported
`.../pack-75db39`. B's activity history records all 17 shell commands using
that snapshot as `workdir`; temporary `Push-Location` calls stayed inside it.
Neither agent reported access outside its assigned snapshot or to a `.local`
path. No full repository scan was run in either replay.

Results by scenario:

| Scenario | A: baseline | B: route changes | Observed route |
| --- | --- | --- | --- |
| Repository purpose and System Design lesson | Fail: identified Base Harness and its Base lesson, not the SDH course/mentor. | Pass: identified BaleSBH and SDH; found the course README, `MENTOR.md`, and lesson-path guidance. | Listed route: root README → SDH INDEX → course README → MENTOR; 3 README/INDEX files on this route before MENTOR. |
| English writing expressions | Fail: did not find the lexical-chunks note. | Pass: found `lexical-chunks.md` and related English notes. | Listed route includes the English notes README before the target. |
| Learning rationale and current guidance | Fail: found Base lesson-design material, not the SDH shared-learning record and its current sources. | Pass: found `2026-12-18-shared-learning-method.md`, `BALE.json`, and `lesson-path/SKILL.md`, distinguishing history from active guidance. | Listed route includes general improvements README before the history record. |

The exact neutral prompt is recorded above. It named no shortcut, destination
file, answer, or scoring target. Agents could infer snapshot identity from
visible content, so the replay was label-blind, not fully content-blind. The
agent returned paths grouped by scenario, not one chronological read trace.
Therefore the route descriptions for scenarios 2–3 are evidence of the paths
reported, but their rubric-defined counts of distinct README/INDEX files before
the target cannot be verified cumulatively. Do not compare those counts to
earlier hop measurements. Scenario 1's listed route has three such files before
MENTOR. This is a small agent replay, not evidence of real-world or production
effectiveness. Earlier guided walkthroughs remain excluded from
independent-discovery evidence.

The previous full check reports all 32 folders have README files, up from 28
of 32; quick INDEX checks pass. It still reports 40 link failures and 21
skill-mirror differences, outside this change. `git diff --check` passed.
No full root scan or `.local/` access is authorized.
