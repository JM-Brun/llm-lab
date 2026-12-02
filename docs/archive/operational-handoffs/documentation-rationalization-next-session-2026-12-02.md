# Documentation rationalization — next-session handoff (2026-12-02)

**Purpose:** resume the documentation cleanup without repeating completed work or creating a documentation-side backlog.

**Authority:** GitHub Issues and Pull Requests remain the sole operational backlog. This dated handoff is a one-session navigation aid. Re-check every linked issue and the current files on `main` before acting; do not maintain this file as a status register.

## 1. Session outcome — completed

The following PRs are merged into `main`; the CI, Quarto site and secret-scanning workflows all completed successfully on their final PR heads:

- [#1941](https://github.com/JM-Brun/llm-lab/pull/1941) — establish the documentation ownership map and separate strategy, contracts, audits and archive from operational tracking.
- [#1942](https://github.com/JM-Brun/llm-lab/pull/1942) — archive superseded implementation plans and handoffs; clarify that the full curriculum and page-harmonization documents are specifications, not execution queues.
- [#1943](https://github.com/JM-Brun/llm-lab/pull/1943) — archive the superseded architecture-audit handoff and completed computational-spine integration plan.
- [#1944](https://github.com/JM-Brun/llm-lab/pull/1944) — archive completed language-representation, text-data, positional-embedding and PR #422 handoffs.
- [#1945](https://github.com/JM-Brun/llm-lab/pull/1945) — move completed Review-route and visual-route audit evidence into `docs/audits/`, retain compatibility pointers, and expose the audit directory in the documentation index.

No issues were created, closed or reprioritized by this cleanup. No new workflow, registry, validator or automation was introduced.

## 2. Invariants to preserve

1. **One operational backlog:** GitHub Issues/PRs own actionable work, priority, ownership, dependencies, discussion, evidence and lifecycle.
2. **Documentation has distinct roles:**
   - architecture/contracts define stable semantics, invariants and canonical ownership;
   - curriculum/roadmap documents define scope, learning dependencies and strategic direction;
   - audits preserve observations, evidence, limitations and decisions;
   - archives preserve superseded plans and historical rationale;
   - indexes route readers to these sources but do not replicate their contents.
3. When a document mixes durable decisions and implementation actions, retain the durable decision in its canonical document and point to the existing owner issue for action.
4. Preserve historical evidence and compatibility paths where issue bodies or other documents may link to them. Do not mass-delete or rename based on filename alone.
5. An unchecked box is not automatically a live task. Reconcile it against current issue state and acceptance evidence before changing it.

## 3. Next review sequence

The following are **document-review targets**, not a new task backlog. Process one coherent group at a time; stop when the live issue and canonical-contract boundaries are clear.

### A. Reconcile stale learning-map and route checklists first

**Files:**
- `docs/learning-map-review.md`
- `docs/learning-route-reconciliation-2026-11-05.md`

Why these come first:
- `learning-map-review.md` still has 17 unchecked boxes. Several linked implementation issues are already closed: #415, #417, #429, #424 and #422. The current open owners include #337 (published FR/EN curriculum-map rendering/navigation) and #416 (human validation of touch interaction in the conceptual graph).
- `learning-route-reconciliation-2026-11-05.md` retains four unchecked items. Most of its original reconciliation/sidebar issues (#225, #355, #514, #517 and related issue references) are closed; #337 remains open. Learner evidence must be checked against the current owner, notably #447, rather than inferred from CI.

Recommended treatment:
1. Re-read the current issue bodies/comments for #337, #416 and #447.
2. Map each remaining checkbox to one of: completed evidence, stable design decision, unresolved question, or existing issue acceptance criterion.
3. Remove completed execution checklists from these documents only after preserving useful evidence and decisions.
4. Keep a concise topology/route explanation and links to canonical contracts. Point remaining rendered-map work to #337, graph interaction validation to #416, and learner evidence to its current owner.
5. Do not create a replacement checklist or a new issue for each stale checkbox.

### B. Separate the knowledge-interoperability contract from implementation tracking

**File:** `docs/knowledge-architecture-interoperability.md`

This document is different from the completed audit snapshots: it contains substantive relation semantics and cross-graph interoperability rules that should not be archived wholesale. Its remaining work sections include unchecked items associated with active issues #512, #1233, #1211 and #1306.

Recommended treatment:
1. Preserve the stable relation contract, identity/direction semantics, evidence requirements and explicit prohibition on inferring prerequisites from generic graph edges.
2. Inspect the latest state and acceptance criteria of #512, #1233, #1211 and #1306.
3. For each unchecked item, identify its canonical contract/validator owner and its existing issue owner.
4. Retain only durable contract requirements in this document. Replace operational sequencing and duplicate checklists with concise issue references.
5. Do not create a new registry or validator merely to make the document appear complete; reuse the current graph-family owners and validation boundaries.

### C. Review older site-wide/editorial audits as evidence, not as a combined mega-plan

Candidates:
- `docs/site-wide-pedagogical-editorial-audit-2026-11-05.md`
- `docs/high-level-adversarial-site-review-2026-10-30.md`
- `docs/editorial-boundary-audit.md`
- `docs/editorial-boundary-audit-2026-11-04.md`
- `docs/formative-activity-inventory.md`

Known issue-state clues from this session (recheck before use):
- #329 and #341 are open human-validation owners; #337 is open for rendered curriculum/navigation.
- #320, #347, #368, #535, #537, #539, #540 and #541 are closed.
- #130 remains open; #87 and #82 are closed.
- #23 is closed.
- The formative inventory references older work including #313, #320, #220 and #87; verify whether any durable activity-design contract remains before retiring it.

Recommended treatment:
1. Read each audit's findings and evidence before deciding its lifecycle.
2. Keep scientific/editorial criteria that are still canonical and not duplicated elsewhere.
3. Where an audit is complete, move the full report to `docs/audits/` and leave a compatibility pointer only if stable links need it.
4. Where human validation remains open, point to the existing issue and preserve the audit method/evidence. Do not claim accessibility or learner effectiveness from automated rendering alone.
5. Avoid merging distinct audits into one large document; keep provenance and scope explicit.

## 4. Documents deliberately not targeted for cleanup in the next pass

These were inspected and have a defensible current role:

- `docs/advent-calendar-next-steps.md`: retain as an editorial navigation/ownership snapshot. It explicitly says GitHub is authoritative, links the current collection owners (#1513, #1664, #1926) and day owners, and distinguishes canonical editorial documents from evidence. It is not a second checklist. Recheck issue states when using it, but do not rewrite it merely because it contains an owner table and a dated evidence snapshot.
- `docs/understand-route-improvement-register.md`: retain as a catalogue of audit hypotheses and possible improvements, not a task register. Its impact labels are not GitHub priority labels.
- `docs/page-audit-inventory.md`, `docs/llm-overview-content-inventory.md`, `docs/revision-resource-contract.md` and `docs/revision-resource-inventory-2026-11-19.md`: preserve as dated evidence or canonical technical semantics; do not turn inventories into execution queues.
- `docs/computational-curriculum-reorganisation.md`: retain as curriculum/architecture explanation unless a current issue demonstrates a specific contradiction.
- `docs/formative-sequence-text-to-representations.md`: its visible checkboxes were completed; preserve the sequence/design evidence rather than treating it as an open backlog.
- `docs/knowledge-preservation-ledger.md` and `docs/practice-companion-inventory-2026-12-01.md`: their audit evidence has already been moved under `docs/audits/`; keep the root compatibility pointers.

## 5. Execution protocol for the next session

1. Start from the current `main`; verify the merge state of #1941–#1945 and read this handoff only as a historical map.
2. Select one review group from section 3. Do not process every candidate in one PR.
3. Check all referenced issues and PRs live. A dated document's status table is not authoritative.
4. Decide the document's role before editing: contract, strategy, index, evidence, or superseded handoff.
5. Preserve useful material. Prefer a concise root pointer plus a full audit/archive copy over deletion when stable links or rationale matter.
6. Validate all changed relative Markdown links and check that root pointers target existing files.
7. Update `docs/README.md` only if a canonical entry point or navigation route changes. Keep `docs/archive/README.md` aligned with archive lifecycle rules.
8. Open one focused PR describing the document-role changes, preserved evidence, issue owners consulted and validation performed. Do not open a PR for a speculative cleanup without a clear duplication or lifecycle defect.

## 6. Completion test

A cleanup batch is complete only when:
- no active document duplicates GitHub task state or maintains an independent execution checklist;
- durable contracts and scientific/editorial evidence remain accessible;
- every remaining actionable follow-up points to an existing current issue/PR;
- historical evidence and necessary compatibility paths are preserved;
- links resolve and the documentation index still routes readers correctly;
- no new backlog, parallel registry, workflow or automation has been introduced.

**Stop condition:** if a document is already a clear contract, evidence record or navigation aid, leave it alone. Rationalization means clarifying ownership and lifecycle, not minimizing the file count.
