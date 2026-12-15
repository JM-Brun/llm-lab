# External-source to learning-system integration workflow

**Status:** normative project workflow · **Version:** 1.3 · **Last reviewed:** 2026-12-02  
**Related collection:** [Q/K/V source collection](../source-reviews/qkv-source-collection.md)  
**Validation protocol:** [Source-to-knowledge validation](source-to-knowledge-validation.md)

> Apply the validation protocol to distinguish source inspection, extraction, cross-source synthesis, project integration, resource validation and learner validation. Q/K/V is the first calibration case; it does not by itself establish that the method scales to other concepts.

## Scope boundary: source, topic and project-level work

This workflow governs source-level extraction and integration, including multi-source synthesis within a topic. When the requested unit is a coherent external book, course, educational site, tutorial series or interactive learning environment, use the complementary [project-level learning resource audit workflow](project-learning-resource-audit.md). That workflow reuses this workflow's source records, extractions, reviews, taxonomy and validation; it does not create a parallel catalogue or replace source-level provenance.

Use the project audit to reconstruct the overall instructional architecture and compare it with LLM Lab. Use this workflow for the constituent sources and the resulting canonical integration. Keep source-local graphs/routes, topic synthesis, project-level teaching model and LLM Lab's canonical graph/routes distinct.

## 1. Objective

Convert external learning resources into a traceable, critically assessed contribution to LLM Lab. The goal is not to summarize every source or maximize page edits. It is to identify what the source adds to the project's knowledge, pedagogy, experimentation, implementation or visual communication, then integrate only what improves the learning system.

The unit of work is the **atomic contribution**, not the article.

## 2. Keep seven models separate

Never collapse these structures into one graph or one sequence:

1. **Source record:** provenance, version, access method, rights and scan history.
2. **Source knowledge extraction:** atomic claims, definitions, equations, examples, code and evidence.
3. **Source-local semantic/process graph:** concepts and computational relations reconstructed from the source.
4. **Source-local pedagogical route:** the source's order, motivations, prerequisites and learning outcomes.
5. **Canonical project knowledge graph:** stable concepts and typed semantic relations shared across LLM Lab.
6. **Canonical learning routes and site navigation:** intended learner progression, page ownership, optional depth and implementation route.
7. **Canonical computational graph:** LLM Lab's own computation/dataflow model in `data/computational-graph.yml`. It may be informed by validated source items, but is not the source-local process graph, concept graph, teaching route or page-navigation graph.

A separate cross-cutting record tracks visual assets and reuse rights. The source's teaching order is not automatically a prerequisite graph; a semantic relation is not automatically a pedagogical dependency. A source-local computational/process relation is not automatically an edge in LLM Lab's canonical computational graph: verify operation identity, direction, abstraction level, architecture assumptions and evidence before proposing a change to `data/computational-graph.yml`.

## 3. Workflow stages and gates

### Stage 0 — Register and scope

Create or update a canonical source entry before extraction.

Capture:
- stable source ID and canonical URL;
- title, author/creator, publisher, source type, language;
- publication/update date and version/revision where verifiable;
- licence and reuse status (unknown unless verified);
- topic tags and candidate concept IDs;
- intended audience and technical level;
- related canonical pages, concepts and review records.

Record retrieval method and access date. Define separate scan components: author text, figures/media, code/data, comments, outbound links, metadata, and rights. Use `not-inspected`, `unavailable` or `unknown` rather than silently treating inaccessible material as absent.

**Gate:** a source is registered and its scope/limitations are explicit. Do not claim a complete scan.

### Stage 1 — Scan and preserve provenance

Inspect the canonical source first. If direct access fails, use an author-controlled mirror or indexed result only as a clearly identified fallback.

For each access event record:
- exact component inspected;
- retrieval route (direct page, API, indexed text, mirror, repository);
- whether content was directly visible or reconstructed;
- content coverage and missing sections;
- discrepancies between snapshots;
- comments and linked materials separately;
- media placeholders versus actual image bytes;
- unresolved rights and metadata.

Do not merge comments into author-authored prose. Do not infer missing content from snippets. Keep historical scan events; append corrections rather than erasing provenance.

**Gate:** evidence boundary is explicit and reproducible enough for the next reviewer.

### Stage 2 — Extract atomic contributions

Create one extraction item per independently assessable contribution. Suitable item types include:
- definition or distinction;
- equation, derivation or assumption;
- computational step or data-flow relation;
- analogy, example or counterexample;
- misconception or qualification;
- experiment, benchmark or implementation pattern;
- visualization or accessibility feature;
- learning outcome, prerequisite or teaching move;
- community suggestion (with separate provenance).

