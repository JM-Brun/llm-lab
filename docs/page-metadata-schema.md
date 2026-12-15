# Page metadata and learning-graph contract

**Status:** initial metadata baseline for the published Quarto pages.  
**Purpose:** make page scope, editorial role, suggested reading order, conceptual hierarchy, and discovery tags explicit in source files so the site can be audited and reorganized without guessing from sidebar order.

## 1. Two complementary metadata locations

Every reader-facing `.qmd` page carries the same information in two forms:

- **Quarto `keywords`** in YAML front matter: compact, machine-readable tags for search, indexing, and future filters.
- **A hidden HTML comment** immediately after the YAML front matter: richer maintainer metadata. It is not rendered as reader-facing page content.

The comment begins with `LLM-LAB-PAGE-MAP v1`. Keep the marker stable so scripts can locate the block.

## Relationship to page templates

The `type` tag is the stable editorial classification, not a filename convention. Its default relationship to reusable page structures is documented in the [page archetype implementation map](site-page-design-system.md). Do not add a parallel `archetype` field unless a demonstrated need cannot be expressed by the existing taxonomy.

## 2. Comment schema

```yaml
id: "fr/tokenization-strategies"
scope: "Tokenisation : stratégies et conséquences"
summary: "Description courte, en langue de la page, de son contenu visible pour le lecteur."
purpose: "Explain what this page covers and why it exists in the learning path."
suggested_route:
  previous: "fr/unicode-text"
  next: "fr/embedding-space"
hierarchy:
  parents: ["fr/text-data"]
  children: ["fr/training-examples"]
related: ["fr/build-path"]
tags:
  - "type:concept-lesson"
  - "destination:understand"
  - "topic:tokenization"
  - "level:core"
  - "language:fr"
  - "status:published"
```

The source comment is YAML-like documentation, not a second Quarto front matter block. Keep it simple and avoid relying on it as executable YAML unless a validator explicitly parses it.

## 2.1 Reader-facing visibility contract

The controlled page tags are **editorial metadata for the publishing and discovery system**, not reader-facing labels. Keep them in Quarto `keywords` and the page-map comment so Quarto, validators, map generators, search, and future filters can use them. Do not render the raw keys or values as a visible tag list, badge row, category cloud, or repeated page footer.

In particular, do not display technical labels such as `type:concept-lesson`, `destination:understand`, `topic:transformer-architectures`, `level:core`, `language:fr`, `status:published`, or the page-level `domain` as if they were learning content. Their presence in source metadata is intentional and must not be removed to solve a presentation problem. Quarto `keywords` remain a machine-readable/search projection; the hidden page-map block remains the richer source record.

Reader-facing orientation is a separate editorial decision. Use natural-language elements only when they help answer a reader question—for example, a concise prerequisite, a meaningful learning outcome, or a clearly labelled optional deep dive. Never expose internal field names or force every page to display the same metadata panel.

Interactive visualizations follow the same rule. Stable IDs such as `topic`, `destination`, concept IDs, and graph node IDs may remain in generated JSON, SVG attributes, search indexes, and event-handling code. They must not be copied into visible text. Render localized human-readable labels for page destinations and concept categories; when no meaningful label exists, omit the label or use a neutral localized fallback rather than exposing an identifier.

### Concept terms are not editorial tags

When a scientific term deserves emphasis, treat it as **content**, not as another page tag:

- Prefer the canonical bilingual concept label and definition in `data/concepts.yml` when a matching concept exists.
- Emphasize a term in context, normally at its first pedagogically meaningful occurrence, and link it to the canonical explanation or glossary entry when that link helps the reader.
- Use the existing page-to-concept/resource associations and typed concept relations for discovery. Do not infer concept identity, hierarchy, or prerequisite status merely because a word appears in a page.
- Do not generate a tag cloud from every concept associated with a page. A small number of contextual links is more useful than an exhaustive keyword inventory.
- Do not add a new `keywords`, `tags`, `archetype`, or concept-list field to the page metadata merely to control visual emphasis.

