# Knowledge architecture interoperability

**Status:** concept-relation contract and 147-edge semantic review complete; broader cross-graph bridge coverage remains in progress — reconciled 2026-12-02  
**Cross-repository reference:** [Wiki Knowledge architecture contract](https://github.com/JM-Brun/wiki-knowledge/blob/main/docs/architecture/cross-repository-knowledge-architecture.md)

## Purpose and boundary

LLM Lab remains public, self-contained, and independently buildable. This note maps its existing knowledge structures to a technology-neutral contract; it does not introduce a dependency on the private Wiki Knowledge repository or copy its ingestion engine.

Keep three concerns distinct:

1. **Semantic model:** domains, canonical concepts, claims and typed relations.
2. **Holonic/operational model:** bounded responsibilities and artifact handoffs (intake, extraction, resolution, review, compilation, QA).
3. **Pedagogical projections:** guided learning route, implementation path, optional deep dives, source comparisons and exploratory concept/resource graph.

A concept graph is not the curriculum. A source graph is not the canonical concept registry. A source's teaching order is not automatically a prerequisite relation.

## Entity, epistemic and pedagogical boundaries

The project uses several related vocabularies, but they do not all denote canonical entities. Classify a record by the role it plays, not by the informal word used in an editorial discussion.

| Term | Meaning in LLM Lab | Current owner / representation | Boundary |
|---|---|---|---|
| **Concept / notion** | A durable, reusable referent with a language-independent identity and a bilingual definition. “Notion” is a prose synonym, not a second entity kind. | `data/concepts.yml`: stable `id`, bilingual `labels`/`definitions`, `importance`, domain memberships and published page references; concept-to-concept semantic edges are declared separately in the same registry. | A concept is not a page, source, extracted statement, activity, learning objective or arbitrary named phrase. `importance` (`core`, `supporting`, `specialized`) is a project importance annotation, not evidence confidence or learner mastery. |
| **Idea** | An informal umbrella word, not a sufficiently precise entity type. | Resolve each occurrence into its actual role: concept, proposition/claim, mechanism, method, derivation, assumption, result, limitation, pedagogical contribution, open question, etc. Existing extraction `kind` values provide this finer vocabulary. | Do not create an `ideas` registry or promote every interesting source phrase into a concept. |
| **Intuition / mental model / analogy** | An explanatory or pedagogical contribution that helps a learner interpret a mechanism or relationship. | Source-local extraction items (`mental-model`, `analogy`, and related kinds), optional `pedagogical_profile`/`pedagogical_assessment`, source-local pedagogical graph nodes, and ultimately authored page prose when selected for synthesis. | It is not automatically a scientific claim, a canonical concept, evidence for the mechanism, or a formal relation. Preserve its source, scope and limitations; distinguish analogy from literal mechanism. |
| **Claim / assertion** | A proposition attributed to a source, commenter, maintainer or published synthesis, with a scope and epistemic status. | Source-scoped extraction item (`kind: claim` or a more specific kind), exact locator, optional voice provenance, evidence kind/confidence/scope/assumptions/limitations and, where applicable, separate verification metadata. | The current project has no general-purpose canonical claim registry. Do not merge the proposition into a concept definition or treat the source's statement as verified merely because it was extracted or cited. Claim-level lineage remains a distinct interoperability concern. |
| **Evidence** | Material that grounds, qualifies, challenges or records an assertion: source passages, primary papers, equations, code/tests, datasets/protocols, project artifacts or learner observations. | Source-local extraction evidence fields and locators; source inspection events; typed source-lineage evidence pointers (target architecture); project and learner evidence recorded by the relevant validation process. | Evidence is not the claim itself. Evidence kind, confidence, inspection completeness, verification status and pedagogical value are separate dimensions; none should be collapsed into one score. A citation alone is not corroboration. |
| **Relation** | A typed assertion connecting two identified entities or records, with direction and a family-specific meaning. | Each owner retains its own relation semantics: concept→concept in `data/concepts.yml`; page→page in page metadata; source-local nodes/edges inside an extraction; source→artifact lineage in the source-lineage model; stage/lesson progression in `data/guided-route.yml`; operation/state flow in `data/computational-graph.yml`; and specialized Build, revision and Practice contracts. | There is no universal edge vocabulary. Do not infer a relation from tags, co-occurrence, page order, analogy, shared citation or visual proximity. A cross-family bridge must identify endpoint kinds/IDs and its own meaning/evidence policy. |
| **Pedagogical objective / learning outcome** | An intended teaching aim or an observable learner-facing result for a defined stage/lesson; not a scientific entity. | Understand stage `objective` in `data/guided-route.yml`; lesson-level `conceptual_focus.outcome` in the route; Build outcomes/evidence in `docs/learning-path.md`; source-local `learning_outcomes` in extraction records, explicitly marked `declared` or `inferred`. | An objective is not a concept or prerequisite edge. A declared/inferred outcome is not proof that learners achieved it. Measured learner outcomes require separate learner-task evidence and review. |

### Consequences for canonical ownership

1. Keep `data/concepts.yml` deliberately limited to durable shared concepts and their semantic relations. Add a concept only when it has a stable meaning reused across pages or experiences; do not use the registry as a general notebook of ideas.
2. Keep claims, intuitions, examples, teaching moves and source-specific interpretations in their source extraction or editorial context unless a concrete cross-source claim-lifecycle use case justifies a separately identified claim model.
3. Keep evidence attached to the assertion or decision it supports, with exact provenance and scope. Do not create a detached evidence catalogue without a consumer and a clear identity model.
4. Keep pedagogical objectives and route semantics with their owning learning experience. Source-reconstructed outcomes remain source-local and must retain declared/inferred status.
5. Keep relation families separate. Cross-graph interoperability resolves stable IDs and validates explicit typed bridges; it does not unify all edges into a universal graph.

These boundaries are already reflected in the [source extraction contract](source-catalogue-schema.md), [source-lineage architecture](source-lineage-architecture.md), [source-to-knowledge validation protocol](workflows/source-to-knowledge-validation.md), and [learning path](learning-path.md). This section consolidates their ownership implications; it does not introduce a new schema or assert that the target source-lineage migration is fully implemented.

## LLM Lab structures to preserve

- `data/concepts.yml`: canonical, language-independent concept IDs with bilingual labels and definitions.
- `docs/source-catalogue-schema.md`: separate source records, source-specific extraction, source-local pedagogical models, domains, concepts and page metadata.
- Source-local pedagogical graph nodes use `src-` IDs; they must never be copied automatically into the canonical concept registry.
- Page hierarchy, suggested route, concept relations, curriculum sequence and implementation dependencies have distinct semantics.
- Guided learning path and exploratory resource graph are different projections.

## Selective transfer from Wiki Knowledge

Reuse design principles, not implementation wholesale:

- source fingerprinting and version-aware identity;
- extraction artifacts distinct from canonical integration;
- atomic claims with locators, epistemic status, evidence quality and scope;
- explicit no-op/link/update/create/merge-proposal/conflict decisions;
- inspectable change proposals and human review for ambiguous or destructive changes;
- idempotent processing and selective invalidation;
- separate structural validation, semantic review and learner/transfer evaluation.

LLM Lab should not reproduce a general-purpose ingestion engine unless a concrete local use case justifies it.

## Relation governance

The relation contract is implemented in `data/concepts.yml` and enforced by the existing `site/tools/check_concept_registry.py` validator. The contract declares relation family, direction, transitivity, acyclicity, learning-dependency eligibility and inverse policy; every learning-dependency edge carries a bilingual rationale. The current edge-level semantic review covers all 147 assertions across 12 relation types (see [the audit](audits/concept-relation-edge-review.md)).

[#416](https://github.com/JM-Brun/llm-lab/issues/416) no longer owns schema design or the completed edge inventory. It remains open for human validation of the rendered concept graph and its relation exploration. Keep `prerequisite` distinct from display order, hierarchy, association and source teaching order. Graph layout must not imply an unsupported DAG or global learning sequence. FR/EN labels and descriptions continue to come from canonical metadata, not duplicated rendering code.

Add or change a relation type only for a demonstrated semantic use case, with a precise direction and corresponding validation rule. Do not reopen the completed relation contract to satisfy unrelated cross-graph bridge requirements.

## Mapping boundary

| Wiki Knowledge artifact | LLM Lab counterpart | Rule |
|---|---|---|
| Source identity/fingerprint | `data/sources.yml` and scan history | Map identity/version explicitly; local IDs are not globally unique |
| ExtractionArtifact | `data/extractions/<source-id>.yml` | Preserve source-local scope, locators, limitations and pedagogy |
| ExtractedClaim | extraction item / claim provenance | Keep atomic evidence and epistemic status; do not flatten to a source-level citation |
| ConceptCandidate | canonical `data/concepts.yml` match | Resolve by meaning and aliases, never label alone |
| ChangePlan | reviewed integration proposal / PR checklist | Keep changes inspectable; human review for conflicts |
| Canonical synthesis | scoped lesson or synthesis | Retain claim-to-concept-to-page lineage |
| Holonic stage contract | local skill/workflow responsibility | Reuse boundaries and gates; no agent/action per stage |

This mapping is conceptual; it does not claim every row is implemented end-to-end.

## Current ownership and implementation boundaries

GitHub Issues and PRs remain the only operational backlog. The following boundaries clarify which existing owner should receive a concrete gap; they do not restate issue acceptance checklists.

| Owner | Current responsibility | Boundary to preserve |
|---|---|---|
| [#416](https://github.com/JM-Brun/llm-lab/issues/416) | Human validation of the rendered concept graph and typed-relation exploration. | Relation schema, validator and 147-edge semantic review are complete; do not reopen them without a reproducible defect. |
| [#512](https://github.com/JM-Brun/llm-lab/issues/512) | Public mapping to the interoperability contract, claim-level provenance across extraction → canonical integration → synthesis, and the selective two-way transfer pilot. | LLM Lab remains self-contained. The Attention holon pilot is integrated in PR #1838; it did not justify a module registry or external hyperedge schema. It is not evidence that cross-repository transfer is complete. |
| [#1233](https://github.com/JM-Brun/llm-lab/issues/1233) | Typed, evidence-aware cross-graph bridges and bounded read-only traversal/query semantics. | Extend the existing `ProjectIndex` and `cross_graph_query.py`; do not create a universal graph, duplicate registry or generic edge dispatcher. |
| [#1211](https://github.com/JM-Brun/llm-lab/issues/1211) | Source provenance coverage, source/extraction reconciliation and locator quality. | Consult the issue and its canonical reports for current corpus counts and dispositions; do not copy volatile counts into this contract or infer evidence from catalogue-level associations. |
| [#1306](https://github.com/JM-Brun/llm-lab/issues/1306) | Explicit source-to-collection membership decisions and their canonical report. | Membership is explicit; never infer it from tags, themes, concepts, pages, citations or dossier proximity. Consult the issue for current undecided records. |

The concept relation contract and edge review are complete. The bounded query layer already supports several concept-centred paths, but it does not yet cover every graph family. The Attention composition pilot is complete and documents a read-only composition from existing owners; it does not establish a generic module identity or a need for a new schema. Source provenance and collection membership remain separately owned concerns.

The route and page graph remain distinct from concept relations. The completed curriculum/navigation work is preserved in [the route reconciliation](learning-route-reconciliation-2026-11-05.md); no concept edge should generate or reorder the guided route.

## Non-goals

- No Wiki Knowledge dependency at build or runtime.
- No shared Python package at this stage.
- No duplicate concept registry or parallel curriculum.
- No GitHub Action/workflow per concept.
- No automatic promotion of source-local pedagogical nodes to canonical concepts.
- No inference of prerequisites from order, proximity or visual layout.

## Historical relation-design record

The initial 2026-11-05 proposal and its concrete review examples are preserved in the discussion of [#416](https://github.com/JM-Brun/llm-lab/issues/416). They are historical design evidence, not outstanding acceptance criteria. The current contract and edge-level evidence are summarized below and maintained in the linked canonical registry/audit.


## Relation contract implemented in main (initial implementation 2026-11-05; reconciled 2026-12-02)

The implementation extends the existing generic `site/tools/check_concept_registry.py` validator and its shared test module. It does not add a second workflow or per-concept CI. The contract is now part of the canonical registry; this is no longer merely an interoperability-branch proposal.

Each relation type now declares:

- `family`: one of structural, pedagogical, representational, constraint, functional, evaluative, or associative;
- `direction`: directed or symmetric (existing field);
- `transitive`: explicit boolean semantic declaration; this does not automatically materialize transitive edges;
- `acyclic`: explicit boolean; cycle validation applies only to relation types that declare it;
- `learning_dependency`: explicit boolean; when true, the relation must be directed, pedagogical and acyclic;
- `inverse`: null or another relation type whose inverse declaration must point back.

Every edge of a relation type marked `learning_dependency: true` must include a bilingual `rationale` mapping with non-empty `fr` and `en` values. This prevents a graph edge from silently becoming a curriculum dependency without an explicit pedagogical justification and keeps the public data contract bilingual.

The initial ten relation types were annotated. The current main registry contains 12 controlled relation types and 147 typed concept edges. The edge-level semantic audit covers all 147/147 current assertions; re-run the exact-ID reconciliation and review whenever the registry changes. `part-of` is declared transitive and acyclic; `prerequisite` is pedagogical, acyclic and learning-relevant but not automatically transitively expanded. All other current relation types are non-transitive and do not drive learning order. No inverse relation is currently declared.

### Domain/range boundary

At present, every edge has canonical concepts as both endpoints. The validator checks that both endpoints resolve to concept IDs. It does not yet constrain endpoints to particular concept domains: domain membership is multi-valued and current relations legitimately cross domains. More granular source/target kinds should be introduced only when the graph includes non-concept entities or a demonstrated invalid edge class; do not invent restrictive domain rules that reject valid cross-domain relations.

### Validation coverage

The existing CI entry point remains `uv run python site/tools/check_concept_registry.py`; `tests/knowledge/test_concept_registry.py` covers required relation metadata, learning-dependency invariants, relation-specific cycle policy, reciprocal inverse declarations and mandatory rationale. This validator remains the single semantic schema boundary; it is not a replacement for edge-level scientific review or rendered learner validation.

The relation contract and current 147-edge semantic review are complete. This is not proof that the rendered graph is pedagogically effective or accessible. Human validation of the concept graph remains in #416; general menu/resource-map keyboard, touch and screen-reader validation is owned by #1928; the independent learner pilot is owned by #447.


## Edge-level review

The edge-level review is documented in [`docs/audits/concept-relation-edge-review.md`](audits/concept-relation-edge-review.md). It covers all 147/147 current assertions across 12 relation types, including the 25 tokenizer/text-encoding assertions reviewed in the 2026-11-27 delta. The exact-ID reconciliation excludes 13 historical expressions no longer present in the registry. Re-run the review against current main whenever relations change; retain the non-exhaustive nature of conceptual relations. Rendered FR/EN graph UX, human accessibility checks and learner comprehension remain distinct validation tasks.


## Cross-graph interoperability contract and current coverage

The concept graph's relation schema is not a substitute for cross-graph bridges. Keep the following relation families distinct:

| Bridge family | Canonical owners | Required interpretation |
|---|---|---|
| Concept ↔ page | `data/concepts.yml` and page-map metadata | A page explains or applies a concept; this is not proof that every page claim is supported. |
| Concept ↔ computation | `data/concepts.yml` and `data/computational-graph.yml` | Explicit explanatory/implementation bridge; never merge concept and operation IDs. |
| Source/extraction ↔ concept/page | `data/sources.yml`, `data/extractions/` and canonical page/concept registries | Preserve source version, extraction item and locator where available; distinguish evidence, interpretation and editorial integration. |
| Build ↔ computation/resource/page | Build path, computational graph and `data/resources.yml` | Implementation evidence, not an Understand prerequisite. |
| Historical event ↔ source/concept | `data/history-pilot.yml` and source/concept registries | Chronological association is not causal influence. |
| Practice activity ↔ lesson/concept | Dedicated Practice pages and explicit page/anchor identities | Page-level links do not imply every activity covers every lesson or concept. |
| Editorial story ↔ concept/source/page | Story source and dossier | Editorial order is not a learning dependency; a story remains independently readable. |

### Stable interoperability invariants

- Every bridge identifies both endpoint kinds and stable IDs, relation direction and the semantics of the bridge; do not merge the endpoint registries.
- Evidence-bearing paths preserve the smallest available evidence unit: source/version, extraction item, exact locator, epistemic status, assumptions and limitations. Preserve scan/integration disposition where it qualifies interpretation.
- Catalogue-level source associations are not item-level evidence. Candidate extraction destinations are not accepted canonical associations.
- Source-local pedagogical IDs (including `src-` IDs) never become canonical concept IDs automatically.
- A citation, shared tag, keyword, filename, page order, chronology, analogy or visual proximity is not sufficient to infer a semantic bridge, causal influence, scientific support or learning prerequisite.
- Query projections remain deterministic, read-only and evidence-bearing. Missing or unsupported paths are returned as explicit gaps; they are not silently completed or converted into canonical mutations.
- Reuse the owning validators and canonical registries. Do not add a universal edge vocabulary, duplicate graph store, generic dispatcher or new workflow merely to make heterogeneous structures look uniform.

### Implemented query coverage

The existing `ProjectIndex` and `cross_graph_query.py` provide a partial, read-only concept-centred projection. The tested paths include:

- item-level source evidence → extraction item → source, retaining exact locator, disposition, confidence, assumptions, limitations and scan/integration status;
- catalogue-only source associations and candidate destinations as explicit gaps, not evidence;
- concept → page → computational node, retaining page mediation;
- concept → route-focus group → computational node, retaining stage and `objects` / `mobilizes` roles;
- concept → lesson → Practice page through an authored related edge;
- concept → non-page resource → referenced page.

The default `ProjectIndex` remains lightweight; the larger source/extraction/computation projection is opt-in. The scientific gold set and five selected traversal regressions are evidence for those cases only, not a general discovery-quality benchmark.

### Known coverage gaps

The current query layer does not yet traverse all of the following:

- historical events and their source evidence;
- Build milestone dependencies and code-verification evidence;
- source-local pedagogical graphs and their explicitly reviewed mappings to canonical concepts;
- structured editorial/architecture decision records;
- page-originating reverse paths such as page → concept → extraction item → locator.

These are coverage boundaries, not instructions to implement every bridge immediately. [#1233](https://github.com/JM-Brun/llm-lab/issues/1233) owns the next bounded query/evaluation decisions. [#512](https://github.com/JM-Brun/llm-lab/issues/512) owns the public interoperability mapping, claim-level provenance and selective cross-repository transfer; [#1211](https://github.com/JM-Brun/llm-lab/issues/1211) owns source provenance/locator reconciliation; [#1306](https://github.com/JM-Brun/llm-lab/issues/1306) owns explicit source-collection membership. Consult those issues for live scope and evidence rather than copying their operational checklists or status counts here.

### Projection preservation

The bilingual learning-map data builder now carries the relation contract into its generated projection: family, direction, transitivity, acyclicity, learning-dependency eligibility, inverse declaration, localized label/description, and any localized edge rationale. The interactive renderer currently uses direction, label and description; retaining the additional metadata prevents the projection boundary from silently discarding semantics and leaves future presentation/consumer choices explicit. Tests cover both metadata and localized rationale preservation.

The guided curriculum generator remains independent of concept relations. In particular, `learning_dependency` is descriptive metadata for concept edges; it is not currently consumed to generate or reorder the guided route.