Each item should include:
- stable source-scoped ID;
- concise paraphrase, not copied prose;
- source locator (section, heading, timestamp, code symbol, comment);
- evidence basis and confidence;
- technical assessment and assumptions;
- pedagogical function and target learner difficulty;
- novelty, complementarity and likely learner value;
- candidate canonical concept IDs;
- disposition and rationale.

Use the evidence-confidence vocabulary defined in `data/source-taxonomy.yml`:
`established`, `well-supported`, `context-dependent`, `disputed`, `speculative`, or `unverified`.
These labels describe the evidential status of an individual claim; they are not a numerical probability or a pedagogical rating. Use `low`, `moderate`, `high`, or `uncertain` only for the separate pedagogical-assessment dimensions (novelty, complementarity, value, applicability, redundancy and evidence quality), each with its own rationale.

Keep three lifecycle axes independent:
- source `scan_status`: completeness of inspection, summarized from `scan_history`;
- source `integration_status`: whether the source's extracted items have been reviewed/integrated;
- item `disposition`: the decision for one atomic contribution.

A source may remain `partially-scanned` while selected items are integrated. An `integrated` source status never upgrades its scan status or implies that uninspected components were examined. A source may also be fully scanned but yield no learner-facing change.

Learning outcomes, prerequisites, graph edges and teaching intent not explicitly stated by the author must be marked **inferred**.

**Required three-level editorial reading:** assess the source for (1) **information** — what it teaches us; (2) **understanding** — what it helps explain, connect or reconstruct; and (3) **perspective** — what it makes newly visible, reframes or connects at a higher level. The third level is not synonymous with novelty, speculation or opinion: it may be a short, well-grounded observation that changes how a mechanism is understood. Record useful contributions as atomic items with locators; for instructional items, use the existing `pedagogical_profile` (`learner_question`, `explanatory_lens`, `teaching_form`, `distinctive_value`, `limitations`) and `pedagogical_assessment` fields. Do not force every source to contribute at all three levels, and do not create a new page or concept for every perspective. An explicit 'no distinct contribution found' is acceptable when the comparison supports it.

**Gate:** all meaningful source contributions are represented, including redundant and rejected items. Do not extract only the items that are convenient to integrate. The review must make visible which information, explanatory gains and distinctive perspectives were considered, including concise contributions that may not warrant a separate page.

### Stage 3 — Reconstruct the source's pedagogical model

Build a source-local graph with typed nodes and relations. Separate:
- domain concepts and representations;
- parameters and computational objects;
- operations and intermediate results;
- constraints/masks;
- examples and analogies;
- applications and claims.

Then reconstruct the source's teaching route:
- opening motivation;
- conceptual introduction;
- formalization;
- worked example;
- practice or checks;
- generalization/application;
- conclusion.

Infer prerequisites and outcomes conservatively. Record omissions: e.g. no tensor shapes, no derivation, no exercises, no implementation, no error analysis.

Do not claim that the source author supplied a formal graph or curriculum unless they actually did.

**Gate:** the source can be compared as both a knowledge model and a teaching experience.

### Stage 4 — Differential comparison against LLM Lab

Inspect the actual canonical artifacts, not only memory or earlier reviews:
- bilingual page content and metadata;
- canonical concept registry and typed relations;
- guided route and learning-path documentation;
- navigation and cross-links;
- exercises, quizzes and workbenches;
- Build implementation, tests and benchmarks;
- visual asset register and citations.

Compare at three scales:
1. **Concept-level:** is the information or relation missing, imprecise or misleading?
2. **Page-level:** does the contribution solve a learner difficulty better than the existing explanation?
3. **Curriculum-level:** does it change prerequisites, order, depth, optional branches or implementation hand-off?

Also compare the source route with the corresponding *local page route* and the *whole project route*. Do not compare a six-section article directly with a site navigation list without a route crosswalk.

For each candidate, answer:
- Is it genuinely new, or merely differently worded?
- Is it complementary even if not novel?
- Does it improve intuition, precision, transfer, practice or implementation?
- Does it expose a missing canonical concept/edge?
- Does it warrant a page edit, cross-link, optional deep dive, exercise, figure or Build task?
- Would integration create duplication, overload or a false implication?
- Is the source sufficiently reliable for the intended use?

**Required complementary-perspective pass:** do not close the comparison after finding that a concept or example already exists. Compare the learner question, explanatory lens, mental model, example phenomenon, abstraction level, teaching move and omitted assumptions. Test whether the source can enrich the existing page through a bounded optional perspective, contrast, example, misconception, exercise or cross-link. For example, two sources using different language examples may illustrate distinct phenomena (coreference and lexical polysemy), even though both concern contextual information flow.

**Gate:** each item has an explicit disposition, including a reason for no change; each pedagogical source has a recorded complementarity assessment; and at least one concrete integration candidate has been tested before recommending no learner-facing change. If no candidate survives, document the tested alternatives and why each would not improve learning.

