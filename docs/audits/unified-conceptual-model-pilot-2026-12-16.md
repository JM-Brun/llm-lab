# Unified conceptual model pilot — 2026-12-16

**Status:** architecture audit and read-only pilot; no canonical data migrated.
**Scope:** compare the existing concept, computation, learning, history and evidence structures on three concepts: `token-embedding`, `positional-encoding`, and `self-attention`.
**Decision sought:** preserve specialized canonical registries and make their cross-graph connections explicit and queryable; do not merge their nodes or relation vocabularies into one undifferentiated graph.

## Résultat / Executive summary

LLM Lab already implements most of the architecture discussed in the conceptual-model proposal:

- `data/concepts.yml` is the canonical bilingual concept registry, including typed semantic relations.
- `data/computational-graph.yml` is a distinct computational model with typed nodes, typed edges and named views.
- `data/guided-route.yml` expresses the learner-facing progression and focus groups.
- `data/history-pilot.yml` records selected historical events and their concept/source references.
- `site/tools/cross_graph_query.py` and the `ProjectIndex` evidence projection already expose typed, read-only paths across concepts, pages, computational nodes, route-focus groups, sources and extraction items.

**Conclusion:** do not replace these with one giant graph or duplicate their entities. Keep the specialized registries as canonical owners. Treat the overall system as a *federated conceptual model*: distinct typed subgraphs, stable typed references, explicit mediation, and generated cross-graph views.

The missing architectural piece is not another graph. It is a clearly documented contract for cross-graph identity, mappings, provenance and query semantics.

## 1. Existing canonical ownership

| Structure | Canonical source | Owns | Must not be used as |
|---|---|---|---|
| Concept graph | `data/concepts.yml` | Bilingual concept identity, definitions, domains, page associations and semantic relations | A complete execution DAG |
| Computational graph | `data/computational-graph.yml` | Computational data, operations, controls, policies, directed dataflow edges and diagram views | A concept ontology or learning sequence |
| Learning route | `data/guided-route.yml` and route contracts | Stages, learner outcomes, page order and typed focus references | A source of computational dependencies |
| Historical model | `data/history-pilot.yml` | Selected events, dates, significance, concept and source references | An exhaustive history or prerequisite graph |
| Source/evidence model | `data/sources.yml`, `data/extractions/*.yml` | Bibliographic identity, source scan/integration state, extracted claims, locators, assumptions and limitations | A concept definition or an unqualified truth store |
| Page/resource layer | Quarto page metadata and `data/resources.yml` | Reader-facing explanations and implementation-resource identity | The semantic identity of the concepts explained |

This separation is intentional and should remain. The relation vocabularies differ because the relationships answer different questions.

## 2. Three-concept pilot

The pilot uses existing identifiers and associations only. It does not create duplicate concept or computation nodes.

### A. Initial token embedding

**Concept identity:** `concept:token-embedding`

- Concept definition: vector retrieved from the embedding matrix using a token ID.
- Concept resources include `fr/embedding-space` and `en/embedding-space`.
- Computational counterparts already exist:
  - `computational_node:token-embedding-matrix` — learned parameter table;
  - `computational_node:embedding-lookup` — operation;
  - `computational_node:token-embeddings` — resulting activations.
- The computational graph already distinguishes the learned matrix from the vectors retrieved from it and encodes the input/output edges.

**What the crosswalk teaches:** one conceptual entity may be explained by several computational nodes of different kinds. A one-to-one concept↔node identity mapping would be incorrect.

### B. Positional encoding

**Concept identity:** `concept:positional-encoding`

- Concept definition: mechanism that injects or exposes positional information in model computations.
- Concept resources include the general positional-encoding page and specialized pages on sinusoidal encoding and RoPE.
- Computational counterparts include:
  - `computational_node:positional-information`;
  - `computational_node:initial-hidden-states`.
