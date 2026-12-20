# Execution Plan Resource

ID: #145_PLAN_1220
PRIORITY: [NORMAL]
TITLE: Interactive demonstrations for the remaining Computer Networking chapters
CREATED: 2026-12-20
STATUS: active
REFERENCES:
- [Course](../../../Lessons/computer-networking/README.md)
- [Mentor](../../../Lessons/computer-networking/MENTOR.md)
- [Lesson Path](../../../.agents/skills/lesson-path/SKILL.md)
- [Five-layer reference](../../../Lessons/computer-networking/01-network-fundamentals/05-five-layer-model/README.md)

## Outcome

Each of the remaining 50 chapters has a source-backed demonstration combining motion, animation and interactive simulation within one Level 1 answer. Learners predict, change one input, observe the first divergence and explain its consequence, then retry.

## Context and Authority

Planning only. Wait for an explicit execution request before spawning any workers or editing lessons. No scheduling, commits or pushes. The existing Five-layer Model and skill have pending edits. Preserve them. Exclude the reference chapter, overview, navigation groups and other courses from rollout.

## Scope and Approach

1. Reconcile the outline, nested chapter paths, sources and local changes. Record hashes and an ownership list. Resolve inventory drift before assigning work.
2. Spawn ten independent workers in parallel, one per row, in waves if slots are limited. First collect a design for each chapter with its misconception, citation, changing variable, state sequence and two expected outcomes. Examples below illustrate one topic per group.
3. The coordinator alone extends shared validation and HTML rendering where necessary. The existing packet journey is specific to PPP. Use appropriate models for sequences, routing decisions, queues and evidence timelines. Keep data declarative and maintain skill mirrors. Verify a representative example per renderer before freezing the interface.
4. Resume workers in parallel. Each writes only assigned chapter JSON, generated HTML and affected local glossaries or links. Preserve Vietnamese explanations, existing questions, citations, learner notes and plans. Return proposed course glossary entries to the coordinator. Use offline synthetic data only.
5. Coordinator merges shared glossary changes, reviews behavior against sources and runs the checks below. Return failures to the owning worker and rerun affected checks.

| Worker | Exclusive group except Five-layer Model | Chapters | Example experiment |
| --- | --- | ---: | --- |
| 01 | [01-network-fundamentals](../../../Lessons\computer-networking\01-network-fundamentals/README.md) | 4 | Change the destination network and trace which link is needed |
| 02 | [02-physical-and-data-link](../../../Lessons\computer-networking\02-physical-and-data-link/README.md) | 5 | Change a VLAN and compare frame delivery |
| 03 | [03-ip-and-routing](../../../Lessons\computer-networking\03-ip-and-routing/README.md) | 7 | Change the prefix length and observe the next hop |
| 04 | [04-transport-layer](../../../Lessons\computer-networking\04-transport-layer/README.md) | 5 | Drop one SYN-ACK and follow the retry |
| 05 | [05-application-layer](../../../Lessons\computer-networking\05-application-layer/README.md) | 6 | Compare a cached DNS answer with a cache miss |
| 06 | [06-network-security](../../../Lessons\computer-networking\06-network-security/README.md) | 6 | Change the requested hostname and observe certificate validation |
| 07 | [07-traffic-management](../../../Lessons\computer-networking\07-traffic-management/README.md) | 4 | Mark a backend unhealthy and trace the next request |
| 08 | [08-network-performance](../../../Lessons\computer-networking\08-network-performance/README.md) | 4 | Change the bottleneck rate and observe queue growth |
| 09 | [09-cloud-and-container-networking](../../../Lessons\computer-networking\09-cloud-and-container-networking/README.md) | 5 | Remove a service endpoint and trace discovery |
| 10 | [10-network-troubleshooting](../../../Lessons\computer-networking\10-network-troubleshooting/README.md) | 4 | Reveal a failed DNS lookup and trace missing downstream events |

## Risks and Recovery

If a file changed outside its assignment, pause that file and reconcile with its owner. Never reset the tree. Keep a per-chapter record of paths, hashes, checks and blockers to resume unfinished work. If a source cannot support an outcome, mark it pending. Avoid cosmetic reuse by requiring an observable change in the model. Fall back to discrete readable states for reduced motion.

## Progress

- [x] Inventory planned across ten groups. Execution deferred.
- [ ] Confirm baseline and assign workers.
- [ ] Review 50 designs and validate shared renderers.
- [ ] Build and test 50 chapters.
- [ ] Reconcile coverage and document exceptions.

## Validation

For each chapter run the SDH builder with --require-visual and the applicable source root. Compare a temporary --out rebuild byte for byte. Confirm URL evidence manually. Check glossary coverage and links. Verify no answers leak before reveal. Test normal and changed paths offline, including the first divergent state, final outcome, pause, back, replay, retry, keyboard, narrow viewport and reduced motion. Check quizzes and the seven-day plan. Recheck Five-layer Model without rewriting it.

Report paths, source checks, both observed outcomes and untested cases per chapter. Require 50/50 new demonstrations and 51/51 overall including the reference. Separate automated checks from learner evidence.

## Result

Pending execution. No learner outcomes measured.