### Stage 5 — Make bounded integration decisions

Use these dispositions:

| Disposition | Meaning | Typical action |
|---|---|---|
| `integrate` | A contribution is accepted into a project artifact | Edit the appropriate page, graph, exercise, figure or implementation |
| `correct` | Independently verified evidence requires correcting project content | Correct the precise claim and record verification |
| `clarify` | Existing content is ambiguous or underspecified | Add a bounded clarification or qualification |
| `link` | Useful material belongs in an existing destination | Add a contextual cross-link |
| `cite` | Useful evidence supports an existing claim but adds no new explanation | Add or improve attribution/reference |
| `case-study` | Contribution is specific to a model, implementation or context | Add to an appropriate case study |
| `experiment` | Contribution is best tested empirically or numerically | Add a reproducible experiment/workbench task |
| `integrate-by-reference` | Useful alternative is not worth duplicating | Link as optional perspective; preserve extraction |
| `already-covered` | Canonical treatment is equal or stronger | No content change; point to canonical location |
| `defer` | Potential value, insufficient evidence or wrong timing | Add a scoped follow-up with trigger/owner if appropriate |
| `reject` | Incorrect, unsupported, misleading or low value | Preserve rejection rationale; do not integrate |

The exact allowed values are owned by `data/source-taxonomy.yml`; templates and validators must not define competing lists.

A source may produce zero page edits and still improve the concept graph, evidence quality, source map or future research queue. Conversely, a small example may justify one targeted edit even if most of the article is redundant.

Do not add concepts just to reflect every noun in a source. Add canonical nodes only for durable, reusable concepts that the project itself needs to distinguish. Do not change the curriculum route unless there is evidence of a better learning dependency or cognitive progression.

### Stage 6 — Implement and preserve bilingual parity

Implement the smallest coherent set of changes:
- update canonical concept IDs and typed relations only when justified;
- update both EN and FR pages for learner-facing content;
- preserve page ownership (e.g. Q/K/V roles on Q/K/V page; score/softmax/aggregation derivation on attention page);
- link to adjacent lessons instead of copying their explanations;
- keep optional perspectives visibly optional;
- update exercises, visual asset records, references and navigation only when warranted;
- keep Build work separate from conceptual explanation unless the user explicitly wants implementation.