- The computational graph represents positional information as an input combined with token embeddings to form initial hidden states.
- The learning route places positional encoding alongside embedding-space material and records its prerequisite/focus context separately.
- The stage-level focus names `node:positional-information` as an object of the bilingual positional-encoding lesson. This gives the concept-to-computation connection an explicit pedagogical mediator, in addition to the broader page-resource path.
- The route does **not** map this general concept directly to `initial-hidden-states`: additive absolute embeddings may enter there, but RoPE and relative-bias mechanisms intervene later in attention. That node would overstate one implementation as universal.

**What the crosswalk teaches:** a concept can correspond to a data object in one computational model while also being explained through multiple architectural alternatives. The concept is not identical to one specific implementation.

### C. Self-attention

**Concept identity:** `concept:self-attention`

- The concept graph links Q, K and V to self-attention, relates scaled dot-product attention to self-attention, and records the contribution of self-attention to contextualized representations.
- Concept resources include the Transformer, Q/K/V and scaled-dot-product-attention pages.
- The computational graph decomposes the mechanism into block input, Q/K/V projections, score computation, masking, softmax, value aggregation and block update.
- The route focus names self-attention as a mobilized concept on the Q/K/V and scaled-dot-product-attention lessons. It identifies the Q/K/V projection operations on the former and score computation, attention softmax, attention weights and value aggregation on the latter.
- These are selected pedagogical correspondences, not an exhaustive definition of self-attention. The concept remains broader than the particular scaled-dot-product implementation shown on that lesson page.
- The historical model associates self-attention and multi-head attention with the 2017 Transformer milestone.

**What the crosswalk teaches:** a high-level concept can map to a sizeable computational subgraph and several historical events. Neither the computation nodes nor the event records should be copied into the concept registry.

### D. From output projection to predictive distribution

**Concept identities:** `concept:logits`, `concept:conditional-distribution` and `concept:entropy`

- The computational graph distinguishes `node:final-hidden-states`, `node:vocabulary-projection-parameters`, the `node:vocabulary-projection` operation, `node:logits`, `node:vocabulary-softmax` and `node:next-token-distribution`.
- The route focus for the logits lesson now names the final normalized states as input and the output-head parameters and logits as computational objects.
- The probabilities lesson names the vocabulary softmax and the resulting conditional distribution; the entropy lesson reuses that distribution as its input concept.
- The route criterion explicitly distinguishes vocabulary softmax (normalization over the vocabulary axis) from attention softmax (normalization over permitted key positions).

**What the crosswalk teaches:** the same predictive distribution is the hand-off point to generation and observed-target scoring. The output head and vocabulary softmax are computational operations, while logits, distribution and entropy are distinct mathematical objects or concepts. This mapping does not collapse them into one entity.

### E. From observed targets to parameter updates

**Concept identities:** `concept:sequence-likelihood`, `concept:cross-entropy`, `concept:gradient` and `concept:parameter-update`

- The observed-scoring route now identifies target-probability extraction, target log-probability computation and the resulting target log-probability as distinct computational objects. The cross-entropy lesson connects the same target-probability path to per-token NLL.
- The training route names the per-token NLL, valid-position reduction and scalar training objective. Its gradient focus now also identifies the gradient data, optimizer-update operation and updated-parameter data.
- The training-loop focus reuses the optimizer operation and updated parameters, so the learner can trace what is changed and what feeds the next forward pass.
- The bilingual route outcomes explicitly distinguish computing a gradient from applying an optimizer rule. Gradient calculation alone leaves parameters unchanged; the optimizer step changes them.

**What the crosswalk teaches:** the common predictive distribution branches into distinct uses. Scoring reads the probability of a known target and aggregates log-probabilities without changing parameters. Training turns target penalties into an objective, differentiates that objective, and only then applies an optimizer update. The mapping makes these operations visible without redefining the canonical computational graph.

### F. Keep information-theoretic quantities at their correct level

