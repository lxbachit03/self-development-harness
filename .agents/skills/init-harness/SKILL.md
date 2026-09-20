---
name: init-harness
description: Bootstrap the harness repo — create AGENTS.md and configure orchestrator identity. Use when AGENTS.md is empty or harness needs re-initialization.
---

One-time _bootstrap_ for the harness repo. Elicits configuration from the user, then generates `AGENTS.md` at the repo root — the always-loaded context prepended to every prompt.

## Step 1 — Guard

Check if `AGENTS.md` at the repo root already has content.

- **Empty or missing**: proceed to Step 2.
- **Has content**: show the existing content to the user and ask whether to overwrite or abort. Proceed only on explicit confirmation to overwrite.

**Completion**: AGENTS.md is confirmed writable — either empty, or user approved overwrite.

## Step 2 — Elicit configuration

Ask the user three questions via `ask_question` in a single call:

1. **Harness folder** — where does harness documentation live?
   - `(Recommended) docs-harness` — co-located with the repo, conventional name.
   - Write-in for custom path.

2. **Orchestrator name** — the identity for the coordinating agent, used when this session's main agent addresses or hands off to another main agent.
   - `(Recommended) BALE`
   - Write-in for custom name.

3. **Harness goal** — what is the real purpose of this harness repo? Free text, no default. This answer shapes every context the agent produces — it must be _sharp_.

### Sharpening a diffuse goal

If the goal answer is _diffuse_ (vague direction, missing scope or success condition), enter the **inverted-prompting loop**:

1. **Mirror** — restate the goal as you parsed it, in one sentence.
2. **Gaps** — name what is unclear (scope, domain, target audience, success metric).
3. **Options** — for each gap, present ranked interpretations using `ask_question`:
   - Lead with `(Recommended)` and a one-sentence rationale.
   - Each remaining option gets a one-sentence explanation of what it means and when it fits.
   - The tool always includes a write-in input for framings none of the options capture.
4. **Loop** — fold the user's answers in and re-enter from sub-step 1. Exit when _sharp_: one sentence naming the domain, the scope, and what success looks like.

**Completion**: all three answers collected — folder path, _orchestrator_ name, and a _sharp_ goal statement.

## Step 3 — Generate AGENTS.md

Write `AGENTS.md` at the repo root. This file is always-loaded context — every line costs on every turn. Apply _relentless_ pruning: each line earns its place only if it changes agent behaviour.

### Required sections

1. **Orchestrator identity** — one line: name and coordination role.
2. **Harness purpose** — the _sharp_ goal distilled to one sentence.
3. **Harness folder** — path to the documentation root.
4. **Skill pointers** — one line per skill. Scan `.agents/skills/` for existing skills, read each `description` from frontmatter, and generate a context pointer per skill. Each pointer front-loads its leading word and carries only the trigger branches.
5. **Conventions** — only what the agent cannot discover from the environment (directory layout, config files, `--help` output). Cache the unwritten; leave the discoverable to the environment.

### Pruning test for every line

- Does it change agent behaviour on this turn? → keep.
- Does it only matter on some branches? → push behind a pointer.
- Can the agent discover it by looking? → omit; the environment is the source of truth.

**Completion**: `AGENTS.md` written to disk with non-empty content covering all five sections.

## Step 4 — Confirm

Present the generated `AGENTS.md` content to the user. Ask for confirmation or edits. Apply every requested change before finalising.

**Completion**: user confirms the final `AGENTS.md` — file on disk matches the confirmed version.