This policy preserves the machine-readable graph while keeping the reading flow focused on explanations and meaningful connections.

## Source metadata is a separate classification system

The source catalogue uses its own classification contract in [source-catalogue-schema.md](source-catalogue-schema.md). Do not copy source-level themes, tags, source types, scan statuses, or technical levels into page metadata. Page tags describe the editorial role and discovery behavior of a published page; source tags describe facets for finding external material. Canonical scientific concepts remain in `data/concepts.yml`.

In particular, source `primary_theme` and `secondary_themes` reuse `data/domains.yml`, while page-level `domain` remains governed by this page schema. They have different ownership and semantics. A source tag must not be exposed as a visible page badge or automatically mirrored into Quarto `keywords`.

## 3. Relation semantics

These fields must not be conflated:

| Field | Meaning | Constraint |
|---|---|---|
| `summary` | An optional compact reader-facing representation of the page content | If present, a non-empty string of one or two sentences; describe what the reader will find, not what they will achieve. Omission is valid and falls back to `purpose` in discovery UI. |
| `scope` | The boundary of the page: what it covers and what it does not own | One concise statement; avoid generic descriptions |
| `purpose` | The learning job the page performs | State what the reader should understand or be able to connect |
| `suggested_route.previous` | A useful page to read immediately before this one on the suggested route | A recommendation, not a hard prerequisite |
| `suggested_route.next` | A useful next page on that route | A recommendation; branching is allowed |
| `hierarchy.parents` | Broader concepts or pages that structurally contain or motivate this topic | Not merely the previous page |
| `hierarchy.children` | More specific concepts or pages that unpack this topic | Not merely the next page |
| `related` | Useful cross-links that are neither parent nor child | Use sparingly and explain the connection in the page itself |
| `tags` | Controlled labels for page type, destination, topic, level, language, and status | Keep values stable across French and English counterparts |

A page can have several parents or children. The learning path is a **graph with suggested routes**, not a mandatory linear sequence. Optional deep dives must not become hidden prerequisites for the core conceptual course.

### 3.1.1 Do not encode a processing sequence as conceptual containment

A parent/child edge is stronger than “comes before”, “is used by”, or “is mathematically related to”. Use `suggested_route` for a recommended reading transition and `related` for an important connection that is not genuine conceptual containment or decomposition. For example:

- Text preprocessing and tokenization feed a Transformer, but are not thereby sub-concepts of the Transformer architecture.
- Training examples provide observations on which likelihood is evaluated; they do not conceptually contain likelihood.
- Likelihood, predictive entropy, and cross-entropy are distinct mathematical quantities. Their relationships belong in `related` unless a page genuinely generalizes or decomposes another concept.
- A causal mask constrains attention; it does not contain or decompose the output logits.
- Cross-entropy can reasonably be modelled as an extension of entropy, while batch loss is an aggregation built from per-target cross-entropy.

When an edge is removed from `hierarchy`, preserve discoverability with a reciprocal `related` link where the connection remains pedagogically useful. This keeps the hierarchy a map of conceptual ownership rather than a diagram of every dependency in the computation pipeline.

## 3.1 Specificity: scope versus learning purpose

The three fields answer different editorial questions and should not paraphrase one another:

- **Summary (optional):** what a reader will find on the page, in compact natural language. It is suitable for a page card or detail panel; it must not reproduce the whole introduction. Add it when a concise description materially improves discovery or orientation; do not force it onto every page.
- **Scope:** what this page owns, including the boundary with adjacent pages. Name the object, process, or level of abstraction covered; state important exclusions when a neighbouring page could plausibly claim the same material.
- **Purpose:** what the learner should be able to explain, distinguish, trace, calculate, or decide after reading. Prefer observable intellectual outcomes over a description of what the page contains.