**Concept identities:** `concept:entropy`, `concept:surprisal`, `concept:cross-entropy`, `concept:negative-log-likelihood` and `concept:sequence-likelihood`

- The bilingual entropy lesson now consolidates five levels in one comparison: predictive entropy at one context; surprisal/NLL at one observed target; summed sequence NLL; empirical mean NLL over evaluated target positions; and perplexity as the exponential of mean NLL in nats.
- It states the cross-entropy identity `H(q,p) = H(q) + D_KL(q || p)` and the one-hot reduction to local NLL, while retaining the distinction between the model's predictive entropy `H(p)` and empirical target scoring.
- The scoring route now explicitly mobilizes entropy when teaching cross-entropy, names negative log-likelihood as a distinct concept, and makes total-vs-mean NLL and perplexity part of the learning outcome.
- Perplexity remains an explanation within the canonical likelihood lesson, not a new concept-registry entity or a new page. This avoids multiplying concepts for a derived metric.

**What the crosswalk teaches:** logarithms connect the quantities, but do not make them interchangeable. Their probability measure, observed/expected status and aggregation level must remain explicit. Perplexity is not the exponential of predictive entropy at one context, and it is not literally the number of vocabulary candidates.

- The empirical mean-NLL definition now makes the denominator explicit: the number of evaluated target positions, excluding ignored positions such as masked padding.
- The lesson distinguishes natural-log units (nats, with an exponential transform) from base-2 units (bits, with a power-of-two transform).
- It warns that per-token perplexity depends on tokenizer segmentation and is not directly comparable across different tokenizers without an agreed evaluation convention.
- These are methodological qualifications, not new concepts or graph nodes; perplexity remains a derived metric explained in the entropy and likelihood lessons.




## 3. What is already implemented

### Typed local graphs

The concept registry has its own controlled relation vocabulary and semantic metadata. The relation audit records 147/147 retained relation assertions reviewed as of the 2026-11-30 reconciliation. Its review explicitly distinguishes conceptual, structural, representational, functional, constraint, evaluative and pedagogical meanings.

The computational registry separately declares node kinds, edge types and named views. Its views are projections over one computational source, not separate authoring stores.

### Cross-graph traversal

The existing read-only cross-graph query layer can return paths such as:

`concept → page → computational node`

It also resolves source evidence through extraction items, preserves exact locators and scan status, and reports unresolved or candidate-only evidence mappings as gaps rather than promoting them to accepted evidence.

The page is currently an explicit mediator between a concept and a computational node. This is useful and preserves ownership, but it is not the same as a direct, semantically reviewed concept-to-node assertion.

### Important boundary

A shared page association is useful for navigation and discovery, but it does not prove that every computational node listed on that page implements the concept, nor that the concept and node are equivalent. Cross-graph results must preserve the mediation path and must not silently turn it into an identity or causal claim.

## 4. Recommended target architecture

Use a federated model with five rules:

1. **Canonical ownership stays local.** Each entity type and relation family has one authoritative registry.
2. **References are typed and namespaced.** Use references such as `concept:self-attention`, `computational_node:attention-score-computation`, `page:fr/scaled-dot-product-attention`, and `history_event:transformer-attention-is-all-you-need`. Identical local IDs in different registries are not identical entities.
3. **Cross-graph links are explicit and qualified.** Preserve whether a path is page-mediated, directly curated, source-evidence-backed, or merely a candidate.
4. **Views are generated.** A learner-facing concept view may combine conceptual relations, selected computation nodes, relevant historical events and evidence paths without copying their canonical records.
5. **Validators respect graph boundaries.** Validate each registry with its own semantic contract, then validate cross-registry references and mapping rules in a small integration layer.

### Cross-graph link semantics

Do not introduce a generic `related-to` edge for every connection. Prefer a small set of explicit mapping predicates only when a direct mapping is editorially justified, for example:

