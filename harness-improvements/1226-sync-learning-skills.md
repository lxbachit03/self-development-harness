# Harness Improvement Resource

ID: #147_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Sync four learning skills from BaleSBH
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- docs-harness/BALE.json
- .agents/skills/lesson-path/SKILL.md

## Objective

Sync Lesson Path, Visual Explainer, Anatomy and matt-teach in both SDH skill trees.

## Purposes

- [x] Use the four BaleSBH learning tools within SDH while retaining domain practice and private learning boundaries.

## Current State

SDH main d945a3a was clean. Its two existing lesson and visual skills predate
BaleSBH 8982b16. Anatomy and matt-teach had no local entries. The optional
formal registry is absent with zero checks and no recorded verdict.

## Proposed Improvement

Import the four tracked trees, retain SDH evaluation cases and resolve local
dependencies through SDH. Keep shared lessons separate from private records.

## Scope

SDH mirrors and local routes only. Leave courses, BALE.json, installed packages,
other repositories and the deferred networking rollout unchanged.

## Progress

2026-12-26. Reviewed the clean baseline and compared the four source folders.

## Validation

Both mirrors include all 157 source paths and 19 SDH-only evaluation
files. Three files adapt the reference lesson, local research and video
routes and license provenance. Anatomy and matt-teach match the source.
The four SDH routes resolve through BaleSBH. Both full checks passed.

All 62 lesson JSON files rebuilt in temporary storage. The differences from
the saved pages were confined to panel alignment and hidden hints in CSS.
No existing page was rewritten. Chapter 14 passed the required visual build.
Its 20 remote citations were not checked. The Anatomy dial example built
in dark and light modes. No browser interaction or solver run was attempted.

## Risks

Copying parent links would break standalone use. Check SDH links and preserve
the local course guide, mentor and source restrictions.

## Decision and Result

Decision: keep. A fresh read-only replay selected the course mentor and one
recall question for Chapter 14, the BALE rubric for A2 practice, Anatomy for
an interactive isometric figure and a separate private workspace for matt-teach.
It correctly stopped before saving learner data. No repeated question or
routing error was observed.