| Field | Insufficient | Specific and useful |
|---|---|---|
| `scope` | `"What is a Transformer?"` | `"Traces an autoregressive GPT computation through its network to the logits; excludes the black-box decoding loop and parameter training."` |
| `purpose` | `"Explain the Transformer and its role in an LLM."` | `"Readers should be able to trace a token context to the logits and distinguish initial embeddings from contextualized representations."` |
| `scope` | `"Text and tokens."` | `"Covers text as model input, Unicode representation, and tokenization as distinct preprocessing stages; excludes vector representations produced after tokenization."` |
| `purpose` | `"Introduce text data."` | `"Readers should be able to explain why visible characters, Unicode code points, token IDs, and embedding vectors are different representations."` |

A useful scope can mention an adjacent topic, but only to establish a boundary. A useful purpose is learner-centred and testable by asking the learner to perform the stated action. Do not turn every purpose into a long list: one or two tightly related outcomes are usually enough.

## 4. Tag vocabulary

The `topic` tag is a stable page-grouping identifier shared by translated counterparts. It is not a concept record and does not provide definitions, synonyms, broader/narrower relations, or concept identity across multiple pages. Section headings extracted for the learning map are display labels only; they are not taxonomy entries. See [the information architecture contract](information-architecture.md) for the ownership boundary and the implemented SKOS-aligned concept scheme.

Use these dimensions consistently:

- **`type`**: `entry-point`, `system-overview`, `concept-lesson`, `concept-bridge`, `guided-build`, `deep-dive`, `exercise-hub`, `exercise-collection`, `experiment-guide`, `glossary`, `historical-reference`, `bibliography`.
- **`destination`**: `orient`, `understand`, `review`, `build`, `deepen`, `practice`, `reference`, `foundations`.
- **`foundations` destination:** reserved for general mathematical/theoretical foundations that are useful across LLM topics. It is a first-class, cross-cutting destination, not a third mandatory learning path or a prerequisite for Understand or Build. Its entry point uses the existing `entry-point` type and does not declare a page-level `domain`; the latter remains specific to Deepen content pages.
- **`topic`**: a stable kebab-case subject/grouping identifier for the page; use the same identifier for French and English counterparts even when their filenames differ. It is not a canonical concept ID.
- **`level`**: `overview`, `core`, `applied`, `advanced`, `reference`. This describes the page's editorial depth or role, **not whether it is mandatory in the guided route**. Route membership and optionality are defined independently by `pages` and `optional_pages` in `data/guided-route.yml`. A page can therefore be `level:core` and still be an optional route companion: it may explain a foundational idea without being required to follow the main sequence.
- **`language`**: `fr`, `en`, or `shared` for language-neutral resources.
- **`status`**: `published`, `planned`, or `retired`. `published` means the page is part of the rendered site; it does not mean the owner has approved the editorial content. Calendar previews can therefore be technically published while their door and page copy explicitly say that review is ongoing. Do not label an unrendered draft as published.

## 5. Stable identifiers and bilingual parity

- Use `fr/<source-slug>` and `en/<source-slug>` as page IDs. The two IDs may have different slugs, but their `topic` tag and editorial role should match.
- Use repository-relative IDs in relations, not rendered HTML URLs. This keeps the graph stable if output paths or navigation labels change.
- Only reference pages that exist in the current source tree. If a destination is planned but not yet published, record it as planned work in the curriculum/backlog rather than as a live relation.
- Keep French and English metadata semantically equivalent. Wording can differ, but scope, purpose, relation structure, and tag dimensions should remain aligned.

### Core lesson contracts and revision pages

`lesson_contracts` in `data/guided-route.yml` covers each core Understand lesson by its bilingual `topic`. The stage and lesson order come from `stages[].pages`. `requires` lists the topics that supply knowledge used in the lesson. Every required topic must be acquired earlier in the core sequence. For a lesson that appears in more than one core stage, `stage` identifies where its outcome is expected. The overview introduces two generation steps in orientation. The complete generation lesson belongs to inference.

