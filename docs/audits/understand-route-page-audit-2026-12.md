# Understand route — page-by-page audit

**Date:** 2026-12-08  
**Owning issue:** [#2145](https://github.com/JM-Brun/llm-lab/issues/2145)  
**Scope:** source-level audit of the canonical Understand route, one page at a time. This record is not a certification of the rendered site or learner outcomes.

## Method and evidence boundary

For each page, compare its contract in `data/guided-route.yml`, page-map metadata and FR/EN source with existing source records, extractions, audits and cross-source syntheses. Identify comparable external explanations and their distinctive contributions; preserve each source's inspection limits. Then assess scientific fidelity, explanatory progression, examples, visuals, navigation and boundaries with Deepen, Build and Practice.

Do not re-ingest sources already sufficiently audited. A source record is not proof of full inspection. Do not remove information without a canonical destination.

**Rendering status:** source files and SVG assets were inspected where indicated. The live pages were not successfully retrieved through browser inspection in this pass. No claim is made about rendered layout, mobile behavior, keyboard interaction, accessibility or learner comprehension. The remaining bounded published-page checks are coordinated with #2127 and the visual-audit work in #1729.

## Route order and progress

The order follows `data/guided-route.yml`. Pages repeated in the later predictive-distribution branches are audited once.

| Order | Page | Status | Decision |
|---:|---|---|---|
| 1 | `llm-overview` | First-pass source audit | Keep; targeted metadata/source-traceability follow-up |
| 2 | `language-representation` | Source-level audit | Keep as bridge; narrow specialist detail in section 6; browser continuity under #2127 |
| 3 | `text-data` | Source-level audit | Keep; reconcile stale source-dossier example |
| 4 | `embedding-space` | Source-level audit | Keep; expose the FR Practice link consistently; decide whether localized worked examples are intentional |
| 5 | `positional-encoding` | Not yet audited here | Reuse positional source synthesis and #1739 |
| 6 | `contextualized-representations` | Not yet audited here | Reuse contextualized research and pedagogical audits |
| 7 | `transformer` | Not yet audited here | Respect system-overview / mechanism boundary |
| 8 | `queries-keys-values` | Not yet audited here | Reuse Q/K/V source reviews |
| 9 | `scaled-dot-product-attention` | Not yet audited here | Keep score-scaling derivations in Deepen |
| 10 | `causal-masking` | Not yet audited here | Check allowed/blocked convention and causal invariant |
| 11 | `logits` | Not yet audited here | Check vocabulary axis and output projection |
| 12 | `probabilites` | Not yet audited here | Check normalization axis and distribution semantics |
| 13 | `entropy` | Not yet audited here | Distinguish distribution uncertainty from observed-token surprisal |
| 14 | `generation` | Not yet audited here | Reuse once for its inference branch |
| 15 | `in-context-learning` | Not yet audited here | Keep context use distinct from weight updates |
| 16 | `context-engineering` | Not yet audited here | Keep system/context design distinct from model computation |
| 17 | `vraisemblance` | Not yet audited here | Reuse once for observed-target scoring |
| 18 | `cross-entropy` | Not yet audited here | Distinguish per-target loss from aggregate evaluation |
| 19 | `loss` | Not yet audited here | Training objective |
| 20 | `gradients` | Not yet audited here | Backpropagation and parameter sensitivity |
| 21 | `training-loop` | Not yet audited here | Training orchestration; implementation belongs to Build |

This is not a list of mandatory prerequisites. Build remains independent under #78.

---

## 1. Panorama — `fr/llm-overview`

**Contract:** stage `orientation`. The reader should identify the next-token distribution, follow two autoregressive prediction/reinjection steps, and understand that parameters remain fixed during those inference steps.

**Observed fit:** the page covers the expected system-level view: next-token prediction, conditional distribution, autoregressive feedback, fixed parameters during inference, Transformer-family distinctions, and the difference between architecture, learning and use. It distinguishes generation, observed-target scoring and learning as different uses of predictive computation.

**Comparable sources already in the repository:**

- Raschka, *Build a Large Language Model (From Scratch)*, chapter 1: LLM overview, Transformer families, next-token prediction and build/use stages.
- Jose Parreño Garcia, three-layer framework: data, base-model training and adaptation; useful lifecycle framing, but not a substitute for precise computational distinctions.
- Andrej Karpathy, *Deep Dive into LLMs like ChatGPT*: broad end-to-end narrative. The project review uses chapter markers and transcript material; it is not a claim of full audiovisual inspection.
- Lin, *Six misconceptions about large language models*: distinctions between objective and deployed system, distribution and sample, context and memory, competence and agency. Reconcile its review/integration status before calling it fully integrated.

The two principal visual assets have distinct jobs: one traces the path to generation; the other shows the shared predictive computation and its different uses.

**Decision:** keep; no substantive rewrite justified. Do not add detailed tokenizer, attention, scoring or training mechanics. Reconcile source traceability and page metadata with the `orientation` stage. Asset inspection does not certify the published rendering.

---

## 2. Why represent language numerically? — `fr/language-representation`

**Contract:** first page in the `text-input` stage, explicitly marked as a **preview / conceptual bridge**. It mobilizes token, token ID, token embedding and contextualized representation. Its outcome is to explain how learned vectors and network transformations make linguistic regularities usable for prediction, while distinguishing ID, initial vector and contextualized state.

### Fit and source comparison

Sections 1–5 follow the declared objective:

1. Neural networks learn through numerical operations; this does not mean computers cannot manipulate symbolic text.
2. An arbitrary integer ID is an address, not a meaningful numerical measurement.
3. Learned vectors provide objects that network operations can transform.
4. Distributional learning offers an intuition for how usage regularities inform representations.
5. The same initial lookup can lead to different later states under different contexts.

The *situation* example motivates contextualization, and the page qualifies the simplifying assumption that both occurrences share an ID.

| Source | Distinct contribution | Boundary |
|---|---|---|
| Raschka, chapter 2 | Concrete token-ID → embedding-table lookup and same-ID/same-row behavior | Build-oriented treatment; not evidence that every architecture adds positions in the same way |
| Mikolov et al. (2013), Word2Vec | Historical distributional-learning intuition from local context prediction | Static word-type embeddings, not the token-embedding and contextual-state pipeline of a modern GPT |
| Ethayarajh (2019) | Empirical study of contextuality in ELMo, BERT and GPT-2; same-word representations become more context-specific in upper layers in the studied models | Model-, layer-, metric- and corpus-specific; does not assign human-readable meanings to hidden dimensions |
| Jay Alammar, *The Illustrated Word2vec* | Clear visual explanation of vectors and distributional learning | GloVe/static word vectors; analogies are not universal properties of Transformer token embeddings |
| Rushang Chauhan, *Embeddings: The Bridge Between Tokens and Context* | Accessible visual bridge between token embeddings and contextual representations | Secondary introductory explanation; attribution alone does not grant figure-reuse permission |
| Hesam Sheikh Hessani, *LLM Embeddings Explained* | Broad visual overview of embedding families | Most taxonomy and geometric detail belongs in Deepen, not this bridge |

The project already has a source-level pedagogical audit of embedding/contextualization lessons and a dedicated intellectual-contribution synthesis. Reuse those records. Ethayarajh's extraction is a focused representation of measures and findings, not a fresh reproduction of the experiments.

### Section 6: dimensions and dependencies

The first five sections fit the preview role. Section 6 expands into a substantial end-to-end dimensions/dependency reference: `V`, `T`, `d_model`, `H_q`, `H_kv`, `d_head`, `d_ff`, `N_layers`, MHA versus GQA/MQA, weight tying, output-projection orientation, vocabulary reindexing and optimizer-state permutation.

Some dimension mapping is useful and explicitly requested; do **not** delete the section wholesale. Its specialist detail, however, risks turning a preview into a second tensor/attention/implementation lesson.

**Candidate refinement (not yet implemented):**

- Keep the interface map and essential axes `V`, `T`, `d_model` and depth.
- Keep the conceptual distinction between changing segmentation and bijectively renumbering an unchanged vocabulary.
- Preserve the caveat that positional information is not always added to initial embeddings; the diagram must not imply universal absolute-position addition.
- Move detailed `H_q/H_{kv}/d_head` and GQA/MQA shape comparisons to the Q/K/V, Transformer or tensor lesson where those operations are taught.
- Move optimizer-state permutation and training-resumption details to Build/training documentation. The bridge only needs the conceptual condition that all token-indexed parameters and labels must be permuted consistently.
- Keep weight tying as a brief qualification or link rather than a prerequisite.
- Clarify that “memory” in the sequence-length dependency diagram means resource cost/cache storage, not external memory or retrieval.
- Avoid duplicating the full tokenizer compatibility explanation in `text-data`: this page owns the abstract distinction between relabelling and changing units; `text-data` owns the concrete tokenizer/vocabulary/checkpoint contract.

Coordinate changes with #2127, which explicitly requests dimension consistency and prohibits turning the bridge into another attention lesson.

**Source traceability:** the page relies mainly on internal links and does not expose a compact external source trail beside its distributional and contextuality claims. Consider unobtrusive primary-source links to Mikolov (static distributional embeddings) and Ethayarajh (contextuality), clearly labelled for what each establishes.

**Visual status:** the page has a compact text-to-representation figure and two Mermaid diagrams, with dense tables. The diagrams serve real purposes; the principal risk is density and scope, not lack of decoration. Browser rendering, Mermaid layout, table wrapping, mobile readability and accessibility remain unverified. #2127 owns the bounded published-page inspection.

**Decision:** keep the page as a bridge; refine section 6 only after coordination with #2127. No new concept page or parallel graph is justified.

---

## 3. From text to tokens — `fr/text-data`

**Contract:** second page in `text-input`. The reader distinguishes text, tokens and IDs; understands IDs as tokenizer-specific addresses rather than semantic quantities; follows text → IDs; and explains what may differ between tokenizers. The skeleton explicitly says tokenizer algorithms are not required knowledge here.

### Page coverage

The page includes:

- A concrete GPT-2 tokenization of the running French prompt, including fragments that do not align with visible words.
- A specific UTF-8 multi-byte `ç` example that can be split across tokens.
- A same-text comparison under `gpt2` and `cl100k_base` (15 versus 11 tokens), correctly qualified as one example rather than a universal ranking.
- Token / ID / embedding lookup distinctions.
- The tokenizer/vocabulary/checkpoint compatibility contract, including input embedding rows and output vocabulary scores.
- Special-token handling.
- Context-window, sequence-length and multilingual token-cost consequences.
- The distinction between encoding a prompt at inference and preparing/fitting a tokenizer during model construction.
- Links to dedicated exercises, tokenizer strategies, Unicode, corpus preparation and embedding lessons.

The page scope explicitly includes text → tokens → IDs → initial embedding lookup, while algorithmic segmentation is delegated to the dedicated strategy lesson. The lookup is therefore a hand-off, not an accidental duplication of the embedding lesson.

### Existing source synthesis — do not re-ingest

The canonical [tokenization and embeddings source collection](../source-reviews/tokenization-embeddings-source-collection.md) is already a substantial synthesis. Its 2026-11-26 snapshot reports 32 explicit collection memberships, 12 extraction files and 45 atomic items. These are inventory counts only, not proof of complete scanning or pedagogical quality.

Relevant explanatory sources have distinct roles:

- **Raschka, chapter 2:** token units, vocabulary, IDs, encode/decode and the contrast between a simplified educational tokenizer and pretrained GPT-2. Existing extraction reuses earlier audits; no new notebook execution is claimed.
- **Karpathy, Let's build the GPT Tokenizer:** Unicode code points → UTF-8 bytes → byte-level BPE, merge ranks, pre-tokenization and special tokens. The extraction uses public chapter markers and third-party transcript material; the video was not fully inspected audiovisually.
- **Hugging Face LLM Course, chapter 6:** selective comparison of BERT/WordPiece, GPT-2/BPE and XLNet/Unigram, plus tokenizer components and construction. The course audit is selective and examples were not executed.
- **Hugging Face Tokenizers, tiktoken, minbpe and SentencePiece:** implementation and pipeline distinctions. Existing reviews are preferable to duplicate atomic extractions.
- **Gage (1994), Sennrich et al. (2016) and related papers:** historical and algorithmic foundations. The page correctly does not teach BPE internals; byte-pair compression, NLP subword BPE and GPT-specific byte-level conventions must not be described as one unchanged algorithm.
- **Ahia, Ali, Wegmann, Arnett and TokLens:** language-dependent token costs and tokenizer evaluation. Detailed metrics, experimental scopes and downstream-quality caveats belong in Deepen/evaluation, not the core text-input lesson.

### Fit and boundary

**Strong alignment.** The page explains what the skeleton requires without teaching BPE, WordPiece or Unigram. Concrete examples show that token boundaries need not match visible words and that IDs are tokenizer-specific. The checkpoint contract is an important bridge to embedding lookup and output logits.

The `ç` example is a useful edge case, but its explanation should remain short and link to Unicode/UTF-8 for the full character/byte distinction. The 15-versus-11 comparison is appropriate while clearly local to this prompt.

The “why tokenization matters” section includes context budget, a dense-attention `T^2` estimate and language-dependent costs. These consequences are relevant, but detailed compute accounting and multilingual evaluation have dedicated destinations. Retain the core message that token count affects context budget and sequence processing; keep the `T^2` statement compact and architecture-scoped or move its derivation to the complexity/evaluation page. Keep comparative multilingual metrics in `tokenizer-design-evaluation`.

### Concrete documentation discrepancy

The current `text-data` page and `tokenizer-design-evaluation.qmd` use the exact French prompt comparison **15 tokens (GPT-2) versus 11 (`cl100k_base`)**. The older §9.1 of the source-collection dossier still refers to a different controlled example, “2 + 2 = 4” (5 versus 7 tokens). The dossier is stale relative to the current page. Reconcile the dossier with the current canonical example, or document why both examples are intentionally retained. Do not reintroduce an obsolete example merely to satisfy the old note.

**Visual status:** the lesson uses an inspectable token-output block, concise tables and a pipeline stepper rather than a large decorative diagram. The reproducible trace is correctly routed to Practice. No additional generic tokenizer infographic is justified without a demonstrated learning gap. Live rendering, mobile wrapping, stepper behavior, equations, links and FR/EN parity remain unverified.

**Decision:** keep; no new ingestion and no algorithmic expansion. Reconcile the stale source dossier example, preserve the tokenizer/checkpoint contract, and keep detailed algorithm, Unicode and tokenizer-quality material in specialist destinations.

---

## 4. From IDs to vectors — `fr/embedding-space`

**Contract:** first lesson in the `representations` stage. The reader should trace an ordered ID sequence to the corresponding ordered embedding rows and explain why repeated occurrences of the same ID retrieve the same initial vector at a fixed table. The lesson owns lookup; positional processing and contextualization are the next lessons.

### Fit and scientific content

The current FR page follows the contract closely:

- It starts from the actual prefix and points to the exact final GPT-2 token ID, while keeping the generated continuation separate from the observed prefix.
- It distinguishes sequence position (t), token ID (i_t), row address and stored vector.
- It follows a toy sequence through the lookup in order and makes the repeated-ID invariant explicit.
- It defines (E\in\mathbb{R}^{V\times d}), a single lookup (E_{i,:}\in\mathbb{R}^{d}), and the sequence result (X\in\mathbb{R}^{T\times d}).
- It distinguishes tokenizer-provided IDs from learned embedding parameters and explains that gradients can contribute to updating a selected row during training.
- It clearly separates initial lookup from later positional processing and contextualized hidden states.

The core mathematical claims are correct at the stated level. The page does not claim that IDs encode semantics or that the initial lookup already uses neighbouring tokens.

### Source comparison and evidence limits

The existing [embedding-space intellectual-contribution audit](../source-syntheses/embedding-space-intellectual-contributions-pilot-2026-11.md) and [pedagogical audit](representations-pedagogical-audit.md) already provide the canonical source comparison. No new ingestion is warranted.

| Source | What it supports | What it does not support |
|---|---|---|
| Hesam Sheikh Hessani, *LLM Embeddings Explained* | Introductory explanation of token IDs, lookup, and the distinction between initial and contextualized representations | Treating all embedding families as equivalent; the interactive atlas was not manually operated in the audit |
| Raschka, chapter 2 | Vocabulary/ID input contract and the transition toward token embeddings | The existing extraction is primarily about tokenization/vocabulary; do not over-attribute the full lookup lesson to this extraction |
| PyTorch `torch.nn.Embedding` documentation | API-specific semantics: integer indices select rows and the output gains an embedding-dimension axis | Evidence that the project GPT uses PyTorch; the project's reference path is NumPy-based, and the API review is not code execution |
| Ethayarajh (2019) | Empirical context-dependence of representations in the evaluated ELMo/BERT/GPT-2 settings | The lookup operation itself or a universal interpretation of hidden states |
| Li et al. (2020), Steck et al. (2024) | Sentence-level geometry, anisotropy and limits of cosine similarity | Core token lookup; these belong to the geometry/similarity destinations |

The visual guide by Hesam is a pedagogical comparator, not a primary technical authority. The external Rushang Chauhan illustration remains subject to asset-specific reuse review under #156; it must not be copied merely with attribution.

### Visual and Practice assessment

The lesson already has a project-authored lookup figure with a dedicated mobile composition. It distinguishes the row address from the vector stored in the row, which is exactly the visual job required here. The 2026-12-08 visual research explicitly recommends **not** adding another generic Token ID → row → vector flowchart. The existing table, matrix formula and figure are complementary; a second generic illustration would be redundant.

The Practice hub owns the more extended questions: matrix parameter count, projection limits, positional mechanism comparison, coordinated ID renumbering and distinguishing an embedding from a definition. These are appropriately outside the core explanation.

### Bilingual and navigation discrepancy

There is one concrete source-level parity issue:

- The English page has a visible `## Practice` section with a direct link to its dedicated Practice page.
- The French page has no corresponding `## Exercices` section; its Practice link is nested inside the collapsed supplementary-resources block.
- The current French worked example uses `[5,17,42,5,17]` and “le scribe décrit le scribe”, while the English page and the dedicated text-data exercise use `[17,42,8,17]` with a different localized phrase. The French change was introduced intentionally in #2122 to restore the running narrative, so this is not automatically a scientific error. However, the page should make clear that the worked sequence is illustrative and separate from the exercise sequence (which it currently does), and the language versions should offer equivalent visibility of Practice.

**Candidate action:** add a visible French `## Exercices` section analogous to English, linking to `exercises/embedding-space.qmd`, and remove the hidden duplicate Practice bullet from the supplementary block. Decide separately whether to harmonize the toy sequences or retain localized examples with an explicit distinction. Do not silently overwrite the French narrative motif.

### Decision

**Keep the lesson and its existing figure.** Its central lookup explanation is strong and aligned with the route. No new image, geometry section or implementation detail is justified. The only clear learner-facing correction is the visibility/parity of the French Practice link; example-sequence harmonization is a small editorial decision, not a correctness defect.

**Validation boundary:** source files, page metadata, existing audit records and desktop/mobile SVG assets were inspected. Live rendering, mobile layout, keyboard navigation and accessibility were not independently revalidated here. The prior #1493 audit records earlier checks, but its remaining mobile check and its historical claims must not be treated as current evidence without a new run.

---

## Cross-page ownership rules reaffirmed

- Panorama: system-level mental model.
- `language-representation`: motivation for numerical representations; ID / initial vector / contextualized state.
- `text-data`: concrete text → token → ID mapping and tokenizer compatibility contract.
- `embedding-space`: actual lookup and vector/table properties.
- `positional-encoding`: where and how positional information enters.
- `contextualized-representations`: context-dependent state transformation.
- Transformer/QKV/attention lessons: detailed block operations.
- Deepen: derivations, variants, detailed Unicode/tokenizer algorithms and research-level evaluation.
- Build: implementation and training-resumption details.
- Practice: executable traces, controlled perturbations and exercises.

No information should be deleted solely to shorten a page. Every proposed move must name its destination and preserve a working link.

## Immediate next work

1. Reconcile the stale token-count example in the tokenization source-collection dossier.
2. Agree with #2127 on the boundary of section 6 in `language-representation`; do not duplicate its browser checks.
3. Continue with `embedding-space`, reusing #1493, `representations-pedagogical-audit.md` and `embedding-space-visual-research-2026-12-08.md`.
4. Complete rendered FR/EN validation through existing browser-audit owners and record exact evidence.
