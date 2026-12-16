# Agent context-loading guide

**Audience:** LLMs, SLMs and human contributors performing repository tasks.  
**Purpose:** load enough context to execute a task correctly while avoiding unnecessary repository-wide reading.

This guide defines a context-selection policy. It does not replace task-specific skills, normative workflows, canonical schemas or validators. When a specialist contract imposes a required read, follow it. This guide helps distinguish those requirements from conditional references and unrelated background.

## 1. Context-loading principle

Use **progressive, task-scoped context**:

1. Identify the requested outcome and the entity or system it changes.
2. Select the smallest relevant entry-point skill or workflow.
3. Read the canonical owner and the validator for the data being changed.
4. Load additional documents only when the task touches their domain or an unresolved issue requires them.
5. Stop loading context once the relevant ownership, procedure, invariants and evidence requirements are clear.

Do not read every architecture document, workflow, skill, registry or audit report as a default. Do not infer a contract from a filename or an old handoff when the current canonical owner is available.

## 2. Context levels

| Level | Load | Rule |
|---|---|---|
| **L0 — Orientation** | `AGENTS.md`, the user's request, and the [documentation index](README.md) only when repository-specific routing is needed | Establish safety rules and identify the task route. The project overview and this full guide are optional, not default context for every focused task. |
| **L1 — Task contract** | One entry-point skill/workflow, the canonical owner(s), and the directly relevant schema/validator | Required for execution. |
| **L2 — Conditional evidence** | Relevant existing records, prior audits, source dossiers, graph schemas, scientific references, templates, CI definitions or rendered pages | Load only when the task actually needs them. |
| **L3 — Cross-system review** | Interoperability architecture, impact analysis and multiple specialist skills | Only for changes spanning owners or when the task explicitly asks for a system-wide audit. |

L0–L3 are context-selection levels, not repository maturity levels or a fixed sequence of documents.

## 3. Task profiles

### A. Ingest one external source (extraction only)

**Start with**
- `.agents/skills/source-extraction/SKILL.md`
- [Source-to-learning system integration workflow](workflows/source-to-learning-system-integration.md), Phase A
- [Source-to-knowledge validation protocol](workflows/source-to-knowledge-validation.md), Phase A quality gate
- [Source catalogue schema](source-catalogue-schema.md)
- `data/source-taxonomy.yml`
- `data/sources.yml` and the target source's existing extraction record, if any

**Load conditionally**
- `data/domains.yml` when assigning a primary/secondary theme.
- `data/concepts.yml` when proposing links to existing concepts; do not create or mutate canonical concepts in extraction.
- `docs/computational-graph-schema.md` and `docs/canonical-computational-spine.md` only when the source contains computational/dataflow material.
- Visual-asset guidance and the asset register when figures/media are inspected or proposed for reuse.
- Existing source audits, comparison templates and linked primary sources when deduplication, verification or multi-source comparison requires them.

**Do not load by default**
- Every page in the learning site.
- Every concept record or every extraction record.
- All graph families.
- Page-group, learner-path or rendered-site audit skills.
- Integration-only materials unless the request explicitly includes integration.

**Phase boundary:** extraction records what a source contains. It does not edit published pages, canonical concept registries, computational graph data or generated projections. Integration is a separate reviewed phase.

### B. Integrate already-extracted knowledge

**Start with**
- `.agents/skills/knowledge-and-learning-integration/SKILL.md` (or the coordinating `source-to-learning-integration` skill when both phases are requested).
- Normative source workflow, Phase B, and the source validation protocol.
- The reviewed extraction record(s), relevant canonical concept/page/resource owners and the destination page(s).

**Load conditionally**
- Page-group/editorial audit skills when ownership, overlap or sequence changes.
- Knowledge-architecture audit skill when canonical concepts, relations, routes or graph models change.
- Scientific-content audit for disputed technical claims.
- Visual-asset audit for rights/provenance decisions.
- Rendered-site audit when visible behavior, navigation, responsive layout or accessibility is in scope.

