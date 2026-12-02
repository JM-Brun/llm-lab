# Documentation rationalization — follow-up handoff (2026-12-02)

**Purpose:** record the verified stopping point after the documentation-rationalization batch and give the next session a small, evidence-led continuation path.

**Authority:** GitHub Issues and Pull Requests remain the sole operational backlog. This dated handoff is a navigation aid, not a task register. Re-check live issue and PR state before acting.

## 1. Verified stopping point

The documentation-rationalization work from the previous handoff is complete through the following merged PRs:

- [#1947](https://github.com/JM-Brun/llm-lab/pull/1947) — establish the session handoff and review sequence.
- [#1948](https://github.com/JM-Brun/llm-lab/pull/1948) — reconcile learning-map and route review ownership.
- [#1950](https://github.com/JM-Brun/llm-lab/pull/1950) — clarify knowledge-interoperability contract ownership.
- [#1952](https://github.com/JM-Brun/llm-lab/pull/1952) — archive dated editorial audits and retain stable entry points.
- [#1953](https://github.com/JM-Brun/llm-lab/pull/1953) — reconcile formative-activity inventory status.

At the time this handoff was prepared, #1952 and #1953 were both closed as merged. Their final PR-triggered workflow runs (Quarto site, Secret scanning and CI) completed successfully. The earlier #1948 and #1950 PRs were also merged after their required checks passed.

No new issue, workflow, validator, registry or parallel backlog was introduced by this batch.

## 2. What the completed changes established

- Learning-map and route documents retain durable architecture, evidence boundaries and canonical issue ownership rather than stale execution checklists.
- The knowledge-interoperability document remains a contract; implementation work is routed to its existing issue owners rather than duplicated in prose.
- Dated editorial audits are preserved under `docs/audits/`, with compatibility entry points where historical links need to keep working.
- The formative-activity inventory remains a traceability/design artifact. Integration of TR-A/B/C is not represented as proof of learner mastery, retention or intervention effectiveness.
- Human validation remains distinct from automated CI. Automated rendering or link checks do not establish screen-reader usability, touch interaction quality or learning effectiveness.
- `docs/README.md` remains the documentation navigation layer; GitHub Issues/PRs remain authoritative for live work.

## 3. Next-session continuation

Do not restart the rationalization exercise from the beginning. Use this bounded sequence.

### A. Verify the merged state on current `main`

1. Confirm #1947, #1948, #1950, #1952 and #1953 are merged and their changes are present on the current default branch.
2. Check that the root compatibility paths retained by #1952 and #1953 still point to the intended archived audit/inventory content.
3. Validate relative links in the moved audit reports and their compatibility pointers. Include both FR/EN page references where present.
4. Check the documentation index routes to the audit directory and to the current handoff. Fix only concrete broken or stale navigation.
5. If the checks pass, record the verification in the relevant PR or session summary and stop; do not create a cleanup PR merely to restate success.

### B. Resume substantive work only from existing issue ownership

The documentation pass exposed or clarified these boundaries. They are pointers to existing work, not new tasks:

| Area | Existing owner | Boundary to preserve |
|---|---|---|
| Cross-cutting learning-design coordination | [#130](https://github.com/JM-Brun/llm-lab/issues/130) | Overall learning-design coherence; do not turn it into a duplicate checklist |
| Rendered curriculum/navigation crosswalk | [#337](https://github.com/JM-Brun/llm-lab/issues/337) | Published FR/EN navigation and curriculum rendering |
| Concept-graph human validation | [#416](https://github.com/JM-Brun/llm-lab/issues/416) | Graph-specific interaction and human review, not general site accessibility |
| Exercise-hub manual accessibility/semantic checks | [#329](https://github.com/JM-Brun/llm-lab/issues/329) | Manual checks not proven by automated CI |
| Homepage manual accessibility/responsive review | [#341](https://github.com/JM-Brun/llm-lab/issues/341) | Homepage-specific human validation |
| General menu/resource-map accessibility | [#1928](https://github.com/JM-Brun/llm-lab/issues/1928) | Cross-site navigation accessibility; distinct from graph-specific validation |
| Learner pilot | [#447](https://github.com/JM-Brun/llm-lab/issues/447) | Learner evidence; not interchangeable with automated checks or the TR-A/B/C inventory |

Before choosing one of these areas, fetch its current issue body, comments, linked PRs and acceptance criteria. The table captures the ownership established during this documentation pass; it is not a claim that every issue is still open.

### C. Re-open document cleanup only when evidence warrants it

The following documents were intentionally retained in their current roles during the previous pass:

- `docs/advent-calendar-next-steps.md` — editorial navigation and ownership snapshot.
- `docs/understand-route-improvement-register.md` — catalogue of audit hypotheses, not a task register.
- `docs/page-audit-inventory.md`, `docs/llm-overview-content-inventory.md`, `docs/revision-resource-contract.md` and `docs/revision-resource-inventory-2026-11-19.md` — inventories/evidence and technical semantics.
- `docs/computational-curriculum-reorganisation.md` — curriculum and architecture explanation.
- `docs/formative-sequence-text-to-representations.md` — completed sequence/design evidence.
- `docs/knowledge-preservation-ledger.md` and `docs/practice-companion-inventory-2026-12-01.md` — compatibility pointers to audit evidence.

Do not revisit these merely because they are dated, contain tables, or mention issues. Reopen one only if a current issue, broken link, conflicting canonical contract or demonstrated duplication provides a concrete reason.

## 4. Explicit non-goals

- Do not create a second backlog in Markdown, a new umbrella issue, or one issue per stale checkbox.
- Do not infer live issue state from dated documents; query GitHub.
- Do not claim accessibility, learner effectiveness, mastery or retention from CI success.
- Do not archive canonical contracts, source evidence or scientific/editorial criteria simply to reduce the number of files.
- Do not introduce new workflows, registries, validators or automation for documentation housekeeping.
- Do not broaden this work into a general rewrite of the learning path or knowledge graph.

## 5. Completion / stop condition

This handoff is consumed when the next session has verified the merged state and either:
- confirmed there are no concrete documentation/navigation regressions, then stopped; or
- selected one existing issue as the next substantive work item and continued within that issue's acceptance criteria.

Any newly discovered actionable work must be recorded in the appropriate existing GitHub issue, or in a new issue only when no suitable owner exists. Do not keep this handoff updated as a live status document.

**Previous session map:** [documentation-rationalization-next-session-2026-12-02.md](documentation-rationalization-next-session-2026-12-02.md).