The lesson's page-map `scope` and `purpose` supply the learning plan. `purpose` also appears as the lesson objective in the generated context near the top of the lesson. Write it as a short action that the lesson teaches and gives the learner a way to rehearse. `synthesis` selects a published synthesis by its bilingual topic. Each version must explicitly declare `revision_role: synthesis` and include its matching lesson in `revision_of`. The selected sheet's `scope` specifies its essential content. A sheet includes a concise explanation and a retrieval question with an answer. Preserve useful shared sheets and their typed links when a core lesson gains a more focused companion.

`site/tools/build_learning_map.py` validates coverage and renders the plan and the link from each lesson to its sheet. The prerequisite check verifies the ordering of declared dependencies. Review the content, relevance of the dependencies, question and answer, and FR/EN equivalence when editing a contract. Specify planned lessons and their intended acquisitions in the curriculum until the lesson and sheet can enter the published route together.

### Dedicated lesson exercise pages

Each published lesson with a question set may have a companion page under `site/<language>/exercises/<lesson-slug>.qmd`. Its stable page ID is `<language>/<lesson-slug>-exercises` and its `topic` tag is the lesson topic with the `-exercises` suffix. The companion uses `type:exercise-hub` and `destination:practice`, links back to its canonical lesson, and is listed under the corresponding language's “Exercises by lesson” navigation section. The lesson links to the companion and records the cross-reference in `related`. This is an editorial companion association, **not** a parent/child relation: the hub is not a structural sub-concept of its lesson, and the lesson does not structurally contain the hub. Keep `hierarchy.parents` and `hierarchy.children` empty for the hub unless a genuine containment or conceptual-decomposition relationship exists; do not infer one from the return link, sidebar placement, or learning sequence. The validator identifies the canonical lesson through the hub's unique lesson entry in `related`. This convention keeps the URL hierarchy aligned with the practice destination while preserving the existing one-segment stable-ID contract and bilingual topic uniqueness. Per-lesson pages hold focused retrieval questions and their worked answers; topic collections remain responsible for integrated, cross-lesson practice. Avoid duplicating a complete exercise in both places.

## 6. Maintenance rules

1. When adding or renaming a page, update its YAML keywords and comment block in the same change.
2. Keep hierarchy reciprocal: if page A lists page B as a child, page B must list A as a parent, and vice versa. Update incoming and outgoing relations when a page is renamed, split, merged, or moved to another destination.
3. Do not infer hierarchy from sidebar indentation alone. Check the curriculum map and the page's actual learning objective.
4. Do not force a single `previous/next` route where the subject has genuinely different entry points. Use `null` and meaningful parent/child or related links instead.
5. Keep metadata concise; the page body remains the source of truth for the full explanation.
6. Before merging a navigation or curriculum change, review both the rendered navigation and this source-level graph.

## 7. Automated validation

Run the validator locally from the repository root:

```bash
uv run --with-requirements docs/requirements-history-validation.txt python site/tools/check_page_metadata.py
```

The validator reads the actual `project.render` list from `site/_quarto.yml` and scans source `.qmd` files for published pages omitted from that list; it does not infer coverage from sidebar indentation. It checks:

- exactly one correctly placed page-map comment and valid YAML front matter per rendered page;
- required fields, stable IDs derived from source paths, unique IDs, and matching Quarto `keywords` / comment tags;
- one value for each controlled tag dimension and valid vocabulary values;
- resolvable relations, reciprocal parent/child and suggested-route edges, and acyclic conceptual hierarchy and suggested reading routes;
- render-list coverage: every source page marked `status:published` must appear in `project.render` (planned drafts may remain outside the render list);
- French/English counterpart coverage, matching editorial dimensions, and equivalent relations after mapping translated IDs to canonical topic tags;
- published status for every page in the render list.