| Mapping | Meaning | Required qualification |
|---|---|---|
| `explained-by-page` | A page explains a concept | Page ID and language |
| `realized-by-computation` | A computational node/subgraph realizes a concept in a specified architecture | Scope/architecture; not equivalence |
| `illustrated-by-event` | A historical event illustrates an evolution involving a concept | Event identity and historical source |
| `supported-by-evidence` | An extracted claim supports a scoped assertion | Extraction-item ID, locator, disposition and source state |
| `assessed-by-objective` | A learning objective assesses understanding of a concept | Objective and assessment/page reference |

These are candidate crosswalk semantics, not a proposal to add all of them immediately. Existing page-mediated paths should remain the default where they are sufficiently precise. Add direct mappings only for demonstrated query or editorial needs.

## 5. What should not be done

- Do not merge `data/concepts.yml` and `data/computational-graph.yml` into one YAML file.
- Do not make `Concept` a superclass for tensors, operations, parameters, historical events or evidence claims.
- Do not reuse one generic relation vocabulary across conceptual, computational and pedagogical graphs.
- Do not duplicate bilingual definitions in the computational graph.
- Do not infer learning prerequisites from computational dataflow.
- Do not infer scientific evidence from a page association or a source-level catalogue tag.
- Do not add a graph database, RDF store, OWL reasoner or runtime graph service at this stage. Existing YAML, validators, `ProjectIndex` and JSON-LD export are adequate for the current scale and workflows.

## 6. Gaps and next implementation steps

| Priority | Gap / task | Proposed action |
|---|---|---|
| P0 | Cross-graph architecture is distributed across several documents | Add this decision record and link it from the existing graph standards/schema docs |
| P0 | Namespaced identity and mediation semantics are not yet one concise contract | Document typed references and path-basis labels in the cross-graph query contract |
| P1 | Page-mediated mappings can be broad or ambiguous | Keep the path basis visible; use stage-level `conceptual_focus` references when the learning intention explicitly identifies a computational object |
| P1 | Some route-focus groups identify only concepts, despite a precise computational object being taught | The positional-encoding focus names `node:positional-information`; do not map it to `initial-hidden-states` as a universal positional mechanism |
| P1 | Self-attention spans several computational subgraphs and implementation choices | Route focus identifies selected Q/K/V and scaled-dot-product operations, including the normalization from scores to weights; retain the caveat that these do not exhaust the concept or define every attention architecture |
| P2 | Views across concept, computation, history and evidence are not yet a unified learner-facing projection | Prototype one generated view after mapping semantics are stable |
| P2 | Claim-level evidence and concept-level relations have different provenance requirements | Keep evidence attached to scoped assertions/extraction items; do not add decorative source fields to all concept edges |

### Acceptance criteria for a future cross-graph view

- One canonical record per entity in its owning registry.
- Every displayed cross-graph connection exposes its path basis.
- No implicit equivalence between a concept and a computational node.
- No implicit learning prerequisite from computation.
- Source claims retain exact locators, scan status, disposition, assumptions and limitations.
- FR/EN labels are resolved from canonical records.
- Missing or ambiguous mappings appear as gaps, not fabricated edges.
- Generated output is deterministic and does not become an authoring source.

## 7. Validation status and operational note

This remains a source-level architecture audit and mapping pilot. Regression assertions cover positional encoding, self-attention, output prediction, observed-target scoring, entropy/NLL/perplexity distinctions and the optimizer-update route focus, but neither their execution nor a CI run is claimed. GitHub Actions availability is not assumed.

The follow-up mapping identifies selected operations from positional information through self-attention, output prediction, observed-target scoring and optimizer updates through stage-mediated route focus. It changes no graph schema, relation vocabulary, computational edge, or canonical registry. The next useful audit is to compare these selected route-focus paths with the full computational subgraphs and verify whether important block operations remain unrepresented without turning the route into an exhaustive implementation inventory.

---

## English decision

