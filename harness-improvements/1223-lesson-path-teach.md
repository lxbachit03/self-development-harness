# Harness Improvement Resource

ID: #146_IMPROVE_HARNESS_1223
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Resume Lesson Path from learning evidence
CREATED: 2026-12-23
STATUS: completed
REFERENCES:
- .agents/skills/lesson-path/SKILL.md
- docs-harness/INDEX.md

## Objective

Give both Lesson Path entry points the same mentor, visual and review behavior.

## Purposes

- [x] Choose the next exercise using the learner's goal and demonstrated progress.
- [x] Keep private progress separate from shared courses and preserve SDH practice.

## Current State

SDH root on main at 6d3a287 had a pre-existing edited networking glossary. Its lesson builder lacked the local visual adapter.
The existing browser stores attempts locally. Neither skill defined cross-session
review selection. No local formal registry covers this behavior.

## Proposed Improvement

Adapt Teach inside Lesson Path. Use learner-controlled summaries and a read-only
review selector. Keep the existing mentor and citation boundaries.

## Scope

SDH lesson tools, mirrors, routes and records, local visual dependency and its existing illustrated output.
No Anatomy work, personal records, installation or scheduling.

## Progress

2026-12-23 — Compared both builders, study instructions and the prior R&D.

## Validation

All seven shared Lesson Path files matched across roots after newline normalization.
Domain-specific evals stayed local. Both full checks and SDH skill routes passed.
Manual selector runs covered missing evidence, invalid dates, gap priority,
assisted transfer, claims, the 48-hour boundary, day seven and late returns.
A fresh worker loaded the SDH mentor and chapter 14. It excluded the replaced
gap, selected recall at 48 hours over an unverified claim and gave one task
without revealing the answer or saving data. It kept BALE English separate.

All 62 SDH pages matched temporary rebuilds. The five-layer chapter gained
the six-lens chart. Its 21 URL citations remain outside automated line checks.
Offline Brave at 360, 390 and 1280 px showed an intact trip, a rejected frame
and a retry. Wrapping fixed the overflow after reveal.
No live learner trial, private file write or hosted grading was attempted.

## Risks

A self-report may be mistaken for mastery. Require an independent transfer attempt.

## Decision and Result

Decision: keep. The replay selected the expected exercise and preserved learner control.