The validator runs in both the Python quality workflow and the Quarto workflow, before site rendering. It reports the source page and offending field or target. It deliberately does not generate navigation or treat a suggested reading route as a prerequisite graph.

## 8. Coverage boundary

The baseline covers every page in the current `site/_quarto.yml` render list, including the French root landing page, the bilingual inference/generation lesson, and the shared references page. The inference lesson is now published and must carry `status:published`. New pages must receive complete metadata in the same change that adds them to the render list.


## 9. Advanced knowledge domains

Pages with `destination:deepen` and a content-page type (not an entry point) must declare one top-level `domain` in the page-map comment. This field assigns the page to exactly one primary discovery domain; it is not a prerequisite, a graph edge, or a claim that the page has no cross-domain relevance.

Controlled values:

| Identifier | Primary learning question |
|---|---|
| `architectures-mechanisms` | How do specialized mechanisms and architectures change information flow or computation? |
| `text-tokenization` | How do corpus statistics, text representation, and tokenizer design shape model inputs? |
| `mathematical-tools-geometry` | Which mathematical tools help analyze tensors and representation spaces? |
| `probabilistic-foundations-training` | How do probabilistic quantities, objectives, and optimization connect? |
| `inference-efficiency` | How does a model use context, select outputs, and consume compute or memory? |
| `scale-research` | What empirical regularities and capability claims are supported by evidence? |

The domain is exported into the generated learning-map JSON and can be used as a discovery filter. French and English counterparts must use the same identifier. Pages outside Deepen must not declare this field. Use `related` for cross-domain connections instead of assigning multiple primary domains. A higher-level navigation collection such as **Language modeling** may group several of these controlled domains, but it is not itself a page-level `domain` value and must not be added to the controlled vocabulary merely to mirror the sidebar.

## 10. Language-independent concept registry

The page graph and the concept graph answer different questions:

- A **page** is a maintained learning resource with a scope, audience, language, and pedagogical role.
- A **concept** is a language-independent knowledge entity that may be explained by several pages and recur across the curriculum.
- A **resource link** connects a concept to a page; it does not assert that the page is the concept's only owner.
- A **concept relation** connects two concepts with an explicitly typed semantic relation. It is not a reading-order edge.

The canonical seed lives in `data/concepts.yml`. Each concept has a stable kebab-case `id`, French and English labels and definitions, domain memberships, and at least one published French and one published English page ID in `resources`. Translations share one concept ID; do not create separate French and English concept nodes. These page references remain page IDs and are not reinterpreted as non-page resource IDs. Non-page artifacts are separately identified in `data/resources.yml`.

### Relation vocabulary

Relations are directed from `from` to `to`; their direction is part of their definition.

| Type | Meaning |
|---|---|
| `prerequisite` | Understanding the source is needed to understand the target. Use sparingly; this is a conceptual dependency, not a suggested reading order. |
| `part-of` | The source is a constituent or structural component of the target. |
| `generalizes` | The source is a more general concept that subsumes the target. |
| `contrasts-with` | The source is meaningfully distinguished from the target; do not infer opposition from mere difference. |
| `analogy` | The source is used as an analogy for the target, not as a mathematical equivalence. |
| `implemented-by` | The source is realized or operationalized by the target in the stated context. |
| `represented-by` | The target is a representation of the source, without implying identity. |
| `applies-to` | The source mechanism or method is applied to the target object/process. |
| `contributes-to` | The source is one contributing mechanism or factor in the target; it is not necessarily sufficient on its own. |
| `mapped-by` | The source is transformed into or mapped to a target representation by the named operation. |
| `constrains` | The source imposes a constraint on the target. |
| `produces` | The source operation or process produces the target quantity/state. |
| `normalized-by` | The source quantity is transformed/normalized by the target operation. |
| `evaluated-by` | The source prediction/distribution is evaluated using the target criterion. |

Do not use a generic `related-to` relation as a substitute for deciding what the connection means. Add a relation type only when multiple real examples justify it and its direction can be stated unambiguously.