Do not rescan trustworthy source records without a reason. An extracted contribution is not automatically accepted for integration.

### C. Audit pages, a section or a learning path

**Start with**
- `.agents/skills/audit-skill-routing/SKILL.md`
- `.agents/skills/page-group-audit/SKILL.md` when the target is a coherent page group; otherwise select the one specialist skill routed for the task.
- The target pages and their FR/EN counterparts where bilingual parity is in scope.
- Page metadata and the relevant route/section definition.

**Load conditionally**
- Neighboring pages and linked implementation pages where they affect the group.
- Scientific audit for disputed claims.
- Editorial-boundary audit for duplication or unclear ownership.
- Rendered-site audit for actual UI behavior.
- Knowledge-architecture audit only when canonical graph, metadata or route structures need to change.

Do not load source-ingestion procedures for a page audit unless source evidence itself is under review.

### D. Add or revise a learning page

**Start with**
- `.agents/skills/knowledge-change-workflow/SKILL.md`
- `.agents/skills/new-learning-page/SKILL.md` or the appropriate page/group specialist.
- [Learning path](learning-path.md), [content-section mapping](content-section-mapping.md), page metadata schema and page template guidance relevant to the destination.
- The canonical concept and source records that directly support the page.

**Load conditionally**
- The existing page family and its neighboring pages.
- Practice, Review, Build or Deepen contracts only if the page interacts with those spaces.
- Bilingual/rendered checks when page sources or navigation change.

Do not create a new page or registry solely because a new source or term exists.

### E. Change canonical knowledge or graph architecture

**Start with**
- `.agents/skills/knowledge-architecture-audit/SKILL.md`
- [Information architecture](information-architecture.md)
- The exact canonical registry/schema being changed.
- Its owning validator, tests and generated consumers.

**Load conditionally**
- [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md) for cross-model implications.
- [Knowledge architecture interoperability](knowledge-architecture-interoperability.md) for cross-family or cross-repository boundaries.
- Computational-spine/schema documents only for computational semantics.
- Source-lineage documents only for source/provenance semantics.
- Curriculum or page-navigation contracts only when those owners are affected.

Never introduce a second registry, taxonomy, graph or route to avoid understanding an existing owner.

### F. Query project structure or coverage

**Start with**
- [Site tooling guide](../site/tools/README.md)
- [Project Intelligence Layer](project-intelligence-layer.md)
- [Project metric registry](project-metric-registry.md) when interpreting reported metrics.

Use the current scripts and API documented there. Distinguish the default lightweight ProjectIndex from the opt-in evidence projection. Do not assume a unified CLI, complete cross-family coverage, recommendation engine or mutation API exists.

### G. Understand or change CI, tools and automation

**Start with**
- The specific tool's README/docstring/tests.
- The relevant workflow in `.github/workflows/`.
- The existing shared CI orchestration and the validator it invokes.

Load the architecture owner only when the tool's data contract or ownership changes. Do not add a workflow per concept, page or graph node.

## 4. Rules for choosing references

- **Canonical owner before summary:** use the registry/schema that owns the fact; use overviews to orient, not to replace it.
- **Current state before historical handoff:** inspect the current default branch and relevant open PR/issue before acting. A dated audit or session note is not current state.
- **One specialist at a time by default:** use the routing skill to choose the smallest sufficient set. Add another skill only for a distinct concern.
- **Conditional graph reading:** a source/page task does not require every graph schema. Load only graph families whose nodes or relations are touched.
- **No indiscriminate corpus loading:** use indexed queries and targeted file reads rather than reading all YAML records.
- **Generated output is not an owner:** inspect its source registry and generator before editing generated files.
- **No silent status promotion:** documented target, partial implementation, tested implementation and learner-validated behavior are different states.
- **No circular delegation:** when a specialist has been delegated by a coordinating skill, complete the assigned scope and return evidence rather than routing the task back to its caller.

## 5. Required task hand-off

For substantial work, return a compact, auditable hand-off:

