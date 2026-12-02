# Documentation rationalization — next-pass handoff (2026-12-02)

**Purpose:** preserve the verified result of the December 2 curriculum/documentation cleanup and define a safe entry point for the remaining document-lifecycle review.

**Authority:** GitHub Issues and Pull Requests remain the sole operational backlog. This handoff is a dated navigation aid, not a task register. Re-check the default branch, issue state, PRs and references before acting.

## 1. Verified stopping point

The current documentation-rationalization batch is merged:

- [#1962](https://github.com/JM-Brun/llm-lab/pull/1962) — move the dated learning-route reconciliation evidence to `docs/audits/`, retaining its compatibility pointer.
- [#1965](https://github.com/JM-Brun/llm-lab/pull/1965) — move the cumulative page-audit evidence log to `docs/audits/`, preserve the full ledger and keep a small root pointer.
- [#1967](https://github.com/JM-Brun/llm-lab/pull/1967) — extract the dated Raschka source-to-site coverage reconciliation from the active curriculum plan into `docs/audits/`.
- [#1971](https://github.com/JM-Brun/llm-lab/pull/1971) — define canonical document ownership in `full-curriculum-plan.md` and preserve its superseded editorial-architecture/Wiki-boundary/coordination proposal under `docs/archive/retired-designs/`.
- [#1973](https://github.com/JM-Brun/llm-lab/pull/1973) — remove duplicate learning-route and sequencing material from the curriculum plan.

For #1973, all six check runs completed: Test suite, Quarto site/browser audit, Python quality/domain checks and secret scanning succeeded; the two opt-in checks were skipped as configured. The PR was squash-merged. Verify the current default branch before relying on these statements in a later session.

## 2. Resulting document responsibilities

`docs/full-curriculum-plan.md` is now a **topic/source coverage assessment**, not a second table of contents, learning-path definition, editorial contract or execution schedule.

Its canonical references are:

- `learning-path.md`: Understand and Build progression, prerequisites, milestones and learning dependencies.
- `canonical-computational-spine.md` and `data/computational-graph.yml`: shared computation and its distinct inference, scoring/evaluation and training uses.
- `content-section-mapping.md`: page-level content ownership and destination classification.
- `reader-experience-and-editorial-method.md`: page roles, scientific quality, source synthesis, experiments and practice companions.
- `editorial-boundary-audit.md`: public LLM application versus general foundations.
- `safe-wiki-llm-lab-coordination-plan.md`: cross-repository coordination procedure.
- `roadmap.md`: strategic direction and quality gates.
- `workflows/source-to-learning-system-integration.md` and `issue-governance.md`: source integration procedure and operational tracking boundary.

The former editorial proposal remains available as historical material at `docs/archive/retired-designs/full-curriculum-plan-editorial-architecture-2026-10.md`. It is not a current book outline or execution plan.

The root `docs/README.md` remains a navigation index. Dated audits belong in `docs/audits/`; superseded proposals and completed session handoffs belong in `docs/archive/`. GitHub Issues/PRs alone own live tasks, priority, assignees, dependencies and status.

## 3. Remaining document-lifecycle review

The next bounded review concerns a small group of dated documents that still sit at the root of `docs/`. The filenames suggest audit/evidence roles, but **do not move them as a batch until their actual role and references have been checked**.

### A. Likely dated audit/evidence candidates

- `guided-route-page-review-2026-11-09.md`
- `knowledge-tooling-reliability-audit-2026-11-05.md`
- `learner-journey-audit-2026-11-05.md`
- `learning-path-audit-2026-11-05.md`
- `understand-llms-route-audit-2026-11-09.md`
- `scalability-capacity-audit-2026-11-18.md`
- `concept-registry-validation-benchmark-2026-11-18.md`

The first six appear to be dated review/audit reports; the benchmark is reproducible measurement evidence and should be classified on its own merits, even if it is eventually colocated with the scalability audit. For each file:

1. Read the complete report, including conclusions, limitations, embedded issue references and any proposed next steps.
2. Separate durable contract/decision material from dated observations and stale execution sequences. Do not archive a canonical rule merely because it appears inside an audit.
3. Reconcile every action-like item against the current GitHub issue/PR owner. Keep only the existing references; do not generate replacement checklists or duplicate issues.
4. Search inbound references before moving: Markdown/Quarto, YAML/JSON, scripts/tests/workflows, GitHub Issues and PR descriptions/comments where accessible. Check both the filename and stable headings/anchors.
5. If it is a completed dated evidence report, move the full report to `docs/audits/`. Add a root compatibility pointer only when a real inbound reference or stable external path requires it; otherwise update references directly.
6. Rewrite relative links for the new location and validate every target. Preserve source URLs, dates, run IDs, raw measurement tables, limitations and provenance.

Do not infer that a report is complete solely from its date or title. In particular, learner-journey and route audits may retain human-validation evidence or open issue ownership that must remain explicit.

### B. Keep the misconceptions/coverage design document separate for now

`misconceptions-and-pedagogical-coverage-audit-2026-11-25.md` is not a straightforward archive candidate. In addition to its initial coverage audit, it contains a taxonomy of misconception families, a proposed coverage/registry model, experiment pilots, governance decisions and a proposed sequence for building that model.

Do not move or rewrite it wholesale. First compare its durable model with the existing concept/domain/page metadata registries, canonical computational graph, practice/experiment model and the current owners of its cited Issues. Then decide which parts are:

- durable taxonomy or editorial criteria that belong in an existing canonical owner;
- dated audit findings and evidence suitable for `docs/audits/`;
- experiments that belong with the existing experiment protocol/records;
- proposed implementation work that must be reconciled with existing Issues.

Only after that comparison should the document be split, condensed, or archived. Do not create the proposed registry merely because the audit recommends one; establish that the current models cannot express the required information and identify an existing issue owner first.

### C. Do not mass-move other dated root documents

Names containing dates do not establish an audit lifecycle. In particular, classify these independently and leave them untouched absent a demonstrated conflict:

- `cross-graph-pilot-attention-information-compression-2026-11-18.md`
- `cross-project-knowledge-management-transfer-2026-11-18.md`
- `holon-pilot-attention-composition-2026-11-30.md`
- `language-representation-bridge-decision-2026-11-27.md`
- `learner-feedback-main-path-2026-11-11.md`
- `revision-aid-inventory-2026-11-19.md`
- `revision-resource-inventory-2026-11-19.md`

These may be experiments, decisions, feedback or inventories rather than audits. Their lifecycle depends on their content and canonical owner, not their filename.

## 4. Review protocol and stop conditions

Use one coherent PR for a verified group of lifecycle moves, not one PR per file and not a mass cleanup of every dated document.

Before editing:
- refresh `main`, the target files and their current PR/Issue references;
- inspect the relevant canonical owners and confirm the audit's durable conclusions are already represented or identify where they belong;
- check inbound links, including anchors and non-Markdown consumers;
- decide whether a compatibility pointer is actually required.

After editing:
- preserve the complete evidence in the audit/archive destination;
- validate all relative links from the new file locations and all root pointers;
- update `docs/README.md` only if a navigation route or canonical entry point changes;
- update `docs/archive/README.md` only if archive lifecycle categories or rules change;
- confirm no operational task list has been recreated in Markdown.

Stop when the remaining files have clear owners and lifecycle, their useful evidence remains reachable, and all actionable work is already represented by current GitHub Issues/PRs. If a document is already a useful experiment, decision, contract, inventory or evidence report, leave it alone.

## 5. Explicit non-goals

- No second Markdown backlog, GitHub Project, umbrella issue or per-checkbox issue creation.
- No new workflow, registry, validator, automation or documentation pipeline for housekeeping.
- No deletion based on age, file size, naming pattern or apparent lack of links alone.
- No merging unrelated audits into a single report.
- No claims of learner mastery, accessibility conformance, scalability or model quality beyond the evidence actually recorded.
- No re-opening of the completed PRs above unless a concrete regression is found.

**Previous handoffs:** [initial rationalization handoff](documentation-rationalization-next-session-2026-12-02.md) and [intermediate follow-up](documentation-rationalization-follow-up-2026-12-02.md). They preserve earlier review history; consult this file for the next focused pass.