### Validation and scope

Run `python site/tools/check_concept_registry.py` to check stable IDs, bilingual labels/definitions, FR/EN published-resource coverage, domain memberships, resource-ID syntax, relation vocabulary, endpoint existence, self-links, duplicate edges, and prerequisite/generalization cycles (iteratively). The same check runs in CI. This first registry is intentionally a seed, not a complete ontology: it covers a small set of central concepts and should grow only alongside reviewed page content.

The interactive learning map offers **separate page-graph and concept-graph modes**. The concept mode resolves localized page-resource links and displays typed relations; it does not turn concept prerequisites into page navigation instructions. Domain memberships are stored canonically but are not yet exposed as a dedicated concept filter. Non-page resources are now first-class records in `data/resources.yml` and are included in the JSON-LD export; the interactive map UI does not yet render them.


## 11. Concept-to-domain membership

The controlled domain vocabulary is maintained in `data/domains.yml`. Concept membership is recorded separately in each concept's `domains` list in `data/concepts.yml`. A concept may belong to more than one domain when it genuinely contributes to multiple lines of inquiry.

This is deliberately distinct from the page-level `domain` field:
- A Deepen page has one primary editorial/discovery domain, used to classify that page.
- A concept may have multiple knowledge-domain memberships, used to organize the knowledge graph and cross-domain exploration.
- Membership does not imply prerequisite, containment, or exclusivity. Use typed concept relations for semantic connections.

The domain registry defines stable IDs, bilingual labels, descriptions, and guiding questions. All six controlled IDs must be present. A concept must declare at least one valid domain; the validator rejects unknown or duplicate memberships.

## 12. Symmetric concept relations

Concept relations are stored as directed triples. Most relation types are semantically directional and must not be reversed casually. `contrasts-with` is the exception: it is symmetric. Store it once, with the lexicographically smaller concept ID in `from` and the larger ID in `to`. Do not store a reciprocal duplicate. The validator enforces this canonical orientation.


## 13. First-class non-page resources

Non-page learning and research artifacts are maintained separately in `data/resources.yml`. This registry does not replace or change the meaning of `concepts[].resources`, which continues to contain published page IDs.

Each resource has a stable language-independent ID, controlled kind, bilingual labels and descriptions, a BCP 47 tag for the human language used in the artifact, optional programming-language metadata, lifecycle status, a discriminated local-path or external-URL location, published page IDs that reference it, and concept IDs. Provenance fields are optional and must be omitted when unknown. The initial kind vocabulary contains only `implementation`; the first seed is limited to the five modules explicitly named by the bilingual guided-build route.

The French and English walkthroughs reference one shared resource record rather than duplicate language-specific code resources. Published/deprecated resources require at least one published page reference; draft/retired records must have an empty `referenced_by` list. Run `python site/tools/check_resource_registry.py` to validate IDs, controlled values, BCP 47 extension-singleton uniqueness, canonical local path segments and containment (including symlink resolution), external HTTP(S) URL syntax and port validity without network access, published-page references, concept references, and optional provenance. The JSON-LD projection uses `schema:SoftwareSourceCode` for implementation resources. The interactive concept-map UI is not yet extended to render non-page resources.


## 14. Revision-resource relationships

The relationship between a learning page and its synthesis, flashcards or revision sheet is documented in the [revision-resource relationship contract](revision-resource-contract.md). The **page-based subset is implemented**: `revision_role`, `revision_of` and lesson-level `revision_support` are parsed and semantically validated through `ProjectIndex`, and the revision-coverage audit projects the resulting aid-to-lesson and lesson-to-aid views. This is the active validation boundary; `check_page_metadata.py` does not independently validate these fields, and its omission is intentional to avoid duplicating the semantic checks. The broader contract is not fully implemented: non-page revision aids are unsupported by the resource registry and remain deferred. Do not add a non-page aid kind or migrate further pages without a concrete use case and a reviewed compatibility plan.