**Keep specialized canonical graphs; unify their references and projections, not their semantics.** LLM Lab should behave as a federated conceptual model: concepts, computation, learning, history and evidence retain distinct owners and relation vocabularies, while typed cross-graph paths make their connections explorable. The current page-mediated cross-graph query is a sound starting point. Direct cross-graph assertions should be introduced only where the pilot demonstrates that page mediation is insufficient.


## 8. Build route transition audit — code tours versus full milestones

The bilingual Build pages expose five code tours (configuration, numerical operations, Transformer block, assembled GPT, generation) and a separate G0–G9 milestone table. The versioned curriculum in `docs/learning-path.md` remains authoritative for implementation dependencies, evidence and ownership. These views are complementary, not a one-to-one mapping: the five tours inspect the existing inference reference, while the full milestone roadmap also includes the parallel data branch (G1b/G2), future parameter training (G8), implementation verification (G9), and cross-cutting task evaluation (E1).

The source audit confirms the intended progression:

1. **Demonstrate primitives and inference operations:** G3–G7 are implemented in the NumPy reference and have source-level test coverage; G1 offers an optional text/tokenizer adapter. G0 is conceptual orientation. The five tours are guided inspections of this inference implementation, not evidence that a learner independently built it.
2. **Prepare training inputs:** G1b is a corpus/tokenizer governance pipeline and remains a gap. G2 provides tested shifted-window primitives but not a complete packing, padding, batching, masking or split pipeline. Neither branch is needed for inference; G2 is needed before the training route.
3. **Train the assembled model:** G8 requires gradients through GPT parameters, an optimizer, a reproducible loop, separate validation and checkpointing. It remains unimplemented end-to-end and gated under issue #656. A loss gradient with respect to logits is only the starting boundary, not a parameter-backpropagation implementation.
4. **Verify and evaluate distinct claims:** G9 compares implementation behavior only under compatible reference conditions; current parity tests with shared random weights do not establish parity against a published pretrained checkpoint. E1 evaluates task-level performance and generalization; it is not implied by G9.

The learner-facing Build pages now state explicitly that the five code tours do not exhaust the G0–G9 roadmap. No milestone order, owner, prerequisite, registry, graph edge or implementation scope changed. No training implementation was started and no CI/test execution is claimed.


### G8/G9 evidence boundary

The Build milestone table and implementation evidence have been reconciled more precisely:

- **G8 is a learning claim:** gradients must propagate through GPT parameters; an optimizer must update them; a reproducible training run must record separate train/validation measurements; a trained checkpoint must reload and generate. The current `losses.py` gradient is with respect to logits only. Issue #656 remains the sole implementation owner and its authorization gate remains uncleared; this audit does not authorize implementation.
- **G9 is an implementation-equivalence claim:** compare two implementations only when architecture, parameter values, inputs and preprocessing are compatible. The current `test_gpt2_reference_parity.py` test suite uses identical randomly initialized parameters in the NumPy GPT and Hugging Face GPT-2, and supplied synthetic token IDs. It checks logits, layer hidden states and greedy generation. It does not test tokenizer parity or a published pretrained checkpoint.
- **G9 need not wait for G8:** architectural parity can be checked with shared random parameters before any learning occurs. The roadmap's display order must not be read as a dependency proving that G8 training has succeeded before G9 verification can run.
- **Checkpoint hand-off and E1 remain distinct:** loading a trained G8 checkpoint into generation verifies save/reload/inference continuity; G9 verifies implementation equivalence; E1 evaluates task performance and generalization against a protocol and baseline. None implies either of the others.

The bilingual Build pages now state these boundaries, refine the G8 exit evidence to align with issue #656, and describe the current G9 evidence without implying published-checkpoint or tokenizer parity. No milestone owner, gate, registry or implementation scope changed.


## 9. Checkpoint-to-generation hand-off audit