**State checked (substantial or multi-session work):** record the check date/time with timezone, repository, inspected branch/ref and exact commit SHA. When multiple repositories materially affect the result, record each relevant repository state. Omit this line for small focused tasks, and do not duplicate state already unambiguously recorded in the linked issue or PR.

1. **Scope:** requested outcome and exact files/entities examined.
2. **Context loaded:** entry-point skill/workflow, canonical owners, schemas and conditional references actually read.
3. **Decisions:** accepted, deferred or rejected changes and their rationale.
4. **Changes:** exact files/registries/pages/relations changed; preserve source-to-destination traceability where applicable.
5. **Validation:** commands and results, with Python tests, validators, Quarto render, browser/accessibility checks and learner evidence reported separately.
6. **Limitations:** inaccessible sources, incomplete scans, unverified claims, missing mappings and unrun checks.
7. **Follow-up:** existing issue/PR owner or the smallest justified new work item.

Do not claim a task is validated merely because files were written or a static link check passed.

## 6. Freshness and evidence contract

For substantial or multi-session work, keep operational state separate from task intent and historical notes.

### Evidence states

Use these states precisely; they are not interchangeable:

1. **Specified** — the intended behavior and acceptance criteria are documented.
2. **Implemented** — the change exists in the inspected repository state.
3. **Statically reviewed** — relevant files, diffs, schemas or metadata were inspected; no runtime claim is implied.
4. **Tested** — named tests or checks were actually executed; report their exact scope and result.
5. **Verified** — the required end-to-end behavior was observed against the stated target and evidence is recorded.

A task may have different states for different components. Never promote the whole task to a higher state because one component or unrelated check passed.

### Check outcomes

For every relevant check, report one of:

- **Passed** — executed and passed.
- **Failed** — executed and failed; include the observed failure.
- **Blocked** — could not be executed because a prerequisite was unavailable.
- **Not run** — not attempted; do not imply a result.
- **Not applicable** — outside the task's acceptance criteria, with a brief reason when ambiguity is likely.

A missing runner, unavailable credential or unexecuted local command is not a test failure and is never a pass.

### Reconciliation rule

At the start of substantial resumed work:

1. Read the current owning issue/PR and its latest relevant comments.
2. Inspect the current target ref and exact commit SHA before relying on a dated snapshot.
3. Compare each inherited claim with its evidence and identify which files, paths or behaviors it actually covers.
4. Mark superseded counts and conclusions as historical; retain them only when useful to explain the change.
5. Recheck only claims affected by changed files, changed contracts or stale evidence. Do not repeat unaffected audits.
6. Record the new check timestamp, ref/SHA, evidence state, check outcomes and remaining gate in the owning issue/PR.

A changed HEAD does not invalidate every prior observation. It requires a targeted impact check: preserve claims whose evidence remains applicable and supersede only those whose supporting state changed.

Do not create a separate freshness registry or duplicate the owning issue's history. This contract extends the existing hand-off only for substantial work; focused tasks should retain a lightweight hand-off.

## 7. Context-efficiency acceptance tests

A context profile is useful only if it preserves correctness. Test it with representative tasks:

| Scenario | Expected behavior |
|---|---|
| Ingest a straightforward article | Agent identifies source schema, taxonomy, extraction destination and Phase A gate without loading all site pages or graph families |
| Ingest a computational tutorial | Agent additionally loads the computational graph contract because the source warrants it |
| Audit a group of lessons | Agent selects page-group audit and relevant route/page context without loading ingestion workflows |
| Revise a concept relation | Agent loads the concept owner, relation contract, validator and affected consumers—not the source-ingestion corpus |
| Query project coverage | Agent uses the documented read-only ProjectIndex tools and reports their actual coverage limits |
| Add a story to a calendar | Agent loads the editorial edition decision and relevant story template; it does not infer a curriculum prerequisite or assume a generic edition registry |

Review the task profile whenever a specialist skill's required reads, canonical owner or output contract changes. The guide should stay short enough to be useful to smaller models; detailed procedure remains in the specialist skill and normative workflow.
