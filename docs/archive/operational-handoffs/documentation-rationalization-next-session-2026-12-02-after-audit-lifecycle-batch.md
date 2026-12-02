# Documentation rationalization — next-session handoff (2026-12-02, after audit-lifecycle batch)

**Purpose:** preserve the verified stopping point after the December 2 audit-corpus reconciliation and give a future session a bounded continuation path.

**Authority:** GitHub Issues and Pull Requests remain the sole operational backlog. This handoff is a dated navigation aid, not a task register or status source. Re-check `main`, every linked issue/PR and the current file contents before acting.

## 1. Verified stopping point

### Completed documentation batches

The following PRs were merged during the December 2 rationalization work:

- [#1978](https://github.com/JM-Brun/llm-lab/pull/1978) and [#1980](https://github.com/JM-Brun/llm-lab/pull/1980) — establish the audit lifecycle, classify dated reports and document the next review sequence.
- [#1982](https://github.com/JM-Brun/llm-lab/pull/1982)–[#1985](https://github.com/JM-Brun/llm-lab/pull/1985) — reconcile the Understand-route, KPI/concept-card, concept-relation and consumed Surprisal handoff evidence.
- [#1986](https://github.com/JM-Brun/llm-lab/pull/1986)–[#1990](https://github.com/JM-Brun/llm-lab/pull/1990) — reconcile Practice inventories, Q/K/V rendered review, contextualized-representation research, Transformer-route browser evidence, PAGE-MAP and page-group/visual-route audits.

At the time this handoff was written, [#1991](https://github.com/JM-Brun/llm-lab/pull/1991) (calendar/cross-domain audits) and [#1992](https://github.com/JM-Brun/llm-lab/pull/1992) (Build/Raschka audits) remained open and mergeable. Verify their current status and checks before treating either as pending or complete.

The audit directory contained **56 audit reports plus its README** (57 files total) at the reviewed `main` snapshot. This is a navigation count, not a quality target. No mass archive or deletion was performed.

### Important reconciliations now recorded in the audits

- The PAGE-MAP `summary` validation follow-up is complete (#1759). The proposed `estimated_reading_minutes` PAGE-MAP field was not adopted; lesson-duration estimation has a separate contract (#1781).
- The page-group audit pilot's reusable methodological conclusions are incorporated into `.agents/skills/page-group-audit/`; the pilot's old action tables are historical.
- The visual-route audit now distinguishes merged route/stepper/accessibility changes (#522, #524, #528, #534, #535) from manual checks that remain separately owned.
- Calendar navigation redistribution is integrated (#1707), but editorial/learner acceptance for Day 01 remains under #1653; the corpus experiment is separately owned by #1605.
- The bounded cross-domain bridge pilot #1237 is complete. It must not be conflated with the broader open architecture/queryability work under #1233.
- The G0–G9 Build audit and Raschka Appendix D source review are historical evidence; current status is owned by canonical curriculum/status documents and #78/#656/#105 as applicable.
- Automated CI/render/browser evidence is not proof of manual accessibility, screen-reader/touch usability or learner outcomes.

## 2. Invariants for all future passes

1. **One backlog:** GitHub Issues/PRs own live actions, priority, ownership, discussion, dependencies and status. Markdown handoffs are not a second backlog.
2. **Classify by function, not age or filename:** distinguish contracts, strategy, indexes, audits/evidence, experiments, decisions, inventories and consumed handoffs.
3. **Preserve unique evidence:** retain source provenance, commit/run/configuration identifiers, raw measurements where useful, limitations, negative cases and decision rationale.
4. **Revalidate old findings:** an old audit is not proof of a current defect. Check the current default branch and the relevant acceptance criteria before proposing code or content changes.
5. **Do not overwrite historical truth:** where counts or conclusions have changed, preserve the old snapshot as historical and add a dated reconciliation with a traceable current source.
6. **Keep proof types separate:** structural validation, source/claim review, rendered browser checks, manual accessibility review and learner validation are different evidence classes.
7. **Avoid pointer and process sprawl:** retain compatibility pointers only for real inbound links or stable navigation needs. Do not add a workflow, validator, registry, dashboard or issue for housekeeping.
8. **Stop when the role is clear:** a useful and correctly owned evidence report is not a cleanup target simply because it is long or dated.

## 3. Next review sequence

Continue in bounded groups. Read the full report and its canonical owners before changing it; do not infer status from unchecked boxes alone.

### A. Architecture and source ingestion — first priority

Start with:

- `docs/audits/extraction-history-reconciliation-2026-11-19.md`
- `docs/audits/eng-02-critical-invariants-inventory-2026-11-18.md`
- `docs/audits/knowledge-tooling-reliability-audit-2026-11-05.md`
- `docs/audits/concept-registry-validation-benchmark-2026-11-18.md`
- `docs/audits/scalability-capacity-audit-2026-11-18.md`

**Extraction-history reconciliation:** the report records an earlier snapshot of 96 extraction files / 489 items and discusses 36 legacy `scan` blocks plus 28 `canonical_mapping` blocks. The current provenance owner [#1211](https://github.com/JM-Brun/llm-lab/issues/1211) records a later verified corpus of 138 extraction files / 654 items from PR #1856. Do not replace historical counts in the old report as if they were measured on the same commit. Determine which old scan/mapping comparisons remain valid under the current schema, whether later migrations changed their meaning, and whether a small dated addendum or a clear historical lifecycle note is the correct treatment.

For #1211, preserve its current ownership of source-specific dispositions and provenance. Its current body identifies:
- six `reviewed` sources whose no-extraction rationale still needs to be explicit;
- ten deferred sources whose access/relevance conditions should be checked, not blindly retried;
- two deliberately unlinked, partially integrated candidates (`bbycroft-llm-visualization` and `tensorflow-playground`);
- semantic review of the 17 observed locator types, especially heterogeneous `section` and `page` values;
- 46 unknown publication dates and 155 unknown licence statuses, which must remain unknown absent evidence;
- parsed review of empty `related.pages` / `related.concepts` and epistemic relation semantics;
- source-diversity work owned separately by #1741 and rights work by #156.

Do not turn this handoff into a duplicate of #1211. Consult #1226 for the closed structural extraction-contract/validator work; structural cleanliness does not prove locator precision, claim support or independent corroboration.

**ENG-02:** the inventory explicitly withdrew 48 grouped rows as a valid denominator and records ENG-02 as **not measured**. Issue #1269 is closed. Re-read `docs/project-kpis.md` and the current test/measurement owners before deciding whether any follow-up is still needed. Do not revive the old candidate denominator or claim mutation sensitivity without executed mutation evidence.

**Knowledge tooling:** the 2026-11-05 audit marks four findings as ported and several as not ported/not rechecked. Treat those remaining rows as hypotheses, not confirmed defects. Revalidate only when a current issue or reproducible failure provides a concrete reason; retain the benchmark's runner/fixture/commit limits.

### B. Scientific-resource coverage and curriculum evidence

Review as a coherent group, without duplicating the current curriculum plan:

- `raschka-coverage-reconciliation-2026-10-29.md`
- `raschka-appendix-d-training-loop-audit-2026-11-09.md`
- `training-inference-concepts-2026-11-06.md`
- `prediction-stage-2026-11-06.md`
- `language-modeling-deepen-follow-up-2026-11-26.md`
- `understand-lesson-contracts-2026-11-20.md`
- `understand-build-deepen-boundaries-pilot-2026-11-27.md`

Check each report against `docs/full-curriculum-plan.md`, `docs/learning-path.md`, `docs/project-status.md` and the canonical computational-spine/graph documents. Preserve source-specific coverage evidence and unresolved pedagogical distinctions, but move no topic inventory into a second table of contents or execution schedule. Verify #105 and the gated G8 work #656 before changing their status references.

### C. Q/K/V, representations and computational-spine audits

Review the remaining durable evidence:

- `qkv-pedagogical-audit.md`
- `qkv-visual-comparison-2026-11-12.md`
- `representations-pedagogical-audit.md`
- `concept-relation-edge-review.md`
- `three-slice-computational-route-audit-2026-11-09.md)
- `surprisal-pr-1924-validation-handoff-2026-12-01.md` (already has an archived destination and compatibility pointer; verify whether the pointer is still needed before any further change)

Distinguish source synthesis and conceptual decisions from rendered implementation evidence. Keep current manual Q/K/V and computational-spine validation under #1901, graph-specific touch validation under #416, general menu/resource-map accessibility under #1928, and the learner pilot under #447 (gated by #1901). Do not copy their checklists into reports or infer completion from merged implementation PRs.

### D. Visual-audit series and broad pedagogical/editorial reviews

Inspect the four visual-audit records together:

- `visual-audit-priority-pages-2026-11-26.md`
- `visual-audit-second-pilot-2026-11-26.md`
- `visual-audit-third-pilot-2026-11-26.md`
- `visual-audit-fourth-pilot-2026-11-26.md`

Determine whether they preserve distinct page samples, visual criteria or regression evidence. Consolidate only if the methods and evidence are genuinely duplicative; otherwise keep separate pilot records and point to the reusable method/skill.

Then compare, without assuming duplication:

- `editorial-boundary-audit-2026-10-27.md` and `editorial-boundary-audit-2026-11-04.md`
- `high-level-adversarial-site-review-2026-10-30.md`
- `site-wide-pedagogical-editorial-audit-2026-11-05.md`
- `learning-path-excellence-audit.md`
- `learning-path-learner-evaluation.md`
- `learning-evaluation-group-2026-11-06.md`
- `learner-journey-audit-2026-11-05.md`
- `learning-map-page-audit-2026-11-06.md`
- `guided-route-pattern-coherence-2026-11-09.md`
- `review-route-validation-2026-11-25.md`

Separate durable pedagogical criteria, dated learner/reviewer evidence and stale action lists. Verify current owners such as #130, #337, #447 and #1633 before recording follow-ups. Do not claim a learner study occurred unless the report contains participant/sample/method evidence.

### E. Root documentation and non-audit records — last

Only after the audit corpus is understood, revisit root `docs/` documents whose role is ambiguous or which demonstrably duplicate canonical contracts. Dated experiments, decisions, feedback and inventories are not automatically audits or archive candidates. The prior handoffs explicitly identified several documents to leave alone absent a concrete conflict; consult them rather than restarting that inventory.

For each candidate, establish its reader, canonical owner, unique information, actual inbound references (Markdown/Quarto, YAML/JSON, scripts/tests/workflows and GitHub discussions where accessible), and the smallest safe lifecycle correction.

## 4. Execution protocol

For each future batch:

1. Refresh `main`, the target files, current issue bodies/comments and relevant PR merge/check state.
2. Read the full candidate report and canonical owner; identify the report's audited commit and evidence type.
3. Compare claims and recommendations with current source, not only filenames, headings or link counts.
4. Decide among: retain as evidence; add a dated reconciliation; move to archive; extract a durable contract to its canonical owner; or leave untouched.
5. Check inbound links, anchors and non-Markdown consumers before moving or renaming. Add a compatibility pointer only when justified.
6. Preserve unique evidence and state precisely what was not tested.
7. Use one focused PR per coherent group, not one PR per file and not a mass cleanup.
8. Validate changed relative links, pointers and navigation against the resulting tree. Run relevant checks without triggering redundant CI where local validation suffices; never claim checks that were not run.

## 5. Stop conditions

The rationalization work is complete when:

- reviewed documents have a defensible role and canonical owner;
- stale statuses/checklists no longer masquerade as current task tracking;
- durable architecture, scientific and pedagogical evidence remains accessible;
- every actionable follow-up is already owned by a current GitHub issue/PR;
- necessary links and compatibility pointers resolve;
- no second backlog, unnecessary workflow, registry or validator has been introduced.

**Do not optimize for the smallest file count.** Retain a report when it preserves unique evidence, a reproducible measurement, a scientific comparison or a decision rationale. Stop a review group when its documents are already clear and current; do not manufacture edits to make a session appear productive.

**Previous handoffs:** [next-pass handoff](documentation-rationalization-next-pass-2026-12-02.md), [follow-up handoff](documentation-rationalization-follow-up-2026-12-02.md), and [post-#1978 handoff](documentation-rationalization-next-session-2026-12-02-after-1978.md).