For every contribution accepted as integrated or already covered, verify its current destination in each language and record the exact page section/anchor and inspection evidence in the synthesis dossier, following the [destination-verification contract](../source-synthesis-method.md#vérifier-la-destination-réelle-des-contributions). Distinguish a source used to construct the lesson, a source evidencing a specific claim, and a resource recommended to readers. A bibliography entry, `related.pages` association, historical PR or item disposition is not proof that the contribution remains in the published page. Use `not-verified` or `historical-only` when direct current-page evidence is unavailable.

Never remove existing knowledge during restructuring without a traceable migration. Avoid speculative numerical claims and unsupported empirical language.

### Stage 7 — Validate

Validation should match the changed artifacts:
- YAML/schema validation for source catalogue and extraction;
- concept registry IDs, relations and generated projections;
- page metadata, bilingual parity and local links;
- Quarto render in both languages;
- lint, type checks and tests for changed code;
- accessibility, figure attribution and rights checks;
- visual inspection of rendered pages and any third-party media;
- review of claims against primary papers or official technical documentation.

**Visual preservation rule:** a rights audit must not remove, replace, hide, disable or convert an existing embedded illustration to link-only. Record unclear/restrictive rights as findings and escalate potential concerns to the project owner. Any exceptional change to an existing asset requires a separate explicit instruction. For proposed new uses, defer embedding/adaptation until the exact asset and permission are verified.

Record actual CI run status and commit/PR head. A passing early run does not validate later commits. API write success is not content or build validation.

### Stage 8 — Publish a source comparison and update the collection index

For a topic with multiple sources, maintain:
- one source-specific extraction per source;
- one source-specific review per source;
- one living cross-source comparison dossier;
- one concise collection index;
- one canonical concept graph and learner route.

The cross-source matrix should compare the same dimensions across sources, identify convergence versus genuine complementarity, and state what LLM Lab already does better. Preserve disagreement rather than averaging it away. Distinguish shared repetition from independent corroboration.

When adding another source, append a new column/row and revisit prior synthesis only where the new evidence changes a decision. Do not rewrite old source provenance or attribute community comments to article authors.

## 4. Contribution evaluation rubric

Assess each atomic item independently. Do not reduce the decision to a single novelty score.

| Dimension | Guiding question |
|---|---|
| Technical validity | Is it correct under stated assumptions? |
| Evidence strength | Is it explicit, reproducible and independently corroborated where needed? |
| Novelty | Is a concept, relation, distinction or method absent from the project? |
| Complementarity | Does it explain an existing concept from a meaningfully different angle? |
| Pedagogical value | Does it reduce a specific learner difficulty or improve transfer? |
| Mathematical value | Does it add a derivation, assumptions, counterexample or precision? |
| Experimental value | Does it enable a test, benchmark, visualization or falsifiable investigation? |
| Implementation value | Does it add useful tensor, code, performance or engineering insight? |
| Visual value | Does it improve explanatory quality, accessibility or interaction? |
| Integration cost | Does the benefit justify page complexity, maintenance and duplication? |

Use qualitative ratings (high / medium / low / unknown) with short rationales. Keep **novelty** and **complementarity** separate: a repeated idea may still be pedagogically valuable, and a novel detail may be too weak to publish.

## 5. Source status is multidimensional

Do not use a single `complete` flag to imply every component is complete. At minimum track:
- author-text reconstruction;
- figures/media inspection;
- code/data inspection;
- comments/community contributions;
- linked resources;
- metadata/version verification;
- rights/reuse verification;
- technical validation;
- integration state.

The overall scan status should remain partial while any in-scope component is unresolved. The extraction can say author-text reconstruction is complete while the source remains partially scanned.

## 6. Required deliverables for a multi-source topic

- [ ] Canonical source catalogue entries with scan history
- [ ] One structured extraction per source
- [ ] One source-specific technical/pedagogical review per source
- [ ] Source-local graph and teaching route per source (where applicable)
- [ ] Cross-source comparison matrix and route crosswalk
- [ ] Explicit integration/rejection/defer decisions
- [ ] Updated canonical graph/pages/routes only where justified
- [ ] Bilingual parity for learner-facing edits
- [ ] Visual/media and rights audit
- [ ] Validation evidence tied to the final commit
- [ ] Topic collection index with open follow-ups



## 7. Standard deliverable templates

Use the templates in [`docs/workflows/templates/`](templates/) as starting points. They are deliberately separate because each artifact has a different responsibility:

| Template | Use | Canonical destination |
|---|---|---|
| [Source registration](templates/source-registration-template.yml) | Register provenance, metadata, licence, scan history and project relations | One entry in `data/sources.yml` |
| [Structured source extraction](templates/source-extraction-template.yml) | Record scan coverage, source-local graph/route and atomic evidence-backed contributions | One file under `data/extractions/` |
| [Source review](templates/source-review-template.md) | Human-readable technical and pedagogical audit with bounded integration decision | One file under `docs/source-reviews/` |
| [Multi-source comparison](templates/multi-source-comparison-template.md) | Compare sources consistently and explain aggregate impact on the learning system | One living topic dossier under `docs/source-syntheses/` |
| [Visual asset audit](templates/visual-asset-audit-template.md) | Inspect exact figure assets, provenance, accessibility and reuse rights | One audit per source or figure set |

### Template use rules

- Copy a template and replace every placeholder; do not leave template placeholders in a published record.
- Keep the structured extraction as the evidence-oriented record and the Markdown review as its human-readable interpretation. Avoid maintaining two competing copies of the same facts.
- The source register is the canonical bibliographic/provenance inventory; do not duplicate the full extraction into `data/sources.yml`.
- Use one cross-source dossier per topic, not one comparison file per pair of sources. Store source-specific reviews in `docs/source-reviews/` and topic-level cross-source syntheses in `docs/source-syntheses/`; do not use these destinations interchangeably.
- Use the visual audit only when the source actually contains relevant media. Preserve existing embedded assets during the audit; unknown rights are recorded and escalated, not treated as authorization to remove or convert them. Link-only/defer applies to proposed new uses, not existing embeds.
- Templates are operational starting points. The source catalogue contract, taxonomy and validator are authoritative; keep templates aligned with them and run the repository's validators against completed records.
- Preserve unknown values as null/unknown and distinguish `not-inspected`, `unavailable`, `not-applicable` and `not-verified` where relevant.

## 8. Q/K/V worked application

The Q/K/V comparison is the initial worked application of this workflow:
- DEV / Nishanthan provides a compact end-to-end sequence and a multi-head summary; the comparison exposed four canonical concepts already taught but absent from the registry.
- Medium / Neha KK foregrounds why matching and payload should be separated and offers a pronoun-context illustration; it improves the explanation without justifying another page or route.
- The KV-cache comment is separately attributed to a reader and checked against Hugging Face documentation.
- The canonical route and detailed attention derivation remain unchanged.
- Actual original figures and rights remain unresolved; both tutorial records remain partially scanned.

See the [Q/K/V collection dossier](../source-reviews/qkv-source-collection.md) and the [cross-source graph/route comparison](../source-reviews/qkv-learning-graph-comparison-2026-11.md).
