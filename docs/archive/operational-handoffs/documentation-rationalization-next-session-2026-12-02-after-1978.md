# Documentation rationalization — next-session handoff (2026-12-02, after PR #1978)

**Purpose:** define the next bounded review after the dated-audit relocation batch. This is a session handoff and decision guide, not an operational backlog.

**Authority:** GitHub Issues and Pull Requests remain the sole source of actionable work, priority, ownership and status. Re-check the default branch and issue state before acting. Do not copy issue checklists into this document.

## 1. Verified stopping point

The preceding lifecycle pass is merged:

- [PR #1978](https://github.com/JM-Brun/llm-lab/pull/1978) — classify six dated reports under `docs/audits/`, move the superseded Understand-route proposal to `docs/archive/route-audits/`, retain seven short compatibility pointers and add the audit lifecycle guide.
- The six reports retained as dated evidence are the guided-route page review, knowledge-tooling reliability audit, learner-journey audit, learning-path audit, scalability/capacity audit and concept-registry validation benchmark.
- `understand-llms-route-audit-2026-11-09.md` is preserved as a superseded route-design proposal in `docs/archive/route-audits/`.
- The misconceptions and pedagogical-coverage proposal was deliberately left at the root because [issue #1633](https://github.com/JM-Brun/llm-lab/issues/1633) remains open.
- No new issue, registry, workflow, validator, automation or Markdown backlog was introduced.

At the current `main` snapshot used to prepare this handoff, `docs/audits/` contains 56 report files plus its README. This count is a navigation aid, not a quality or obsolescence metric.

## 2. Invariants

1. **One operational backlog:** GitHub Issues/PRs own live work. Audit reports may cite those owners but must not reproduce their status, priority, assignees or execution sequence.
2. **Classify by function, not filename or age:** a dated document may be a contract, experiment record, benchmark, decision, inventory, audit or handoff. Its date alone does not justify moving or archiving it.
3. **Preserve evidence before retiring recommendations:** retain source provenance, commit/run/configuration details, raw measurements where useful, limitations, human-review evidence and decision rationale.
4. **Do not treat old findings as current defects:** revalidate against current `main` and the relevant acceptance criteria before proposing code or content changes.
5. **Do not archive canonical semantics:** move durable rules into their canonical owner only after confirming the destination and preserving traceability.
6. **Avoid compatibility-pointer sprawl:** retain a pointer only when a real inbound reference, stable public path or useful navigation contract warrants it. Otherwise update the consumers directly.
7. **No housekeeping infrastructure:** do not create a new workflow, validator, registry, dashboard or per-document report for this review.

## 3. Next review: the existing audit corpus

Review the 56 reports in `docs/audits/` as a corpus, but do not process them as a blind batch. First build a lightweight mental/content map from the existing files and their links; do not create a second catalogue unless a concrete navigation failure demonstrates the need.

### A. Review overlapping audit families

Use the report contents, conclusions and referenced canonical owners to test whether these apparent clusters actually overlap:

- **Routes, curriculum and learner journey:** route reconciliation, Understand/Build/Deepen boundaries, page-group reviews, learner-journey evidence, route continuity and learning-path audits.
- **Visual and page-level reviews:** the cumulative page-audit evidence log, visual-audit pilots, priority-page reviews, rendered-map reviews and QKV current-render review.
- **Representations, QKV and attention:** QKV pedagogical/visual audits, contextualized-representation research, representation audits and the computational-route audits.
- **Training, inference and prediction:** training/inference concepts, prediction-stage evidence, training-example practice gaps/transfer and the training-loop audit.
- **Editorial and coverage boundaries:** site-wide pedagogical/editorial reviews, editorial-boundary audits, lesson contracts, calendar redistribution and practice-companion inventories.
- **Architecture, registries and technical reliability:** concept metadata/relation reviews, extraction-history reconciliation, critical invariants, registry benchmarks, scalability/capacity and test-suite KPI evidence.
- **Cross-domain pilots and empirical bridges:** cross-domain bridge baselines, attention/compression pilots and the empirical LLM bridge.

These are review lenses, not pre-approved merge groups. Do not combine reports merely because their filenames share a topic.

For each family:
1. Read the report's purpose, method, scope, evidence, limitations, conclusions and proposed follow-up.
2. Compare its durable conclusions with the current canonical document, schema, graph, route or experiment protocol it refers to.
3. Check referenced issues and PRs live. A closed PR is evidence of a change, not by itself proof that every audit recommendation was implemented.
4. Distinguish: (a) still-useful dated evidence, (b) durable contract content that belongs in a canonical owner, (c) superseded recommendation, (d) completed handoff/status snapshot, and (e) genuinely unresolved question with an existing issue owner.
5. Look for duplicated full content, contradictory rules, stale status claims and references that no longer resolve.
6. Make a change only when the lifecycle or ownership is demonstrably wrong. Otherwise leave the report intact.

### B. Decide the treatment only after comparison

- **Keep in `docs/audits/`:** dated observations, reproducible measurements, review evidence and limitations that remain useful for understanding or verifying decisions.
- **Move to `docs/archive/`:** superseded proposals, consumed handoffs and snapshots whose primary value is historical. Keep provenance and compatibility only where justified.
- **Extract to a canonical owner:** stable semantic rules, architecture contracts or reusable editorial criteria that are still authoritative. The audit should then retain the dated evidence and point to the canonical owner.
- **Retire a recommendation in place:** when it is superseded but the report itself remains valuable, add a concise lifecycle note rather than rewriting the historical conclusion.
- **Leave unchanged:** when the report already has a clear role and contains no harmful duplication or stale operational claim.

Do not rewrite historical findings to make them agree with today's architecture. Record the later decision and link to it.

## 4. Separate treatment for the misconception-coverage proposal

`docs/misconceptions-and-pedagogical-coverage-audit-2026-11-25.md` remains associated with open [issue #1633](https://github.com/JM-Brun/llm-lab/issues/1633). It is neither a completed audit snapshot nor an ordinary archive candidate.

The issue's current next tranche explicitly requires the six-case evidence pilot before creating `data/misconceptions.yml`, a validator or a generated view. The proposal contains a taxonomy, a coverage-evidence scale, schema ideas and experiment proposals; these must not be mistaken for an implemented registry or executed experiments.

When this document is revisited:
- preserve the existing issue as the action owner;
- compare durable taxonomy and evidence criteria with current concept/domain/resource registries, computational graph, guided route and Practice model;
- keep the distinction between pedagogical coverage, conceptual relations, computational relations and route prerequisites;
- do not create a parallel ontology or registry until the six-case pilot proves the minimal schema and its need;
- do not move the document wholesale into `docs/audits/` while its design and pilot remain active.

## 5. Subsequent scope: remaining root-level documentation

Only after the audit-corpus review, inspect the remaining root documents whose role is ambiguous or whose operational content may duplicate GitHub. Include dated experiments, decisions, inventories and source-reconciliation notes only when a concrete duplication, stale contract or broken navigation is found.

For each candidate, establish:
- its intended reader and canonical responsibility;
- whether it is a current contract, strategy, index, evidence record, experiment, inventory or historical handoff;
- which current documents or data files own the same subject;
- whether the document contains unique evidence or merely repeats current issue state;
- actual inbound references from Markdown/Quarto, YAML/JSON, scripts/tests/workflows and GitHub discussions where accessible.

Do not mass-move dated root documents. In particular, keep the misconception proposal separate as described above, and do not assume that cross-domain pilots, decision records, learner feedback or inventories are audits simply because they have dates.

## 6. PR and validation discipline

Use one focused PR for a coherent set of verified lifecycle corrections. Avoid one PR per report and avoid a large “clean everything” PR.

Before editing:
- refresh `main` and confirm no newer PR has changed the target files;
- read the relevant reports and canonical owners in full;
- verify issue/PR references and actual inbound consumers;
- decide whether the evidence is unique and what the correct destination is.

After editing:
- preserve useful evidence, dates, source citations, commit/run/configuration details and limitations;
- update relative links and stable anchors;
- validate every changed link and compatibility pointer against the resulting tree;
- update `docs/README.md` or `docs/archive/README.md` only if navigation or lifecycle rules actually change;
- report exactly what was inspected, what was changed and what was deliberately left alone;
- do not infer CI success or learner/accessibility outcomes without corresponding evidence.

## 7. Stop conditions

The rationalization pass is complete when:
- every reviewed document has a defensible role and canonical owner;
- no report presents stale issue state as current execution status;
- durable contracts and unique scientific/pedagogical evidence remain accessible;
- superseded proposals and consumed handoffs are clearly historical;
- actionable follow-up remains in existing GitHub Issues/PRs;
- links and necessary compatibility paths resolve;
- no parallel backlog or unnecessary maintenance machinery has been introduced.

A document that is useful and correctly classified is not a cleanup target. The objective is clear ownership, evidence preservation and low maintenance cost—not the smallest possible number of files.

**Previous handoffs:** [next-pass handoff](documentation-rationalization-next-pass-2026-12-02.md), [follow-up handoff](documentation-rationalization-follow-up-2026-12-02.md), and [initial next-session handoff](documentation-rationalization-next-session-2026-12-02.md).
