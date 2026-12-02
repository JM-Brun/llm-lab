# Reconciliation of the learning-path representations

**Audit date:** 2026-11-06 (revised after the shared-spine integration)  
**Repository:** `JM-Brun/llm-lab`  
**Scope:** reconcile the conceptual curriculum, the guided-route diagram, the Quarto navigation, the page graph, and the concept/resource graph. This audit coordinates [#225](https://github.com/JM-Brun/llm-lab/issues/225), [#355](https://github.com/JM-Brun/llm-lab/issues/355), and [#415](https://github.com/JM-Brun/llm-lab/issues/415).

## 1. Decision: one curriculum, multiple projections

The representations answer different questions and must not be forced into one sequence.

| Representation | Canonical source | What it represents | What it must not imply |
|---|---|---|---|
| Narrative curriculum | `docs/learning-path.md` | Conceptual learning order, explanations, branches and status-aware crosswalk | That every page is a mandatory step |
| Guided-route diagram | `data/guided-route.yml` | Eight bilingual conceptual stages, core pages and optional pages | The implementation dependency order |
| Practical Build route | `site/fr/build-path.qmd`, `site/en/build-path.qmd` | G0–G9 implementation checkpoints, including the G1b → G2 training-data branch | That corpus/windows are needed to demonstrate inference |
| Quarto navigation | `site/_quarto.yml` | Published destinations and reader-facing grouping | A strict prerequisite graph or a complete course sequence |
| Page graph | Page-map metadata in `site/**/*.qmd`, projected by the learning-map generator | Suggested reading transitions, conceptual page hierarchy and cross-links | That hierarchy edges are reading-order or computational-dependency edges |
| Concept/resource graph | `data/concepts.yml`, `data/domains.yml`, `data/resources.yml` | Language-independent concepts, typed semantic relations, domains and non-page artifacts | Page order, a syllabus, or a complete ontology |

The narrative curriculum is authoritative for pedagogical intent. The route YAML is its machine-readable, reader-facing projection. The Build milestone table is a separate implementation projection. Navigation and graphs expose the available resources without redefining the curriculum.

## 2. Canonical conceptual route ↔ diagram ↔ pages

The eight stages in `data/guided-route.yml` project the canonical module topology in `docs/learning-path.md` into a reader-facing progression. The route is preview-first, then separates the three sibling uses of the shared conditional distribution:

| Guided stage | Core page IDs (FR; EN counterpart follows the same topic) | Optional / bridge pages | Build crosswalk | Quarto destination |
|---|---|---|---|---|
| `orientation` | `llm-overview`, `generation` (black-box preview) | `transformer-architectures`, `llm-limits` | G0; early preview of G7 | Understand → Orientation / Inference |
| `text-input` | `text-data`, `tokenization-strategies` | `unicode-text`, `tokenizer-design-evaluation` | G1 | Understand → text and tokens |
| `representations` | `embedding-space`, `positional-encoding`, `contextualized-representations` | `tensors`, `rope` | G3–G5 | Understand → Representations |
| `computation` | `transformer`, `queries-keys-values`, `scaled-dot-product-attention`, `causal-masking` | `cross-attention`, `attention-score-scaling` | G4–G5 | Understand → Transformer computation |
| `prediction` | `logits`, `probabilities`, `entropy` | — | G6: produce the conditional distribution | Understand → Prediction |
| `inference` | `generation` (detailed treatment) | `decoding-strategies` | G7 | Understand → Inference |
| `scoring` | `likelihood`, `cross-entropy` | — | Score observed targets; no token selection or parameter update | Understand → Observed-target scoring |
| `training` | `loss`, `gradients` | `cross-entropy`, `training-examples`, `scaling-laws` | G8; G1b → G2 remains the separate training-data branch | Understand → Training; Build bridge for examples |

The bilingual route generator resolves core and optional page IDs against published page metadata. The learning-map pages render the route before the exploratory maps. The route is a suggested conceptual progression: pages inside a stage are complementary, not strict prerequisites. A page may have multiple stage memberships without acquiring multiple Quarto parents or conceptual parents.

**Intentional revisit:** `generation` appears in both `orientation` and `inference`. The first occurrence is a black-box preview of the complete autoregressive loop with fixed parameters; the later occurrence is the detailed explanation of prefill, iterative decode, token selection, feedback and stopping. The `prediction` stage ends at the conditional distribution: it does not contain generation or observed-target likelihood.

**Three sibling uses of prediction:** after the shared computation produces a conditional distribution, inference selects and feeds back a generated token; scoring compares the distribution with an observed target; training uses observed targets and the scoring quantity to form a loss and update parameters. These are related branches, not one executable sequence. Evaluation remains cross-cutting rather than a final mandatory route stage. The current `evaluation-experimentale` page is a general Practice exercise on scientific-passage ranking, not a canonical LLM evaluation lesson, so it remains in Practice and is not included in this guided route.

## 3. Build dependencies: the separate training-data branch

The Build path has two branches that join at parameter learning:

- **Inference branch:** G0 → G1 → G3 → G4 → G5 → G6 → G7.
- **Training-data branch:** G1 → G1b → G2.
- **Join:** both the model path and the training-data branch are needed for G8; G9/E1 evaluates the resulting evidence.

| Milestone | Responsibility | Dependency / boundary |
|---|---|---|
| G0 | Define the small decoder-only GPT being built | Orientation |
| G1 | Prepare prompt text and tokenizer behavior | Shared text/tokenization foundation |
| G1b | Corpus provenance, eligibility, parsing, filtering, deduplication, splits and tokenizer fitting/freezing | Training-data branch; not needed for inference |
| G2 | Convert token streams into context windows, shifted targets, batches and masks | Follows G1b; needed before G8, not before G3–G7 |
| G3–G6 | Represent tokens, compute attention, assemble GPT, predict/select | Inference branch |
| G7 | Demonstrate autoregressive inference with fixed, randomly initialized parameters | Inference branch; incoherent output is expected |
| G8 | Calculate loss, backpropagate, update parameters, validate and checkpoint | Requires model path and G1b → G2 |
| G9 / E1 | Verify compatibility and evaluate claims with appropriate baselines and error analysis | Evaluation checkpoint; evaluation remains cross-cutting |

The following source corrections are included in this reconciliation:

1. `docs/learning-path.md` now names the data branch as **G1b → G2**, rather than incorrectly assigning corpus preparation to G2.
2. The FR/EN Build tables now expose G1b as a separate branch milestone and reserve G2 for training-example construction. Corpus loading and split audits are no longer mixed into G2's implementation status.
3. `docs/full-curriculum-plan.md` now distinguishes the inference branch, training-data branch and G8 join. Its earlier flat list placed training examples before representation building and inference last, which could be mistaken for the operational route and conflicted with the published Build milestones.

## 4. Navigation correspondence

The bilingual Quarto sidebars preserve the intended four destinations:

- **Understand:** orientation, inference preview, text/tokenization, representations, Transformer computation, prediction and learning concepts.
- **Build:** the practical small-GPT path, corpus preparation, training examples and code walkthroughs.
- **Practice & experiment:** exercises, controlled visual exploration and experimental evaluation.
- **Deepen:** optional mathematical, architectural, tokenizer and inference-efficiency branches.
- **Reference:** glossary, history and bibliography.

The route is not a mirror of sidebar indentation. In particular, Practice is transversal rather than a mandatory final stage; Deepen is optional; glossary/history/reference pages support discovery rather than extend the core sequence. The Build branch is linked as a practical companion to the conceptual route, not inserted into the inference stages.

**Sidebar order correction (PR #517, merged 2026-11-05):** both language sidebars now place the LLM panorama immediately before the generation preview. The architecture comparison and limits pages are grouped afterward under an explicitly optional/background section. This removes the misleading impression that those optional readings precede the core inference preview. No page, destination, prerequisite or curriculum stage was removed or reclassified.

The route and navigation should be checked against the actual Quarto render list as well as the sidebar. A sidebar entry alone is not proof that a page is published; generated route links must resolve to published page IDs.

**Text-input local-stepper correction (2026-11-08):** the FR/EN text-data stepper previously jumped from token IDs directly to embeddings, omitting the canonical tokenization-strategies lesson even though the guided route and Quarto sidebar place that lesson first. Both steppers now follow the same local sequence: text/tokens/IDs → tokenization strategies → embeddings → positional information → contextualized representations. This is a local navigation projection only; it does not add a new curriculum stage or change page ownership. The existing transition at the end of generation already directs readers to text-data, so it is retained rather than duplicated.

## 5. Graph correspondence and semantic boundaries

Three graph-like structures coexist:

1. **Suggested page route** (`suggested_route.previous/next`): a recommended reader transition.
2. **Page hierarchy and cross-links** (`hierarchy.parents/children`, `related`): conceptual containment or useful association between pages.
3. **Concept relations** in `data/concepts.yml`: directed, typed semantic relations between language-independent concepts. Page-resource links associate concepts with their explanations; they do not establish reading order.

The resource registry `data/resources.yml` describes non-page artifacts such as implementation modules. These are useful evidence and exploration nodes, not additional mandatory curriculum steps.

The exploratory page map is derived from Quarto navigation and page metadata. Its BFS rank combines suggested-route and hierarchy edges as a deterministic **display-order heuristic only**. It is not a curriculum sequence, a prerequisite ordering, or a topological sort of conceptual dependencies. Do not reuse this rank to render the guided route.

The concept graph is separate from the page graph. A concept's prerequisite relation must not be turned automatically into a page-navigation edge. Likewise, a page parent/child relation must not be interpreted as a prerequisite merely because one page is nested under another.

## 6. Findings and status

| Check | Result | Evidence / interpretation |
|---|---|---|
| Eight-stage route ↔ narrative conceptual order | Aligned | Route YAML and `docs/learning-path.md` use orientation → inference preview → text → representations → computation → prediction → learning/evaluation |
| Route page references ↔ published bilingual pages | Generator-enforced | Core and optional IDs resolve against published metadata; FR/EN route copy is required |
| Conceptual route ↔ Build milestones | Aligned after this change | G0/G1/G3–G7 map to the inference route; G1b/G2 are a separate branch; G8/G9 follow |
| Build branch ↔ navigation | Aligned after this change | Both languages expose corpus preparation and training examples under Build |
| Quarto sidebar ↔ exploratory page map | Generated from the same navigation source | Map generator reads the Quarto sidebar and page metadata |
| Orientation sidebar ↔ guided-route preview | Aligned after PR #517 | Both sidebars place panorama → generation first; architecture comparison and limits follow as optional background |
| Page metadata integrity and FR/EN parity | Existing automated validator | Reuse the existing page-metadata validator; do not add a duplicate validator |
| Concept graph ↔ curriculum | Deliberately separate | Typed concept relations are for semantic exploration, not route generation |
| Rendered UX and learner comprehension | Not established by source checks | Desktop/mobile, keyboard/touch and learner validation remain separate evidence |

## 7. Canonical ownership and live follow-up boundaries

The durable architecture is defined by the canonical sources, not by this dated reconciliation:

- `docs/learning-path.md` owns the narrative curriculum and pedagogical intent.
- `data/guided-route.yml` owns the bilingual Understand stages, objectives, core pages and optional pages.
- `site/fr/build-path.qmd` and `site/en/build-path.qmd`, together with implementation evidence, own the practical Build progression.
- Quarto navigation and page metadata own published destinations and explicit page transitions.
- `data/concepts.yml` owns typed concept relations; `data/resources.yml` owns non-page implementation resources.

The following issue boundaries were rechecked on 2026-12-02. GitHub remains the sole operational backlog:

| Issue | Current state | Responsibility |
|---|---|---|
| [#225](https://github.com/JM-Brun/llm-lab/issues/225) | Closed | Conceptual curriculum ordering and overview boundaries; retain its decisions in `docs/learning-path.md`. |
| [#355](https://github.com/JM-Brun/llm-lab/issues/355) | Closed | Source-level duplication review; completed findings are not a remaining route checklist. |
| [#415](https://github.com/JM-Brun/llm-lab/issues/415) | Closed | Guided route versus exploratory resource map; implementation and source alignment are complete. |
| [#417](https://github.com/JM-Brun/llm-lab/issues/417) | Closed | Shared map interaction implementation; its remaining general manual validation is routed to #1928 and concept-graph-specific validation to #416. |
| [#337](https://github.com/JM-Brun/llm-lab/issues/337) | Open | Rendered curriculum crosswalk and destination correspondence; do not repeat the completed route-generation or page-continuation audits. |
| [#416](https://github.com/JM-Brun/llm-lab/issues/416) | Open | Human validation specific to the concept graph and typed-relation exploration. The relation contract and current 147-edge semantic review are already documented. |
| [#1928](https://github.com/JM-Brun/llm-lab/issues/1928) | Open | General manual accessibility of the published menu and resource map: keyboard, real touch and screen reader. |
| [#447](https://github.com/JM-Brun/llm-lab/issues/447) | Open | Independent learner pilot using the existing 15–20 minute protocol; one participant is formative evidence only. |
| [#78](https://github.com/JM-Brun/llm-lab/issues/78) | Open | Concept-to-code and Build implementation evidence, beyond this curriculum crosswalk. |

The source-level route reconciliation work in #514 and sidebar alignment in #517 are closed. PRs #422, #424 and #429 are also merged; their implementation and validation evidence is retained in the corresponding issues and repository history.

## 8. Validation and evidence boundaries

Use the existing workflows and validators; this document does not maintain a parallel command catalogue.

- Structural metadata checks establish declared references, reciprocity, cycle policy and bilingual parity.
- Route generation checks that core and optional page IDs resolve against published page metadata.
- Quarto rendering and local-link checks establish renderability and destination integrity.
- Browser automation establishes only the interactions, viewports and assertions actually exercised.
- Manual keyboard, screen-reader and real-touch sessions require their own reproducible evidence.
- Learner walkthroughs establish observations for the participants and tasks tested; they do not establish general learning effectiveness.

A passing CI run must never be used as a substitute for human accessibility or learner evidence.

**Rendered stepper refinement (PR follow-up, 2026-11-08):** the compact FR/EN labels were checked in the rendered desktop artifact (1440 px); all five labels are visible and the page has no horizontal overflow. Full meanings are retained as accessible names. The artifact exposed a coverage gap rather than a confirmed mobile defect: the targeted browser profile did not include `text-data.html` at mobile widths. `scripts/site-browser-review.mjs` now adds this page to the existing mobile responsive matrix (390 × 844 px, both languages and themes), records mobile screenshots, and reuses the existing layout-overflow and local-stepper assertions. No new workflow or dependency is introduced.
