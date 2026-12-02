# Practice companion inventory — 2026-12-01

> **Lifecycle reconciliation — 2026-12-02:** This inventory remains the source-level baseline for **51 unique Practice companion destinations**. The later merged [PR #1839](https://github.com/JM-Brun/llm-lab/pull/1839) aligned selected collections, while [PR #1961](https://github.com/JM-Brun/llm-lab/pull/1961) and [PR #1960](https://github.com/JM-Brun/llm-lab/pull/1960) improved the Transformer/Q/K/V practice progression using existing companion pages; these PRs did not add new companion destinations, so the 51-entry count is not invalidated by them.
>
> Manual-validation ownership has changed since the original inventory: #483 and #584 are closed; their manual accessibility remainder is centralized in deferred [#1901](https://github.com/JM-Brun/llm-lab/issues/1901). General menu/resource-map accessibility is separately owned by [#1928](https://github.com/JM-Brun/llm-lab/issues/1928), graph-specific touch interaction by [#416](https://github.com/JM-Brun/llm-lab/issues/416), rendered curriculum/navigation crosswalk by [#337](https://github.com/JM-Brun/llm-lab/issues/337), and independent learner evidence by [#447](https://github.com/JM-Brun/llm-lab/issues/447), gated by #1901. Keep these boundaries distinct.
>
**Owner:** [#1512 — Standardize dedicated practice pages across all learning pages](https://github.com/JM-Brun/llm-lab/issues/1512)  
**Scope:** source-level inventory of the 51 bilingual per-lesson companion destinations.  
**Method:** inspect the FR/EN catalogues, all 102 companion QMD files, their PAGE-MAP IDs and `related` fields, their return links, and the corresponding learning-page links. This is a repository-source audit, not a deployed-browser or manual accessibility validation.

## 1. Result

| Check | FR | EN | Result |
|---|---:|---:|---|
| Catalogue entries under “exercises by lesson” | 51 | 51 | Exact |
| Companion QMD files | 51 | 51 | Exact |
| PAGE-MAP companion IDs | 51 | 51 | Present and language-qualified |
| Companion return links | 51 | 51 | Present |
| Associated source-page links to companion | 51 | 51 | Present in normal reading flow |
| Links found only inside collapsed resource blocks | 0 | 0 | None |

The catalogue, Quarto render list and nested Practice navigation were independently reconciled on current `main`: each language has the same 51 companion destinations in all three projections. The standalone experimental-evaluation guide and the catalogue index remain outside the 51-page companion denominator. The 84 PAGE-MAP records with `destination:practice` are a different grain and are not used as a substitute.

All 51 companion pairs were inspected. The following table records the companion identity and its primary return target. It is an index of the audit, not a new source of navigation metadata.

## 2. Companion-to-learning-page inventory

| # | FR companion | EN companion | Primary return target | Relationship note |
|---:|---|---|---|---|
| 1 | `fr/llm-overview-exercises` | `en/llm-overview-exercises` | `llm-overview` | Dedicated companion |
| 2 | `fr/generation-exercises` | `en/generation-exercises` | `generation` | Also relates to the shared Generation exercise collection |
| 3 | `fr/in-context-learning-exercises` | `en/in-context-learning-exercises` | `in-context-learning` | Dedicated companion |
| 4 | `fr/context-engineering-exercises` | `en/context-engineering-exercises` | `context-engineering` | Includes a contextual deep link to generation/scoring practice |
| 5 | `fr/text-data-exercises` | `en/text-data-exercises` | `text-data` | Intentionally shared with the `language-representation` concept bridge |
| 6 | `fr/embedding-space-exercises` | `en/embedding-space-exercises` | `embedding-space` | Dedicated companion |
| 7 | `fr/positional-encoding-exercises` | `en/positional-encoding-exercises` | `positional-encoding` | Dedicated companion |
| 8 | `fr/contextualized-representations-exercises` | `en/contextualized-representations-exercises` | `contextualized-representations` | General link plus a contextual exercise deep link |
| 9 | `fr/transformer-exercises` | `en/transformer-exercises` | `transformer` | Dedicated companion |
| 10 | `fr/queries-keys-values-exercises` | `en/queries-keys-values-exercises` | `queries-keys-values` | Also links to the shared Attention practice collection |
| 11 | `fr/scaled-dot-product-attention-exercises` | `en/scaled-dot-product-attention-exercises` | `scaled-dot-product-attention` | Also links to the shared Attention practice collection |
| 12 | `fr/causal-masking-exercises` | `en/causal-masking-exercises` | `causal-masking` | Also links to the shared Attention practice collection |
| 13 | `fr/logits-exercises` | `en/logits-exercises` | `logits` | Cross-references Transformer and attention |
| 14 | `fr/probabilites-exercises` | `en/probabilities-exercises` | `probabilites` / `probabilities` | Localized basename |
| 15 | `fr/entropy-exercises` | `en/entropy-exercises` | `entropy` | Cross-references likelihood |
| 16 | `fr/vraisemblance-exercises` | `en/likelihood-exercises` | `vraisemblance` / `likelihood` | Localized basename |
| 17 | `fr/cross-entropy-exercises` | `en/cross-entropy-exercises` | `cross-entropy` | Also links to mathematical-foundations practice |
| 18 | `fr/loss-exercises` | `en/loss-exercises` | `loss` | Cross-references tensors and likelihood |
| 19 | `fr/gradients-exercises` | `en/gradients-exercises` | `gradients` | Cross-references cross-entropy and mathematical foundations |
| 20 | `fr/training-loop-exercises` | `en/training-loop-exercises` | `training-loop` | Dedicated companion |
| 21 | `fr/post-training-exercises` | `en/post-training-exercises` | `post-training` | Related to training-loop and LLM limitations; return target remains post-training |
| 22 | `fr/transformer-architectures-exercises` | `en/transformer-architectures-exercises` | `transformer-architectures` | Dedicated companion |
| 23 | `fr/llm-limits-exercises` | `en/llm-limits-exercises` | `llm-limits` | Dedicated companion |
| 24 | `fr/corpus-preparation-exercises` | `en/corpus-preparation-exercises` | `corpus-preparation` | Dedicated Build companion |
| 25 | `fr/training-examples-exercises` | `en/training-examples-exercises` | `training-examples` | Dedicated Build companion |
| 26 | `fr/gpt-config-walkthrough-exercises` | `en/gpt-config-walkthrough-exercises` | `gpt-config-walkthrough` | Dedicated Build companion |
| 27 | `fr/gpt-ops-walkthrough-exercises` | `en/gpt-ops-walkthrough-exercises` | `gpt-ops-walkthrough` | Dedicated Build companion |
| 28 | `fr/transformer-block-walkthrough-exercises` | `en/transformer-block-walkthrough-exercises` | `transformer-block-walkthrough` | Dedicated Build companion |
| 29 | `fr/gpt-model-walkthrough-exercises` | `en/gpt-model-walkthrough-exercises` | `gpt-model-walkthrough` | Dedicated Build companion |
| 30 | `fr/gpt-generation-walkthrough-exercises` | `en/gpt-generation-walkthrough-exercises` | `gpt-generation-walkthrough` | Dedicated Build companion |
| 31 | `fr/cross-attention-exercises` | `en/cross-attention-exercises` | `cross-attention` | Also links to the shared Attention practice collection |
| 32 | `fr/rope-exercises` | `en/rope-exercises` | `rope` | Dedicated companion |
| 33 | `fr/sinusoidal-positional-encoding-exercises` | `en/sinusoidal-positional-encoding-exercises` | `sinusoidal-positional-encoding` | Dedicated companion |
| 34 | `fr/hybrid-llm-architectures-exercises` | `en/hybrid-llm-architectures-exercises` | `hybrid-llm-architectures` | Dedicated companion |
| 35 | `fr/multimodal-architectures-exercises` | `en/multimodal-architectures-exercises` | `multimodal-architectures` | Dedicated companion |
| 36 | `fr/next-concept-modeling-exercises` | `en/next-concept-modeling-exercises` | `next-concept-modeling` | Dedicated companion |
| 37 | `fr/zipf-law-exercises` | `en/zipf-law-exercises` | `advent-calendar-story-day-01` | Calendar story association; not a homonymous canonical lesson |
| 38 | `fr/tokenization-strategies-exercises` | `en/tokenization-strategies-exercises` | `tokenization-strategies` | Lesson link targets the `pipeline-diagnostic` anchor |
| 39 | `fr/unicode-text-exercises` | `en/unicode-text-exercises` | `unicode-text` | Dedicated companion |
| 40 | `fr/embeddings-deep-dive-exercises` | `en/embeddings-deep-dive-exercises` | `embeddings-deep-dive` | Dedicated guided experiment |
| 41 | `fr/tensors-exercises` | `en/tensors-exercises` | `tensors` | Dedicated Deepen companion |
| 42 | `fr/universal-artificial-intelligence-exercises` | `en/universal-artificial-intelligence-exercises` | `universal-artificial-intelligence` | Dedicated Deepen companion |
| 43 | `fr/score-centering-exercises` | `en/score-centering-exercises` | `score-centering` | Dedicated Deepen companion |
| 44 | `fr/decoding-strategies-exercises` | `en/decoding-strategies-exercises` | `decoding-strategies` | Dedicated Deepen companion |
| 45 | `fr/llm-computational-complexity-exercises` | `en/llm-computational-complexity-exercises` | `llm-computational-complexity` | Dedicated Deepen companion |
| 46 | `fr/compression-revision-exercises` | `en/compression-revision-exercises` | `compression-revision` | Companion to a revision/concept-bridge page, not a new core lesson |
| 47 | `fr/rag-memory-boundaries-exercises` | `en/rag-memory-boundaries-exercises` | `rag-memory-boundaries` | Integrative companion; related to context-engineering and ICL |
| 48 | `fr/document-retrieval-exercises` | `en/document-retrieval-exercises` | `document-retrieval` | Own companion plus a distinct link to integrative RAG practice |
| 49 | `fr/emergence-exercises` | `en/emergence-exercises` | `emergence` | Dedicated companion |
| 50 | `fr/llm-evolution-exercises` | `en/llm-evolution-exercises` | `llm-evolution` | Dedicated companion; visible general link verified |
| 51 | `fr/jepa-platonic-representation-exercises` | `en/jepa-platonic-representation-exercises` | `jepa-platonic-representation` | Dedicated Deepen companion |

## 3. Interpretation of shared and non-canonical relationships

The 51 entries are unique companion destinations, not 51 mandatory one-to-one lesson edges. Two destinations deliberately sit outside a simple lesson-to-companion mapping (the calendar story and the revision bridge). Preserve these distinctions:

- **Shared destination:** `text-data` also serves the `language-representation` bridge. This is intentional and was reconciled in #1827/#1834; do not create a duplicate companion.
- **Thematic practice collections:** Generation and Attention companions link to broader collections. A collection link is not a second per-lesson companion.
- **Integrated transfer:** `document-retrieval` has a focused companion and a separate end-to-end RAG/memory companion. Keep both; they test different scopes.
- **Calendar activity:** the Zipf companion belongs to the Day 01 story and the Zipf activity; it is not evidence for a new canonical Understand lesson.
- **Revision bridge:** `compression-revision` has its own practice companion but is not an additional core lesson.
- **Cross-topic `related` metadata:** multiple related IDs provide context and discovery. They do not replace the explicit return link to the associated lesson, story or revision page, or imply that every related page shares the companion.

The two localized filenames (`probabilites` / `probabilities` and `vraisemblance` / `likelihood`) are intentional and all lesson links use the corresponding language-specific path.

## 4. Audit boundaries

This pass confirms source-level existence, identity, reciprocal navigation and visible link placement. It does **not** establish:

- deployed Pages behavior for every route or viewport;
- complete semantic equivalence of all questions, hints, numerical assumptions and answer keys;
- keyboard, touch, focus, or screen-reader usability;
- whether a learner can complete the activities unaided or transfer the concepts.

Existing source-level content audits and batch reviews in #1512 remain the evidence for question/answer preservation and FR/EN parity. Do not repeat them merely to reproduce the same result. Manual Q/K/V/computational-spine accessibility belongs to #1901; general menu/resource-map accessibility belongs to #1928; graph-specific interaction belongs to #416. The independent learner pilot belongs to #447 and remains gated by #1901.

## 5. Remaining work

1. Reuse this inventory as the source-level navigation baseline; update it only when a companion, primary return target, shared-destination rationale or navigation projection changes.
2. Run a deployed rendered-link check for destinations not covered by an existing targeted browser artifact.
3. Complete the deferred human keyboard/touch/screen-reader sessions through #1901 (Q/K/V and computational spine), #1928 (menu/resource map) and #416 (concept graph), recording device, browser, assistive technology and reproducible observations.
4. Execute the NumPy Q/K/V example and record the actual output under the existing activity pilot; this is not implied by the page inventory.
5. Run the independent learner protocol in #447 only after the #1901 accessibility gate is satisfied.

No page, question, answer, anchor, route, metadata field, collection, registry, test or generated projection is changed by this inventory.