The source review found that the repository already contains the main components for a published GPT-2 reference experiment. The gap is their **empirical closure and integration into one reproducible hand-off**, not the absence of all compatibility checks.

### Existing components and their exact claims

- `gpt2_weights.py` maps GPT-2 parameter names and storage layouts into the NumPy reference model. It checks every required tensor for presence, real numeric dtype, expected shape and finite representable values before assigning any parameter. It rejects missing or unexpected parameters and an untied `lm_head.weight`. The token embedding is copied into the output head, with a zero head bias; the two arrays are independent after loading.
- `GPT2_SMALL_CONFIG` fixes the published GPT-2 small dimensions: vocabulary 50,257; context 1,024; width 768; 12 heads; 12 layers; MLP width 3,072. The fused QKV matrix alone cannot reveal the number of heads. The full-checkpoint validation script therefore separately checks the pinned Hugging Face configuration, including `n_head`, `gelu_new` and layer-norm epsilon (10^{-5}). This config check is important: tensor shapes alone do not identify every architectural hyperparameter.
- `tokenizer.py` provides text ↔ IDs through `TiktokenTokenizer`. Its `assert_compatible` checks vocabulary size only and explicitly warns that equal sizes do not prove equal token-to-ID mappings.
- `tokenizer_validation.py` and `scripts/validate_gpt2_tokenizer_mapping.py` provide the stronger, exact check: every regular GPT-2 token byte sequence and ID is compared with the pinned `tokenizer.json`, and the end-of-text special token is checked separately. The tokenizer asset revision is the same immutable revision recorded for the model checkpoint.
- `checkpoint_inspection.py` verifies the checkpoint file hash before selectively extracting the input embedding tensor. This is an embedding-inspection path, not a full model load.
- `scripts/validate_gpt2_checkpoint_parity.py` verifies the full checkpoint SHA-256, maps the complete state dict into `GPT2_SMALL_CONFIG`, checks the pinned architecture metadata, and compares deterministic logits against Hugging Face from the same local snapshot at explicit tolerances. It uses supplied token IDs, deliberately independent of tokenizer installation.

### Evidence boundary

These are separate checks, not one end-to-end result:

1. **Tokenizer mapping:** proves that the selected GPT-2 tokenizer and pinned tokenizer asset assign the same byte sequences and IDs. It does not by itself prove the full tokenizer pipeline, normalization or every decoding behavior.
2. **Published-checkpoint parity:** proves parameter mapping and numerical forward-pass agreement for the tested token-ID sequences. It does not test tokenizer pre-tokenization, a generated continuation, stopping behavior or language quality.
3. **Text-to-generation integration:** `TiktokenTokenizer` and `generate.py` can be composed, but the generation loop accepts IDs only, has no EOS stopping rule and does not use a KV cache. The existing text/ID integration test uses a randomly initialized model, not the published checkpoint.
4. **Trained-checkpoint continuity:** remains a G8 acceptance criterion. No training loop, optimizer, trained-checkpoint save/reload lifecycle or integrated generation-after-training is implemented; issue #656 remains gated.

The two opt-in validation scripts are documented and implemented, but the repository currently contains no archived execution reports establishing that the pinned tokenizer asset and full published checkpoint have actually passed. Issue [#2143](https://github.com/JM-Brun/llm-lab/issues/2143) remains open and owns that empirical validation. The reports should identify the same repository and immutable revision and preserve checkpoint/tokenizer hashes, library versions, configuration, tensor/logit metadata and tolerances.

### Pedagogical correction applied

The bilingual Build pages now distinguish the existing random-weight architectural parity test from the two prepared-but-unexecuted pinned-asset validations. They no longer imply that tokenizer parity tooling is absent, nor that the existence of a converter is evidence that published weights have passed validation.

No new milestone, issue or implementation scope is introduced. G8 ownership and its authorization gate remain unchanged; G9 checkpoint evidence remains unverified until the reports are produced and archived. No local test run or CI execution is claimed.
