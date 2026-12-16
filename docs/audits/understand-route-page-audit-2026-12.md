# Understand route — page-by-page audit

**Started:** 2026-12-08 · **Status reconciliation:** 2026-12-09  
**Owning issue:** [#2145](https://github.com/JM-Brun/llm-lab/issues/2145)  
**Scope:** source-level audit of the canonical Understand route, one page at a time. This record is not a certification of the rendered site or learner outcomes. The source-level pass now covers 21/21 bilingual page pairs; subsequent corrections and targeted published-artifact checks are recorded in the owning issues and PRs, not by repeating the source audit.

## Method and evidence boundary

For each page, compare its contract in `data/guided-route.yml`, page-map metadata and FR/EN source with existing source records, extractions, audits and cross-source syntheses. Identify comparable external explanations and their distinctive contributions; preserve each source's inspection limits. Then assess scientific fidelity, explanatory progression, examples, visuals, navigation and boundaries with Deepen, Build and Practice.

Do not re-ingest sources already sufficiently audited. A source record is not proof of full inspection. Do not remove information without a canonical destination.

**Rendering status at the source-audit pass:** source files and SVG assets were inspected where indicated. The live pages were not successfully retrieved through browser inspection in that pass. Later, targeted published-artifact checks were recorded in #2127. The visual-audit issue #1729 was reopened on 2026-12-09 because its last recorded evidence still identified route-wide published visual checks and the MathJax 4 investigation as outstanding. Consult those owner records for their exact scope; this source audit itself makes no claim about full-route rendered layout, mobile behavior, keyboard interaction, accessibility or learner comprehension. Manual accessibility observations remain separately deferred in #1901.

## Route order and progress

The order follows `data/guided-route.yml`. Pages repeated in the later predictive-distribution branches are audited once.

| Order | Page | Status | Decision |
|---:|---|---|---|
| 1 | `llm-overview` | First-pass source audit | Keep; targeted metadata/source-traceability follow-up |
| 2 | `language-representation` | Source-level audit | Keep as bridge; narrow specialist detail in section 6; browser continuity under #2127 |
| 3 | `text-data` | Source-level audit | Keep; reconcile stale source-dossier example |
| 4 | `embedding-space` | Source-level audit | Keep; expose the FR Practice link consistently; decide whether localized worked examples are intentional |
| 5 | `positional-encoding` | Source-level audit | Keep; consider making the Shaw-style relative-vector mechanism visible in the comparison table/figure |
| 6 | `contextualized-representations` | Source-level audit | Keep; existing causal-boundary example and caveats are well placed |
| 7 | `transformer` | Source-level audit | Keep architecture overview; reassess duplicate generation-flow figure and unregistered optional Dev.to link |
| 8 | `queries-keys-values` | Source-level audit | Keep; reconcile the stale analogy description and callout wording in page/source dossiers |
| 9 | `scaled-dot-product-attention` | Source-level audit | Keep; correct stale source-association summary in its pilot dossier |
| 10 | `causal-masking` | Source-level audit | Keep; remove or populate empty FR/EN Practice headings |
| 11 | `logits` | Source-level audit | Keep; optional cleanup of repeated `(B,T,V)` explanation |
| 12 | `probabilites` | Source-level audit | Keep; register or clarify two untracked PyTorch references |
| 13 | `entropy` | Source-level audit | Keep; align FR/EN desktop/mobile figure labels and track Cover & Thomas |
| 14 | `generation` | Source-level audit | Keep the core loop; retain serving optimizations as optional depth; reconcile FR/EN source-link parity |
| 15 | `in-context-learning` | Source-level audit | Keep; retain the bounded Min/Yoo synthesis and optional mechanistic/Bayesian explanations |
| 16 | `context-engineering` | Source-level audit | Keep; context assembly is an application-layer concern, not a Transformer operation |
| 17 | `vraisemblance` | Source-level audit | Keep; route the English perplexity LaTeX defect through #1732 |
| 18 | `cross-entropy` | Source-level audit | Keep; track code-length LaTeX and bibliography provenance gaps |
| 19 | `loss` | Source-level audit | Keep; PyTorch source-to-page relation corrected in PR #2150 |
| 20 | `gradients` | Source-level audit | Keep; desktop backpropagation arrow correction proposed in PR #2151 |
| 21 | `training-loop` | Source-level audit | Keep; toy experiment reproduced; LaTeX and scope wording follow-ups recorded |

**Source-level status (2026-12-08): 21/21 bilingual page pairs have been reviewed at source level.** This does not close the rendered-page, responsive or accessibility gates; the published HTML remains inaccessible to the current audit tools. This is not a list of mandatory prerequisites. Build remains independent under #78.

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

## 5. Positional encoding — `fr/positional-encoding`

**Contract:** second lesson in the `representations` stage. Explain why token content alone does not encode order, compare where positional mechanisms enter the computation, and distinguish explicit position information, implicit order and causal visibility.

### Fit and scientific content

The page is strongly aligned with the route. It begins with the same token ID receiving the same initial embedding at different sequence positions, then motivates the need for an ordering signal. It makes the key distinction explicit:

- absolute position can be injected into the input representation;
- relative information can enter attention through learned relative vectors, score biases or RoPE;
- causal masking restricts which positions are visible;
- NoPE omits an explicit positional transform, while nested causal prefixes may still provide an implicit order signal.

The page correctly states that NoPE does not provide an explicit absolute coordinate or relative distance and does not guarantee length generalization. It also distinguishes RoPE's Q/K rotations after projection from additive position embeddings and from score biases.

The permutation example (“the cat chases the dog” versus “the dog chases the cat”) is an effective motivation. The advanced, collapsed derivation formalizes permutation equivariance only under the stated assumptions: content-only self-attention without positional signal or order-dependent mask. The page correctly qualifies the causal-mask case.

### Comparable sources and their contribution

The canonical [positional-encoding source synthesis](../source-syntheses/positional-encoding-source-synthesis-2026-11-26.md) already provides a strong cross-source comparison. No new ingestion is warranted.

| Source | Distinct contribution | Boundary |
|---|---|---|
| Vaswani et al. (2017), *Attention Is All You Need* | Original sinusoidal absolute encodings, frequency schedule and fixed-offset motivation | Detailed trigonometric derivation belongs in the sinusoidal deep dive; no guarantee of arbitrary-length generalization |
| Shaw et al. (2018) | Learned relative-position representations that affect key compatibility and value aggregation | Distinct from a scalar bias added only to attention scores |
| Raffel et al. (2020), T5 | Learned scalar bias indexed by bucketed query–key relative offset, added before softmax | Bucket counts and caps are configuration-specific |
| Press et al. (2022), ALiBi | Fixed, head-specific linear distance penalty on attention scores | Reported extrapolation is tied to the paper's model and evaluation protocol |
| Su et al. (2021), RoFormer | Position-dependent rotations of projected Q/K create a relative-offset contribution to their dot product | Full rotation algebra, frequency schedules and implementation conventions belong in the RoPE deep dive |
| Raschka (2026), positional embeddings in modern LLMs | Comparative modern overview including partial RoPE, NoPE, hybrid layers, relative bias and implementation conventions | Article text inspected; 38 figures were audited by captions/context, not pixel-by-pixel; linked notebook was not executed |
| Khan et al. (2026), partial RoPE | Experimental qualification of partial-rotation fractions and precomputed sine/cosine table size | Results are specific to the tested model sizes, data and training protocol; not a universal “10% RoPE” rule |
| Jay Alammar, Harvard NLP and Stanford EE269 | Visual and implementation-oriented explanations of positional matrices, code and frequency interpretation | Pedagogical/implementation comparators, not additional primary mechanisms |

The source compilation deliberately separates primary papers from explanatory articles and implementation references. Its evidence limits should remain visible: for example, the Raschka figure review was caption-and-context only, and the linked Qwen3 notebook was statically inspected but not run.

### One small coverage gap in the comparison table

The prose names Shaw-style relative representations and correctly says they can enter both compatibility and value aggregation. The compact table and the three-panel figure, however, show only:
1. absolute input addition;
2. RoPE on Q/K;
3. relative score bias (T5/ALiBi).

This is a defensible schematic of three common insertion points, but it does not visually distinguish Shaw-style relative vectors from scalar score biases. A reader could therefore leave with the impression that all relative mechanisms either rotate Q/K or add a scalar bias.

**Candidate refinement:** add one concise row to the comparison table for Shaw-style relative representations (“key compatibility and value aggregation”), or explicitly label the figure as a selective schematic and point to the prose row. A fourth full visual panel is not automatically necessary; avoid overloading the core lesson.

### Placement and pedagogical quality

The core page keeps the main distinction at a useful level. The permutation-equivariance derivation and sinusoidal geometry are folded under Further exploration; the full RoPE derivation, frequency schedules, partial RoPE and implementation conventions belong in the existing deep dives. The Practice page owns controlled questions about order, position and generalization.

The page is not a second Q/K/V lesson: it locates the insertion points and links to the relevant lessons. It also avoids equating the causal mask with a positional vector.

### Visual and bilingual status

The original figure and its mobile counterpart explain where absolute addition, Q/K rotation and score bias enter. The figure is meaningful and not decorative. FR and EN page structures expose Practice and Further exploration separately.

Source-level inspection only. Live layout, mobile rendering, figure scaling, keyboard navigation and accessibility were not independently checked in this pass. The existing #1739 contribution audit and source synthesis are bounded historical evidence, not a current browser certificate.

### Decision

**Keep; no refactor or new page justified.** Consider a small clarification for the Shaw-style relative-vector mechanism in the summary table or figure caption. Keep the technical derivations and architecture-specific variants in Deepen. No new source ingestion is needed.

---

## 6. Contextualized representations — `fr/contextualized-representations`

**Contract:** third lesson in the `representations` stage. Explain why two occurrences of the same token can have different hidden states by separating the token ID, initial lookup, position, accessible prefix and network transformations.

### Fit and scientific content

The page is closely aligned with the route and has a particularly useful controlled argument:

- It explicitly assumes a shared token ID for the two uses of *situation*, preventing tokenizer segmentation from being confused with contextualization.
- It distinguishes the identical initial lookup from later hidden states.
- It states that position and context are handled after lookup, with architecture-dependent positional mechanisms.
- It fixes the target position, token ID and model parameters, then varies only the accessible prefix.
- It gives the causal invariant: changing the accessible past may change the state; changing a strictly future token must not change that state in a correctly masked causal GPT.
- It explicitly rejects the stronger claim that contextualization guarantees human-readable semantic clusters or a uniquely interpretable attention head.
- It correctly places Q/K/V projections inside the attention sub-blocks of Transformer layers, not after contextualized representations.

The controlled A/B/C table (reference, past changed, future changed) is a strong teaching device because it turns “context matters” into a testable dependency statement. The distinction between lookup, positional processing and contextual hidden states is consistent with the preceding two lessons.

### Source comparison and evidence

The existing [contextualized-representations research audit](contextualized-representations-research-audit-2026-11-26.md) and [Understand representations intellectual-contribution audit](../source-syntheses/understand-representations-intellectual-contributions-audit-2026-11.md) are the canonical syntheses. No new source ingestion is warranted.

| Source | Contribution | Boundary |
|---|---|---|
| Peters et al. (2018), ELMo | Historical antecedent: learned contextualized word representations from a bidirectional language model | ELMo is a biLSTM, not a GPT/Transformer mechanism |
| Ethayarajh (2019) | Empirical measures of contextuality and anisotropy in ELMo, BERT and GPT-2; layer-dependent contextual specificity in the studied models | Metrics and results are study-specific; not direct evidence of semantic correctness or a clean human sense partition |
| Tenney, Das & Pavlick (2019) | Probing results on where linguistic information is decodable across BERT layers, with evidence of dynamic processing | Probing decodability is not proof of causal use; results are BERT-specific |
| Rushang Chauhan, *Embeddings: The Bridge Between Tokens and Context* | Accessible visual bridge and inspiration for the page's initial-vector/context contrast | Secondary pedagogical source; no permission to reuse its illustration is implied |
| 3Blue1Brown and related visual explainers | Intuitive visual treatment of Transformer computation and context | Useful for visual comparison, not a substitute for the causal dependency argument |

The page's figure explicitly identifies itself as an illustration inspired by Ethayarajh, not measured vectors. The empirical measures, anisotropy, probing, sub-layer decomposition and SAE/interpretability material are correctly allocated to the existing Deepen page and optional Practice activity.

### Placement and visual quality

The core lesson does not expand into a full account of attention, MLP sublayers, probing or mechanistic interpretability. It gives the minimum conceptual mechanism and directs readers to the Transformer, Q/K/V and attention pages. The Practice page owns the controlled perturbation and optional SAE/Neuronpedia investigation; the latter is clearly optional rather than a core prerequisite.

The original figure and mobile variant explain the shared lookup and divergent contextual states. The additional pipeline stepper locates the transformation relative to embeddings and Transformer blocks. These visuals have complementary functions and should be retained.

### Validation status

The source-level research audit records a historical full Quarto/browser review for PR #1728's final head, including bilingual browser review and screenshots. This is useful prior evidence, but it is not a fresh inspection of the current published page. It does not establish learner outcomes or a separate human review of every screenshot.

### Decision

**Keep; no substantive content change justified.** The causal boundary, shared-ID assumption and epistemic caveat are distinctive and appropriately placed. Reuse the existing research and intellectual-contribution audits; do not create another source synthesis or add research-level material to the core lesson.

---

## 7. The Transformer in a GPT — `fr/transformer`

**Contract:** first lesson in the `computation` stage. Trace the transformation of initial/contextualized representations through repeated blocks; introduce the roles of attention and the MLP; stop at logits and distinguish the network's forward pass from autoregressive decoding.

### Fit and scientific content

The page is correctly framed as a **system overview**, not a detailed attention lesson. It makes the main architecture explicit:

- A GPT is built around a decoder-only Transformer; the Transformer is an architecture, not a processing step between independent components.
- The network is a stack of repeated blocks. Each block preserves sequence length and residual-stream width while attention mixes information across permitted positions and the MLP transforms each position independently.
- Residual connections and normalization organize the sublayer transformations; Pre-LN is presented as a common arrangement, not a universal rule.
- The page distinguishes depth (number of blocks) from width (`d_model`) and delegates head/MLP/tensor dimensions to the tensor reference.
- It separates parallel position computation during training from autoregressive token-by-token generation. KV caching reduces recomputation of past keys/values but does not remove the dependency on previously generated tokens.
- The final block output passes through final normalization and an output projection to logits. Softmax, token selection and reinjection are explicitly downstream of the network.

This matches the stage-level result: attention combines information from accessible positions; the MLP transforms each position separately. The Q/K/V projections, scaled scores/softmax/aggregation and causal access rule are handed off to the next three lessons rather than fully taught here.

### Comparable explanations and sources

The existing [comparative pedagogical audit of attention and Transformer explanations](../source-reviews/transformer-attention-pedagogical-comparison-2026-11.md) is the relevant source comparison. It has already inspected the main teaching approaches and records what was not inspected.

| Source | Distinct pedagogical contribution | Boundary |
|---|---|---|
| Jay Alammar, *The Illustrated Transformer* | Progressive visual zoom from architecture to token representations, attention and matrix operations | Primarily the original encoder–decoder translation architecture; do not treat it as a generic decoder-only GPT diagram |
| Jay Alammar, *The Illustrated GPT-2* | More direct decoder-only/autoregressive walkthrough, including causal masking, heads, residuals, logits and KV reuse | GPT-2-era details; its cache explanation is an intuition, not a complete prefill/decode specification; figure reuse requires separate rights review |
| 3Blue1Brown, *Attention in Transformers, step by step* | Contextual ambiguity as motivation; progressive retrieval of Q/K, scores, softmax, masking, V aggregation and multi-head attention | The audit used a full text adaptation and scene-source inspection, not independent audiovisual review; its column-vector convention differs from the row-wise convention common in implementations |
| Polo Club, *Transformer Explainer* (CHI 2026) | Token-centric, interactive flow visualization and progressive expansion of model operations | The paper/source metadata and cached-example controls were inspected; a custom-prompt browser run and assistive-technology/device review were not completed |
| Vaswani et al. (2017), *Attention Is All You Need* | Original Transformer architecture and encoder–decoder block reference | Historical diagram belongs in `transformer-history`; it should not be presented as the architecture of every GPT |

The sources provide complementary pedagogical patterns, not one template to copy. The page appropriately synthesizes an original decoder-only overview rather than reproducing a third-party diagram.

### Visual assessment and possible redundancy

The page has two original figures with different immediate purposes:

1. `transformer-stack`: the complete decoder-only network plus a zoom into a typical pre-LN block.
2. `gpt-data-flow`: the full autoregressive path from text through logits, softmax, selection and context reinjection.

The first figure is essential: it shows the network's internal architecture and distinguishes attention from the position-wise MLP. The second figure makes the network/decoding boundary explicit, but it overlaps substantially with the panorama's `llm-generation-process` figure, which already traces text → tokenization → embeddings → Transformer → logits → softmax → selection/reinjection.

**Candidate refinement:** retain the first figure. Before retaining the second at full size, test whether it adds enough beyond the panorama to justify another full generation-flow diagram. If retained, its distinctive job should be the boundary “Transformer output = logits; decoding starts afterwards”, not a second general generation overview. A compact boundary schematic or a cross-link to the panorama may be sufficient. This is an editorial assessment, not an instruction to delete it without a rendered comparison.

The responsive SVG variants exist for both figures. Their source labels and alt text are informative; actual rendered scaling, mobile readability and keyboard/screen-reader behavior were not validated in this pass.

### Source-traceability gap

The supplementary resources section links to a DEV Community article, *Understanding Transformer: The Architecture Behind Modern AI*. It is not present in `data/sources.yml` under that title or URL, and the URL was not accessible for inspection in this pass. It must not be presented as a vetted or integrated source.

**Candidate action:** either add a canonical source record with an explicit `discovered` / `deferred` or reviewed status after inspection, or remove the link if it adds no distinctive value. Do not silently treat it as part of the compiled evidence. The existing Alammar, 3Blue1Brown and Polo Club reviews are stronger comparators.

### Placement decision

The current boundaries are sound:

- Q/K/V, score calculation, softmax, weighted-value aggregation and causal masking are separate core lessons.
- Detailed sublayers, normalization and tensor shapes belong in Deepen/reference pages.
- The Python block walkthrough is Build and remains independent.
- The GPT-2 interactive explorer is optional Practice, not a prerequisite.
- The original 2017 encoder–decoder diagram is in Transformer history, not repeated as the current GPT architecture.

The short KV-cache mention is acceptable as a generation/inference distinction; detailed cache mechanics remain elsewhere.

### Validation status

The earlier #574 and #1805 audits provide historical route/browser evidence, but the current page source changed after those runs (including the 2026-12-08 dimensions-map update). They do not certify the current published rendering. The source-level review here does not claim a fresh browser pass.

### Decision

**Keep the page and its main architecture figure.** Its level is appropriate for the first computation-stage lesson. Reassess the second full generation-flow figure for redundancy with the panorama, and register or remove the unreviewed DEV Community link. Do not pull Q/K/V derivations, attention mathematics or Build implementation into this overview.

---

## 8. Queries, keys and values — `fr/queries-keys-values`

**Contract:** second lesson in the `computation` stage. Explain why self-attention projects the same block input into Q, K and V; distinguish compatibility computation (Q/K) from aggregated content (V); predict the effect of changing one projection in isolation.

### Fit and scientific content

The page is appropriately scoped to the role of the three learned projections:

- It motivates the need to use information from other positions with a pronoun-coreference example, while explicitly saying that this does not prove a particular head resolves coreference.
- It distinguishes Q (query), K (what is compared) and V (content to aggregate).
- It shows the two functional paths: Q/K determine attention weights; V supplies the vectors combined with those weights.
- It explains why three distinct learned projections are formed from the same input stream.
- It distinguishes the first block's input from later contextualized block states and qualifies the reference GPT's learned additive position embedding versus RoPE applied to Q/K after projection.
- It gives the project Pre-LN input (X=\operatorname{LN}_1(H_{in})), the equations (Q=XW_Q), (K=XW_K), (V=XW_V), and the sequence-level shapes.
- It notes that (d_k) and (d_v) need not be equal and that cross-attention has a different provenance for Q versus K/V.
- It states the useful counterfactual: changing V alone does not change attention weights, although it can change the aggregated content.
- It warns against treating attention weights as a universal semantic relevance score or as nearest-neighbour retrieval in the initial embedding space.

This meets the route outcome without duplicating the next lesson's scaled dot-product calculation, softmax normalization or weighted-sum derivation.

### Source comparison and existing synthesis

The project already has a large Q/K/V source corpus, a pedagogical coverage matrix, a four-source comparison, complementary-perspectives synthesis, a page-level claim-to-source traceability audit and a dedicated visual comparison. Reuse these records; no new ingestion is warranted.

| Source | Distinct contribution integrated or deferred | Evidence boundary |
|---|---|---|
| Nishanthan K (DEV) | Compact functional/visual walkthrough and warnings against semantic-similarity or winner-take-all readings | Author text and comment thread inspected; some image bytes/rights and linked material unresolved |
| Neha KK (Medium) | Explicit rationale for separating matching (Q/K) from payload (V), plus pronoun-coreference motivation | Visible text reconciled; figures and linked resources not fully inspected |
| Codefinity | Geometric Q/K lens, bank/river polysemy and formative-question patterns | Lesson and parent outline inspected; course and image assets not fully inspected |
| Michael Brenndoerfer | Variance derivation, numerical trace, shapes and aggregation geometry | Article text inspected; figures inventoried by teaching move, not fully inspected as original assets; code not executed |
| Sebastian Raschka (2024) | Implementation-oriented treatment of self-, multi-head, causal and cross-attention | Accessible article body inspected; bonus cross-attention material gated; code not executed |
| Zsombor Veres-Lakos (2026) | Meeting analogy from Q/K/V through context vector, output projection and residual update | Complete 12-page PDF inspected; live page, comments, links and reuse rights unresolved |
| Vaswani et al. (2017) | Primary formulation for learned projections and self-attention data flow | Focused review of relevant sections, not a complete paper audit |
| Jose Parreño Garcia (Part 4) | Complementary explanatory framing cited in the page | Visible article body reviewed; figures and code not inspected |

The source collection correctly distinguishes page-visible citations from the broader construction corpus and from primary technical evidence. Repeated tutorial explanations are pedagogical convergence, not independent experimental validation.

### Pedagogical and visual assessment

The pronoun example and the recommendation-engine analogy perform different jobs: the first motivates contextual information flow; the second separates matching from payload. The page has two project-owned figures:
1. the Q/K/V projection flow;
2. the scores → weights → output matrix sequence.

They are complementary and both have mobile variants. The current source-level visual audit and PR #1030 provide prior rendered/screenshot evidence. The outstanding manual keyboard, touch and screen-reader observations remain under #1901; no new visual framework or duplicate accessibility issue is justified.

The geometry of dot products, norm-versus-angle distinctions, gradient paths, multi-head variants and detailed numerical work are correctly deferred to the advanced Q/K/V page, the scaled-attention lesson or Build.

### Documentation drift and wording issue

The current page contains a callout titled **“Une autre intuition : un moteur de recommandation”**. Its body then says that a Transformer does not consult a “catalogue de fiches”. The current page source no longer contains the earlier index-card analogy described in the older Q/K/V complementary-perspectives dossier. The label “another intuition” and the catalogue-of-cards wording therefore refer to a removed analogy and are now locally confusing.

**Candidate refinement:** rename the callout to **“Une analogie fonctionnelle : un moteur de recommandation”** (and the EN equivalent), and rewrite the qualification so it contrasts a recommendation system's explicit catalogue with continuous learned Q/K/V vectors and a weighted sum. Update the older synthesis to describe the current analogy rather than claiming the index-card analogy remains on the page. Do not add a second analogy.

### Decision

**Keep the page and both figures.** Its scientific and pedagogical scope is appropriate, its hand-off to scaled attention is clear, and its source coverage is unusually well documented. Make only the small analogy/dossier wording reconciliation. Retain #1901 as the owner of the deferred manual accessibility observations.

---

## 9. Scaled dot-product attention — `fr/scaled-dot-product-attention`

**Contract:** third lesson in the `computation` stage. Reconstruct one attention row from Q/K compatibility scores through scaling, optional masking, row-wise softmax and weighted aggregation of V; justify the shapes and the normalization axis. The lesson should explain the mathematical operation, not derive the scale from first principles, teach causal-mask construction, or implement an optimized kernel.

### Fit against the route and page skeleton

The page fits the contract closely:

- The opening states the function of Q/K and V and explicitly bounds what softmax weights do not establish.
- The one-minute summary and pipeline stepper establish the order: scores → scaling → optional mask → softmax → aggregation.
- The symbolic contract uses (Q,K\in\mathbb{R}^{T\times d_k}), (V\in\mathbb{R}^{T\times d_v}), (S=QK^\top\), (S'=S/\sqrt{d_k}), (S''=S'+M), (A=\operatorname{softmax}(S'')), and (O=AV\).
- It explicitly identifies row (i) as query (i), column (j) as key (j), and the key axis as the normalization axis. This resolves the apparent difference with column-vector presentations without claiming that one notation is universal.
- It defines the optional additive hard mask as 0 for allowed pairs and (-\infty) for disallowed pairs, applied before softmax.
- The five expandable steps repeat the operation with the shape of each intermediate, which supports reconstruction rather than mere formula recognition.
- It distinguishes attention softmax over sequence positions from the later vocabulary softmax over output logits.
- The counterexamples correctly separate relative weights from absolute similarity, semantic relevance, causal influence and mutual information.

The mathematical sequence and dimensions are correct for the stated single-head, row-oriented convention. The page is explicit that each **non-empty** row normalizes over accessible keys; the all-masked-row edge case is delegated to the causal-masking lesson, where it belongs.

### Source comparison — existing ingested material is sufficient

The [2026-11-26 learning-page pilot](../source-syntheses/scaled-dot-product-attention-learning-page-pilot-2026-11.md) already contains the page blueprint, source contribution map, claim-to-evidence map, and current source-relation reconciliation. The [Vaswani focused review](../source-reviews/vaswani-attention-formulation-2026-11.md), the [3Blue1Brown / Transformer pedagogical comparison](../source-reviews/transformer-attention-pedagogical-comparison-2026-11.md), the [Jay Joshi review](../source-reviews/jay-joshi-transformer-mathematics-attention-2026-11.md), and the [Raschka self-attention review](../source-reviews/raschka-understanding-coding-self-attention-2024.md) provide the necessary comparison. No new ingestion is warranted.

| Source | Distinct contribution | How the lesson uses or bounds it |
|---|---|---|
| Vaswani et al. (2017), §3.2.1, Eq. (1), Fig. 2 | Primary mathematical definition (operatorname{softmax}(QK^\top/\sqrt{d_k})V); sequence of matrix product, scale, optional mask, softmax and weighted-value product | Correctly used as the formal anchor. The paper's equation does not itself write the additive mask term; Fig. 2 shows an optional mask. |
| 3Blue1Brown, *Attention in Transformers, step by step* | Staged visual explanation, geometric intuition and retrieval questions at transitions | Useful pedagogical comparator. Its column-vector convention is compatible after transposition; the page makes its own row/query and column/key convention explicit. The video itself was not independently watched in the recorded review. |
| Jay Joshi, *The Mathematics of a Transformer… Part 2* | Four-stage narrative linking Q/K/V, scaled scores, softmax, weighted values and output projection | Sequencing comparator only. The indexed text was inspected, but figures, code and promised hand-checkable numerical values were not available; the lesson correctly does not import unverified details. |
| Jay Alammar, *The Illustrated GPT-2* | Places attention within decoder-only GPT, causal masking and multi-head architecture | Architecture bridge, not the mathematical source for the operator; no third-party figure is reproduced. |
| Raschka (2024), *Understanding and Coding Self-Attention* | Implementation-oriented progression from projections through scaled scores, softmax, aggregation, multi-head and causal attention | Useful bridge to Build and the following causal-mask lesson. Code was read statically, not executed; implementation choices are not treated as the universal mathematical definition. |
| Dao et al. (2022), *FlashAttention* | IO-aware exact dense-attention algorithm, tiling and online softmax | Correctly confined to optional Deepen. It changes execution/data movement, not the mathematical attention function or allowed connectivity. |
| PyTorch SDPA API | Framework-specific operator, mask, dropout and backend-dispatch contract | Correctly confined to the optional Build/API bridge. Calling SDPA does not prove that a FlashAttention backend was selected; boolean-mask semantics are API-specific. |

The lesson is a synthesis rather than a list of tutorial summaries: it keeps the primary operator, uses pedagogical sources for sequencing and intuition, and routes framework and GPU execution details elsewhere. The three visible external references (Vaswani, Dao and PyTorch) have different evidence roles; the wider `related.pages` set is not a denominator for citations or independent corroboration.

### Pedagogy and visual assessment

**Strengths**

- The main figure distinguishes the Q/K path (weights) from the V path (content), then shows their convergence at (O=AV). Its caption explicitly separates raw scores, normalized weights and output.
- The mobile SVG changes the composition to a vertical flow and preserves the two-path explanation. A separate rendered mobile/browser inspection has not been performed in this pass.
- The five expandable steps are a good scaffold: each gives the operation and shape without burying the learner in a second full numeric derivation.
- The optional interactive intervention is unusually valuable because it separates causal dependencies:
  - changing V alone leaves the weights fixed but changes the aggregate;
  - changing K changes the scores and weights;
  - changing Q changes the row's scores and weights;
  - masking a future position removes it before normalization.
- The interaction has a static worked example and a textual explanation, so the mathematical content is not solely dependent on the control.
- The false-fallacy callout goes beyond the generic “attention is not explanation” slogan: it distinguishes the direct term (α_{ij}v_j) from its norm and from the downstream effect after output projection, residuals, normalization and MLP.

**Boundaries and minor observations**

- The page intentionally does not include a second full numerical calculation. The dedicated Practice page links to the existing AT-0 worked calculation in the broader attention exercise collection. This avoids duplication and is consistent with the pilot's blueprint.
- The variance derivation and simulation are in `attention-score-scaling`; mask construction and fully masked rows are in `causal-masking`; tensor conventions and API semantics are reference/Build material; FlashAttention is optional Deepen. These are correct boundaries, not omissions.
- The page's inline intervention is an optional lab, not a substitute for the Practice hub. Keep the dedicated exercise link visible and preserve the distinction between conceptual reconstruction and assessed calculation.
- The attention-versus-mutual-information section is mathematically careful and useful as an epistemic guardrail. It should not expand into a general information-theory lesson here.

### Documentation drift found in the existing source pilot

The learning-page pilot contains an older diversity paragraph that still says there are 16 `related.pages` associations and mentions a Karatsuba outlier. Later in the same file, the 2026-11-30 canonical reconciliation corrects the count to **17** and explains that Karatsuba was a false positive because it has no `related.pages` association to this page. The later reconciliation also records the 17 source IDs and their individual dispositions.

This is a contradiction inside the audit dossier, not a problem in the learner-facing page or current source registry. **Correct only the stale earlier counts and outlier statement** so the document's earlier summary agrees with its later verified reconciliation. Do not remove any of the 17 current source-page associations on the basis of the obsolete paragraph.

### Decision and priority

**Keep the bilingual lesson and its current visual/interactive structure.** No new page, route step, source ingestion, concept node, or core mathematical section is justified.

- **P0:** none identified at source level.
- **P1:** correct the stale 16-source / Karatsuba-outlier statements in the existing pilot dossier; the later 17-source reconciliation is the verified basis.
- **P2:** rendered FR/EN and responsive inspection, plus keyboard/touch/screen-reader checks, remain separate validation gates. Existing historical visual/a11y records are not a fresh certificate for the current published build.

**Validation boundary:** page source, bilingual text, existing source reviews, Practice/revision companions, interaction include, script reference and desktop/mobile SVG source were inspected. No fresh Quarto build, live browser rendering, accessibility test or learner pilot is claimed.

---

## 10. Causal masking — `fr/causal-masking`

**Contract:** final lesson in the `computation` stage. Read a causal-mask row, infer the accessible prefix, explain why the diagonal is allowed under shifted next-token targets, and distinguish causal attention masking from padding, document-boundary and loss masks. The route criterion also requires the learner to understand prefix invariance: changing future tokens must not change earlier states/logits at fixed parameters and positions.

### Fit against the route and page skeleton

The lesson meets the conceptual contract:

- It motivates the mask as an information constraint, not a decorative triangular matrix.
- It defines the exact rule (j\leq i), with complementary `allowed` and `blocked` boolean relations and an additive hard-mask representation.
- It places (-\infty) on forbidden scores **before** softmax, consistent with the preceding scaled-attention lesson.
- It explains why the diagonal is allowed: the input at position (i) contains (x_i), while the target is (x_{i+1}) under the common one-token shift.
- It distinguishes parallel teacher-forced training from autoregressive generation. All training positions can be computed in parallel while the mask preserves each position's prefix-only dependency.
- It separates causal attention masks, padding masks, document-boundary masks and loss/target masks. This prevents a common category error: hiding information from the network is not the same operation as excluding a target from the loss.
- It states the autoregressive factorization (P(x_1,\ldots,x_T)=\prod_t P(x_t\mid x_{<t})) and links the constraint to next-token prediction.
- It treats prefix invariance as a property of the complete computation to test, not something established merely by inspecting a triangular mask.

The scientific core is correct. The page also properly qualifies that the reference implementation's fully masked-row convention (zero weights and zero output) is not universal and that such a row is not a probability distribution. The causal triangular mask avoids this edge case by retaining the diagonal.

### Source comparison — existing evidence is sufficient

There is no standalone causal-masking synthesis file, but the relevant source contributions are already covered in the existing reviews and extraction records: [Vaswani's focused primary review](../source-reviews/vaswani-attention-formulation-2026-11.md), [Raschka's implementation review](../source-reviews/raschka-understanding-coding-self-attention-2024.md), and the [Transformer attention pedagogical comparison](../source-reviews/transformer-attention-pedagogical-comparison-2026-11.md). The corresponding source records are already associated with the bilingual causal-masking pages. No new ingestion is warranted.

| Source | Distinct contribution | Evidence boundary and use |
|---|---|---|
| Vaswani et al. (2017), *Attention Is All You Need*, decoder attention and Fig. 2 | Primary source for masking decoder attention to prevent access to future positions; optional mask shown in the attention operation | The focused review confirms the relevant sections/figure, not a full-paper re-audit. The equation for base attention omits an explicit mask term; do not attribute every implementation convention to it. |
| Sebastian Raschka (2024), *Understanding and Coding Self-Attention…* | Concrete comparison of post-softmax zeroing followed by renormalization versus replacing future scores by (-\infty) before softmax; explicitly distinguishes causal dependency from serial execution | Article body through causal attention inspected; code read statically, not executed; cross-attention bonus is gated. Its contribution is implementation pedagogy, not a new causal-mask definition. |
| 3Blue1Brown, *Attention in Transformers, step by step* | Visual sequence connecting parallel next-token predictions, causal masking and attention computation | Text adaptation and public scene source inspected; full audiovisual video not independently watched, so animation pacing and legibility are not verified. It does not formally define teacher forcing, target shifting or loss masking. |
| Jay Alammar, *The Illustrated GPT-2* | Decoder-only GPT context, causal masking, multi-head aggregation and training/inference distinction | Full article text inspected in the existing comparison; GPT-2-era details are contextual, not universal architecture rules. No figure reuse or asset rights are implied. |
| PyTorch 2.15 SDPA and MultiheadAttention documentation | API-specific polarity of boolean masks; distinction between SDPA `attn_mask` and `MultiheadAttention` masks | Correctly isolated in collapsed Further exploration. `True` means allowed for SDPA `attn_mask`, but blocked for MultiheadAttention `attn_mask`; `key_padding_mask` also uses `True` for ignored keys. This is version/API-specific, not the mathematical definition of causality. |
| LLM Lab reference implementation and tests | Executable project-specific convention: additive ((T_q,T_k)) mask; fully masked rows return zero weights/output; prefix logits are invariant under appending future tokens in the tested GPT | Source code and test definitions inspected, not executed in this audit. Tests are targeted regression evidence, not formal proof for all architectures. |

The lesson compiles the sources into a clear conceptual progression rather than reproducing their code examples. The primary paper anchors the architecture rule; Raschka contributes the most useful implementation counterexample; 3Blue1Brown and Alammar provide complementary visual/system context; PyTorch details and project tests remain explicitly versioned and implementation-specific.

### Pedagogy and visual assessment

**Strengths**

- The four-by-four lower-triangular matrix makes the (j\leq i) relation immediately inspectable, with rows labelled as queries and columns as keys.
- The mobile SVG uses a vertical composition and repeats the rule in text; the diagram is therefore not the sole carrier of the invariant.
- The running example shows a prefix and continuation together during training, then explains why the prefix's final query cannot inspect the future continuation.
- The distinction between the input token (x_i) and target (x_{i+1}) is the essential explanation for the diagonal; this is more pedagogically useful than simply asking readers to memorize a triangular matrix.
- The counterexamples address common mistakes: order alone does not enforce causality; softmax alone does not mask; zeroing after softmax without renormalization changes the distribution; causal attention is not restricted to the immediately previous token.
- The prefix-invariance statement gives a falsifiable computational criterion and links the concept to the existing contextualized-representations exercise.

**Placement and scope**

- The main lesson owns the causal information constraint, mask matrix, shifted-target explanation and distinction between mask types. These are necessary to understand the role of the mask.
- The exact boolean polarity of framework APIs, reference implementation limits and test links are collapsed under Further exploration. This is correctly outside the core conceptual path.
- Loss/target alignment and padding/loss construction are linked to the data/objective lessons rather than copied here.
- The implementation tests are described as regression checks, not formal proofs. This qualification is important and should remain.
- The page does not expand into KV caching, sliding-window attention, speculative decoding or detailed kernel dispatch; none is required by the route contract.

### Concrete editorial defect

Both language versions have a visible but empty terminal section:

- FR: `## Exercices` is followed by blank lines before `## Approfondir`.
- EN: `## Practice` is likewise empty before `## Further exploration`.

The dedicated exercise link already appears near the top of each page, so the learner can reach Practice, but the empty heading creates a dead section in the page hierarchy and weakens the finish of the lesson.

**Candidate correction:** either remove the empty terminal Practice heading in both languages (smallest change, preserving the existing early link), or move the existing link into the terminal section and remove its early duplicate. Choose one consistent bilingual pattern; do not create another exercise or duplicate content.

### Decision and priority

**Keep the lesson's conceptual and mathematical content.** The page is strongly aligned with the route, source coverage is sufficient, and its diagram/counterexamples explain a precise dependency invariant.

- **P0:** none identified at source level.
- **P1:** remove or populate the empty FR/EN Practice headings; this is a real navigation/structure defect, not a scientific gap.
- **P2:** fresh Quarto/browser inspection at desktop and mobile widths; manual keyboard, touch and screen-reader checks. Source inspection of SVGs and historical browser checks do not certify the current published rendering.

**Validation boundary:** route contract, FR/EN page source, Practice and revision pages, source reviews/extractions, desktop/mobile SVG source, project implementation and test definitions were inspected. Tests were not run; no fresh Quarto build, live browser rendering, accessibility test or learner pilot is claimed.

---

## 11. Logits — `fr/logits`

**Contract:** first lesson in the `prediction` stage. Explain how the final hidden state at a prediction position is projected into (V) real-valued scores indexed by the input vocabulary; interpret ranking and score gaps without confusing logits with probabilities, confidence or truth. Softmax, temperature and distribution interpretation belong to the next page.

### Fit against the route and page skeleton

The lesson meets this contract:

- It starts from the final Transformer state and the output projection, then introduces a small four-token vocabulary and a two-dimensional state.
- The worked example explicitly computes each output score as a row-wise dot product (z_i=w_i\cdot h), with no bias in this toy case. The four results ((\ln 6,\ln 2,0,0)) are correct.
- It defines (z\in\mathbb{R}^{V}), explains that one component corresponds to each vocabulary ID, and distinguishes the vocabulary axis from the sequence-position axis.
- It gives the batched shape ((B,T,V)), and correctly notes that autoregressive generation generally uses the current/final position's scores to choose the next token.
- It explains argmax as a ranking operation, not a probability or truth judgment.
- It establishes common-shift invariance of softmax and derives (log(p_i/p_j)=z_i-z_j), so the gap between two logits is the log-ratio of their probabilities.
- It correctly distinguishes adding a common constant (no change to softmax) from multiplying logits by a positive factor (ranking preserved, distribution concentration may change).
- It keeps the conversion to probabilities and temperature on the next page.

The worked arithmetic checks out: with (h=(1,-1)), the output rows produce ((\ln 6,\ln 2,0,0)); softmax therefore gives ((0.6,0.2,0.1,0.1)) on the four toy candidates. The page itself links to the next page for the distribution calculation rather than duplicating it.

### Source comparison — existing audits are sufficient

The canonical comparison is already in [Logits and Gradients — PyTorch documentation audit](../source-reviews/logits-gradients-pytorch-docs-2026-11-27.md). It checked the bilingual pages, cross-entropy, exercises, page metadata and official PyTorch references. The same audit also compares the page with Jay Alammar's [Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/).

| Source | Distinct contribution | Comparison and boundary |
|---|---|---|
| LLM Lab's current bilingual lesson and its toy projection | Makes the output projection and the (V)-indexed score vector inspectable with a hand-checkable example | The project example is more explicit about matrix rows, the dot product and the vocabulary dimension than the broad GPT-2 visual walkthrough. |
| PyTorch `CrossEntropyLoss` documentation | Confirms that the loss accepts unnormalized logits and incorporates the stable log-softmax/cross-entropy computation | Correctly used as an implementation/API confirmation, not as the mathematical source for the definition of a logit. The API is version-sensitive. |
| Jay Alammar, *The Illustrated GPT-2*, “Model Output” | Visualizes the final representation being multiplied by the vocabulary projection, with GPT-2's embedding/output weight tying | Useful architecture-specific comparator. The source is GPT-2-specific and simplifies some normalization/training details; the project audit correctly decided not to add another paragraph or reuse its figure. Weight tying is optional by architecture, not a universal rule. |

The lesson does not need a broader tutorial bibliography. Its mathematical example and invariance derivation are self-contained; PyTorch validates the loss-input contract, while Alammar supplies a bounded GPT-2 comparison. No new ingestion is warranted.

### Pedagogy and visual assessment

**Strengths**

- The pipeline stepper makes the transition Transformer state → vocabulary projection → logits → probabilities visible without teaching the next page prematurely.
- The four-candidate table gives the reader a concrete operation before the abstract (V)-dimensional definition.
- The common-shift figure has desktop and mobile SVG variants. It compares (z=(2,1)) with (z'=(102,101)), keeps the gap equal to one, and reports the same softmax probabilities (73.1%, 26.9%). The visual directly supports the key invariant rather than decorating the page.
- The page distinguishes three levels that are often conflated: raw score, relative ranking and normalized probability.
- The link to the contextualized-representations exercise connects the vocabulary axis to the sequence-position axis; the dedicated Practice page separately checks vocabulary size, argmax and common-shift invariance.
- The supplementary section places cross-entropy and weight tying in the broader LLM context without turning them into prerequisites for the core lesson.

### Minor redundancy and boundary observations

1. **Repeated batch shape:** the ((B,T,V)) shape is introduced at the end of “Definition and dimensions” and then repeated in the following paragraph, which adds the important input-vocabulary compatibility constraint. These two paragraphs could be combined without losing information. This is a small editorial cleanup, not a correctness defect.
2. **Toy token labels:** the French and English examples use readable words (“Vous”, “Je”, etc.; “They”, “Aqueducts”, etc.) for four illustrative vocabulary entries. The page explicitly calls this a toy vocabulary, so this is not a false claim that production vocabularies contain whole words only. Keep the toy qualifier.
3. **Weight tying:** correctly appears only in the collapsed supplementary LLM section and is explicitly architecture-dependent. Do not move it into the core contract or imply every GPT ties input and output weights.
4. **No need to add the Alammar figure:** the project table and common-shift figure already provide the specific learning evidence required; reproducing a GPT-2 diagram would add redundancy and unresolved asset-rights questions.

### Decision and priority

**Keep the page and its current worked example/figure.** Its level is appropriate as the bridge between causal computation and output probabilities. The source comparison supports the existing synthesis; no additional source, graph node or core section is justified.

- **P0:** none identified.
- **P1:** none identified.
- **P2:** combine the two adjacent ((B,T,V)) explanations at the next page edit; this is optional polish.
- **Validation:** the prior 2026-11-27 audit is source-level historical evidence. This pass inspected current FR/EN source and SVG text, but did not run Quarto, inspect live browser rendering, or repeat accessibility/learner checks.

---

## 12. Output probabilities — `fr/probabilites`

**Contract:** second lesson in the `prediction` stage. Transform vocabulary logits into a conditional next-token distribution; explain normalization and prefix dependence; distinguish normalization, calibration and factual truth; show how a distribution relates to token selection without teaching the full decoding policy.

### Fit against the route and page skeleton

The lesson meets this contract:

- It starts from the same four-token running example as the logits lesson and applies softmax to ((\ln 6,\ln 2,0,0)), obtaining ((0.6,0.2,0.1,0.1)). The arithmetic is correct and the continuity between the two pages is strong.
- It states the categorical softmax formula and the two mathematical guarantees for finite logits: positive components and a sum of one.
- It explains that the distribution is conditional on the prefix, (p_\theta(x_t\mid x_{<t})), and that the same token can have different probabilities in different contexts.
- It correctly states that sequence likelihood combines token-level conditional probabilities, and delegates products/log-likelihood to the likelihood page.
- It makes the tokenizer boundary explicit: probabilities are assigned to tokenized units, not directly to words or semantic propositions.
- It separates normalization (algebraic), calibration (empirical frequency agreement on a relevant population) and factual truth (relation to evidence/world).
- The counterexample with logits ((10,2,1)) versus ((10,9.9,9.8)) demonstrates that the same maximum logit does not imply the same distribution or concentration. The reported values (>99% and about 36.7%) are correct.
- It distinguishes the base predictive distribution from the subsequent selection policy. Temperature acts on logits before softmax; top-k/top-p filtering and renormalization are optional implementation/policy steps; argmax or sampling produces a selected token.
- It distinguishes greedy per-position argmax from global best-sequence search and links generation, likelihood scoring and training loss as separate uses of the same distribution/logits.

The lesson is scientifically sound at its intended level. It does not claim that a normalized distribution is calibrated, that the top token is true, or that a probability is a direct confidence score for a full natural-language answer.

### Source comparison — evidence and traceability

The preceding [Logits/Gradients source audit](../source-reviews/logits-gradients-pytorch-docs-2026-11-27.md) supplies the direct connection to the output logits and confirms the PyTorch cross-entropy input contract. The current page also links official PyTorch [Softmax](https://docs.pytorch.org/docs/stable/generated/torch.nn.Softmax.html) and [Numerical accuracy](https://docs.pytorch.org/docs/stable/notes/numerical_accuracy.html) references.

| Source | Distinct contribution | Comparison and boundary |
|---|---|---|
| The preceding LLM Lab Logits lesson | Supplies the exact four logits and the score-vs-probability distinction | The shared example creates a continuous path: projection → logits → categorical distribution. This is the strongest direct pedagogical dependency. |
| PyTorch `torch.nn.Softmax` documentation | Defines the softmax transformation and the selected normalization dimension; points to LogSoftmax for better numerical properties with NLLLoss | Useful API corroboration for the formula and axis contract, not the primary mathematical origin of softmax. The current source link is stable but the documentation is a living API page. |
| PyTorch Numerical Accuracy documentation | Explains finite-precision limitations, non-associativity, backend differences and overflow/non-finite risks | Supports the need for numerical care generally. It does not, by itself, specify a complete stable softmax algorithm; keep the claim modest and pair it with the Softmax/LogSoftmax API note. |
| PyTorch CrossEntropyLoss documentation (registered and reviewed for the preceding Logits lesson) | Confirms that training loss can consume unnormalized logits without an explicit user-side softmax | This belongs to the training/loss boundary. The current page correctly links Cross-entropy rather than expanding into its derivation. |
| LLM Lab's generation, likelihood, loss and decoding pages | Define downstream uses of the conditional distribution | These are internal canonical destinations, not independent external evidence. Their separation prevents the probabilities page from absorbing generation policy, sequence scoring or training objectives. |

The five `related.pages` source associations found in `data/sources.yml` (Cameron Wolfe, 3Blue1Brown Chapter 5, Karthik Shashidhar, Deliriumm and David Chen) are broad discovery/context associations, not a vetted five-source evidence set for the softmax formula or calibration claims. Do not count them as sources used by this page without source-specific claim mapping.

**Traceability gap:** the two official PyTorch references linked under “Références” — `torch.nn.Softmax` and “Numerical accuracy” — do not currently have corresponding canonical records in `data/sources.yml`. This does not invalidate the mathematical lesson, but it weakens source provenance. Either register the two bounded documentation sources with version/access metadata and the claims they support, or explicitly classify them as untracked convenience links and remove the “References” implication. No need to ingest additional general tutorials.

### Pedagogy and visual assessment

**Strengths**

- The four-row numerical table is a direct continuation of the preceding logits example; it makes exponentiation and normalization transparent.
- The sequence “conditional distribution → calibration/truth → token selection” is well ordered. It prevents the learner from confusing the mathematical distribution with a decoding decision or factual guarantee.
- The calibration counterexample is stronger than a slogan: two models share the same top logit but produce markedly different probability concentration because the remaining logits differ.
- The HTML flow list shows the boundary from logits through optional temperature/filtering to selection and reinjection. Its accompanying text clarifies that these operations are not all part of the base softmax.
- The two-candidate supplementary example is mathematically correct and illustrates why a 3:1 probability ratio is not a 3:1 truth ratio.
- The Practice hub owns the hand calculation and the distinction between conditional and marginal frequency; the revision page summarizes normalization, common-shift invariance, temperature and calibration without replacing the lesson.

**Visual opportunity and restraint**

The page is primarily text/table/flow based and does not embed a dedicated probability diagram. This is not a demonstrated defect: the four-token table carries the core numerical transformation, while the flow list explains the later selection boundary. The repository has other probability/decoding and softmax-axis visuals, but they serve different questions and should not be inserted merely to increase image count. A new diagram is justified only if rendered review shows that learners cannot distinguish the base distribution from optional decoding transformations.

### Boundaries and minor observations

- Temperature and top-k/top-p appear only as a short orientation; the detailed policies and trade-offs remain in `decoding-strategies`. This is the correct boundary.
- Sequence products/log-likelihood remain in `vraisemblance` / `likelihood`; loss and cross-entropy remain in their own pages. This avoids turning a core probability lesson into a training chapter.
- Calibration is introduced conceptually, not as a full evaluation protocol. Detailed calibration metrics, reliability diagrams, subgroup analysis and post-hoc calibration methods are not required by the route contract.
- The phrase “positive probabilities” is mathematically correct for finite logits in exact arithmetic. In finite precision, very small values may underflow; the page's numerical-accuracy caveat is appropriate, but should not imply that every backend produces strictly positive representable values in all cases.

### Decision and priority

**Keep the page and its current numerical example/flow.** Its conceptual scope is appropriate, its continuity with Logits is strong, and no new visual or tutorial source is required.

- **P0:** none identified.
- **P1:** close the source-provenance gap for the two PyTorch references, either by registering them or by clarifying their status.
- **P2:** rendered FR/EN and responsive inspection; no new visual is recommended before that review.
- **Validation:** current FR/EN source, exercise/revision pages, visual assets, relevant source audit and official PyTorch references were inspected. No fresh Quarto render, live browser, accessibility test or learner pilot is claimed.

---

## 13. Predictive entropy — `fr/entropy`

**Contract:** final page in the `prediction` stage. Given a fixed prefix and its conditional next-token distribution, interpret the entropy of the whole distribution before observing a target; distinguish it from the surprisal/NLL of one observed token. Do not turn this lesson into a general information-theory chapter, a derivation of entropy rate, a cross-entropy lesson, or a predictive-coding implementation lesson.

### Fit against the route and page skeleton

The page is strongly aligned with the route objective in `data/guided-route.yml`: “interpret its entropy before any token selection or observed target.” Its outcome is to distinguish distribution uncertainty from one token's surprisal.

- It begins with the already established four-candidate next-token distribution and asks how to summarize all candidate probabilities.
- It defines (H_t=-\sum_{v\in\mathcal V}p_\theta(v\mid x_{<t})\log p_\theta(v\mid x_{<t})), with natural logarithms and the convention (0\log0=0).
- It gives the correct finite-vocabulary bounds (0\leq H(p)\leq\log V) nats, and states the assumptions: normalized discrete distribution and finite vocabulary.
- It explains context/model/tokenizer/temperature dependence without presenting entropy as an intrinsic property of a text string independent of its predictive distribution.
- The worked example is arithmetically correct: (p=(0.6,0.2,0.1,0.1)) gives (H(p)\approx1.0889) nats; the four-outcome maximum is (ln4\approx1.3863) nats; the ratio is about 78.6%, rounded to 79%.
- The identity (H(p)=\mathbb E_{X\sim p}[-\ln p(X)]) makes the expected-surprisal interpretation explicit.
- It contrasts entropy with the surprisal of an observed target. The (p=(0.99,0.01)) example is correct: entropy is about 0.056 nats, while observing the second outcome yields about 4.605 nats of surprisal and observing the first about 0.010 nats.
- It correctly connects one-hot target cross-entropy at a position with token NLL, and delegates sequence factorization, likelihood and perplexity to the canonical likelihood page.
- It introduces temperature only to show that the predictive distribution and its entropy change while logit ordering/argmax remain unchanged for (	au>0). Calibration is explicitly not inferred from entropy.
- The final section correctly blocks common misreadings: low entropy does not guarantee correctness; high entropy does not imply falsehood; normalized probabilities do not guarantee calibration; perplexity and cross-entropy have separate canonical lessons.

The page keeps the important distinction between **entropy at a fixed context** and an **entropy rate averaged over a stochastic source/process**. The latter is relevant to Shannon's source-coding theory but is not the quantity this route step needs. The current notation (H_t) and fixed-prefix framing are appropriate; do not expand the core page into entropy-rate theory.

### Source comparison — existing material is sufficient

The current source chain is already unusually well developed. No new source ingestion is warranted.

| Source | Distinct contribution | Evidence boundary and use |
|---|---|---|
| Shannon (1948), *A Mathematical Theory of Communication* | Primary foundation for discrete-source entropy, conditional entropy and the noiseless-channel coding bound | The existing primary-source review inspects Part I §§6–9, including finite-state conditional entropy and Theorem 9. It supports the theory and coding limit, not a modern neural LM's exact finite-file byte count or all details of a fixed-prefix predictive distribution. |
| Cover & Thomas, *Elements of Information Theory* | Standard textbook treatment of entropy and coding | It is linked in the learner-facing references but no corresponding canonical source record or focused project review was found in `data/sources.yml`. Either register this specific edition/reference with bibliographic metadata, or remove the link if it is not intended as a tracked source. Do not treat the bare link as a completed source audit. |
| 3Blue1Brown, *Reinventing Entropy* (2026) | Alternative discovery sequence: prefix codes → ideal code length/surprisal → expected surprisal/entropy → conditional language prediction and compression | The existing synthesis and extraction map the transcript and its claims. The original video was not independently watched frame-by-frame; no video frames, animation or transcript are reused. The page uses it as complementary intuition, not as the sole evidence for the formula. |
| Shannon / Rissanen–Langdon / Witten–Neal–Cleary primary coding chain | Distinguishes source entropy limits, arithmetic-coding constructions, model agreement, finite precision and termination | The existing `predictive-coding-primary-sources` review is a strong Deepen/compression reference. Rissanen–Langdon and Witten et al. are not needed as direct evidence for the core next-token entropy definition. |
| Existing compression essays and syntheses (Karthik Shashidhar, Wayland Zhang, Sourav Mukherjee, David Chen and others) | Interpretations and applications of predictive compression, intelligence and inference efficiency | These are heterogeneous secondary perspectives with individually recorded limitations. They are not interchangeable with Shannon's theorem and should not be presented as a consensus or counted as corroborating primary sources for the definition. |

There are **13 source records** whose `related.pages` metadata includes the bilingual entropy pages. This is a discovery/association set, not a 13-source evidence corpus: several records concern broad compression/intelligence narratives, and the learner-facing reference list is much narrower. Keep the existing source reviews and claim boundaries; do not ingest or cite all 13 merely to make the count look comprehensive.

### Pedagogy and visual assessment

**Strengths**

- The progression is well ordered: distribution → entropy formula → numerical calculation → expected surprisal → observed-token surprisal → sequence NLL link → temperature → epistemic limits.
- The diagram compares a point mass, the illustrative distribution and a uniform distribution over four outcomes. It supports both bounds and the monotonic intuition that greater spread means greater entropy in this controlled comparison.
- The flow stepper differentiates entropy, observed surprisal and cross-entropy without expanding the latter into a second lesson.
- The page's explicit statement that entropy is not the probability of the entire future response is an important correction to a common misreading.
- The Practice hub and revision page are linked; the main page does not duplicate their calculations or memory checks.
- The 3Blue1Brown source synthesis recommends its coding-first discovery sequence as a complementary approach, but does not justify replacing the current concise LLM-specific route lesson with a long coding-theory narrative.

**Concrete figure/page inconsistency — desktop and mobile**

The candidate-token labels in the entropy figure do not consistently match the worked example in the page:

- FR page table: `Vous, Je, Moi, Oui`; FR desktop and mobile figure: `Être, Vous, Oui, Non`.
- EN page table: `They, Aqueducts, Nothing, Well`; EN desktop figure matches these labels, but EN mobile figure uses `Be, You, Yes, No`.

The probability values and entropy calculations are consistent; the defect is the identity of the candidate tokens represented by the bars. This makes the responsive visual tell a different example from the text, and it is not merely a translation preference.

**Correction:** align all four desktop/mobile SVG variants with their respective language's table, including the SVG `title`/`desc` and accessible text. Do not change the probability values or recalculate the entropies. This is a bounded visual-content repair and does not require a new figure.

### Placement and scope

- Predictive entropy at a fixed prefix belongs in this core route step.
- Entropy rate, source coding theorems, prefix-free codes, arithmetic coding and finite-precision coder construction belong in the existing compression revision/Deepen material.
- Cross-entropy and KL divergence belong in `cross-entropy`; the current flow stepper and link are sufficient.
- Sequence probability, summed NLL and perplexity belong in `vraisemblance`; the page's short connection is sufficient.
- Temperature is a short bridge to decoding strategies, not an invitation to add top-k/top-p or a decoding-policy survey.
- Calibration is a conceptual caveat here; detailed calibration metrics and evaluation procedures belong elsewhere.

### Decision and priority

**Keep the bilingual lesson, formula, examples and overall structure.** No new core section, new figure, new exercise or new ingestion is justified.

- **P0:** none identified in the mathematical content.
- **P1:** correct the mismatched candidate labels in all four desktop/mobile SVG variants; register the linked Cover & Thomas textbook reference or remove/reclassify it.
- **P2:** fresh FR/EN Quarto/browser inspection at desktop and mobile widths, plus accessibility review of the responsive figure and flow stepper. SVG source inspection is not a rendering test.
- **Validation boundary:** current FR/EN page source, route contract, Practice/revision pages, desktop/mobile SVG source, source registry, Shannon extraction, predictive-coding primary-source review and Reinventing Entropy synthesis were inspected. No Quarto build, live browser rendering, accessibility test or learner pilot is claimed.

---

## 14. Autoregressive generation — fr/generation

**Contract:** the inference stage revisits the conditional next-token distribution and turns it into a continuation. The learner must distinguish prompt prefill from incremental decode, separate the model's forward computation from the decoding policy, feed the selected token back into context, and identify stopping criteria while keeping parameters fixed.

### Fit against the route and page skeleton

The lesson aligns closely with data/guided-route.yml: “select a token with a decoding policy, feed it back into the context, and stop generation without updating parameters.” It explicitly makes the distinction between forward pass (context → distribution), decoding (selection) and generation (the full loop, including stopping).

- The three-turn worked trace is consistent with the earlier prediction example and clearly labels its probabilities as fictitious. It demonstrates that a different first choice changes the next context and therefore can change later distributions.
- The four actions — predict, select, feed back, continue/stop — form a compact and reconstructible loop.
- The stop condition is correctly treated as an explicit EOS token, maximum length or application rule, not as evidence that the model has “finished thinking”.
- The notation \(c_t=(x_1,\ldots,x_{t-1})\), \(p_\theta(\cdot\mid c_t)=\operatorname{softmax}(z_t)\), \(x_t=\operatorname{Dec}(p_\theta)\), \(c_{t+1}=c_t\Vert x_t\) is coherent with the route contract. The page explicitly says \(x_i\) denotes a token, not its integer ID, which avoids a common notational ambiguity.
- Greedy selection and sampling are correctly distinguished. The page does not claim that greedy decoding maximizes the probability of the entire generated sequence.
- The temperature table is consistent with the illustrative distribution \((0.6,0.2,0.1,0.1)\): approximately \((0.86,0.10,0.02,0.02)\) at \(\tau=0.5\), and \((0.42,0.24,0.17,0.17)\) at \(\tau=2\). For positive temperature, ordering and argmax remain unchanged.
- The prefill explanation correctly states that the known prompt positions can be processed together under a causal mask and that the last prompt position supplies the first generated-token distribution. Incremental decode then processes newly selected tokens one at a time.
- The KV cache is correctly presented as optional reuse of previously computed keys and values, not a correctness requirement or parameter update. The reference project program is explicitly identified as not using a KV cache.
- The page distinguishes prefill from teacher forcing, and generation from observed-target scoring. These distinctions are essential because all three can process known tokens but use them for different purposes.
- It repeatedly reinforces that parameters stay fixed during inference, while context grows. It does not conflate generation with training or persistent memory.

### Source comparison — reuse existing reviews

The existing generation/scoring/training contribution audit already contains the page-specific comparison and should remain the canonical synthesis. No new ingestion is required.

| Source | Distinct contribution | Evidence boundary and use |
|---|---|---|
| Cameron R. Wolfe, *Language Model Training and Inference: From Concept to Code* | Full teaching route from tokenization and decoder-only model to pretraining, autoregressive inference, sampling and NanoGPT implementation | Full article body inspected. It supports the core prediction → append → repeat mechanism and the shared next-token objective across training/inference. It does not develop prefill, KV cache or explicit teacher-forcing terminology; do not cite it as evidence for those details. |
| Jay Alammar, *The Illustrated GPT-2* | Visual GPT-2 architecture and generation context | Architecture-specific visual comparator. It is useful for locating the output head and autoregressive loop, not a universal specification for all LLMs. |
| Brij Pandey, inference-path diagram (2026) | Compact view of tokenization, prefill, decoder computation, incremental decode, KV cache, token selection, speculative decoding, TTFT and ITL | Existing review inspected the visible post and supplied diagram. It is a secondary orientation aid, not a benchmark or serving specification. The lesson links it in English but not in French; decide whether to add the corresponding FR link or explicitly record the language-specific omission. |
| Hugging Face LLM Course | Pipeline-to-components and optimized deployment tutorials | The lesson links these as implementation resources, correctly outside the core conceptual argument. The course is already catalogued; do not re-ingest it. |
| Nishanthan K, DEV Community introduction | Introductory overview of temperature and sampling | The lesson links it directly in both languages, but no matching canonical source record was found in data/sources.yml. It is supplementary and not needed to support the core mechanism; either catalogue it with bounded review metadata or remove the link. |
| Existing LLM Lab causal-mask, Q/K/V, probability, decoding-strategy and generation-code pages | Canonical internal dependencies for masking, attention state, predictive distribution, selection policy and implementation | These are internal handoffs, not independent sources. The generation lesson should not duplicate their derivations or code. |

There are **12 source records** whose related.pages metadata includes the bilingual generation pages. This is a mixed discovery set: some support architecture or inference efficiency rather than the core loop. Do not treat all 12 as sources directly used by the lesson. The current visible source links and their provenance should be distinguished from these broader associations.

### Pedagogy and visual assessment

**Strengths**

- The worked three-turn trace is the central teaching asset: it makes the feedback loop tangible and shows how an early choice changes later context.
- The mathematical notation compresses the loop without introducing unnecessary internals.
- The selection section distinguishes greedy and sampling, then temperature, before briefly naming top-k/top-p, beam search and contrastive decoding. The detailed policy comparison is correctly delegated to decoding-strategies.
- The prefill/decode diagram has desktop and mobile variants in both languages. Its textual labels cover prompt processing, causal masking, first distribution, incremental token selection, stopping, KV reuse and fixed parameters.
- The optional inference-optimization callout is collapsed and excluded from reading-time estimation. It contains TTFT/ITL/TPOT, continuous batching, prefix caching, chunked prefill and speculative decoding; these are not prerequisites for the route objective and should remain optional.
- The section “What generation does not do” reinforces four important boundaries: no parameter update, no autonomous memory beyond supplied context, no guarantee of answer quality, and no validation of the result.
- Practice owns the loop and selection exercises; the implementation tour owns code details. The main page does not need another interactive simulation or a new diagram.

**Scope and editorial observations**

- The optional latency/serving material is extensive, but it is collapsed and explicitly marked as optional. It should not be moved into the core reading path. If it grows further, move the detailed serving material to an existing Deepen/Build destination rather than adding more collapsed subsections.
- The final “generation does not validate its result” section includes a business-SQL example. It is a concrete reminder that fluent or executable output is not necessarily correct, but it is more domain-specific than the rest of the lesson. Keep only if the intended audience hook is deliberate; otherwise replace with a domain-neutral verification example rather than expanding it.
- FR and EN use different localized running examples (scribe prompt vs Roman question); this is consistent with the earlier pages and does not change the underlying probabilities or concepts.
- The Brij Pandey external diagram is linked only in EN although its source record relates to both FR and EN pages. Add a French-language link label in the FR supplementary section if bilingual source-link parity is desired.
- The Nishanthan K DEV.to reference is present in both languages but is not registered in the source catalogue. Since it is supplementary rather than foundational, do not create an elaborate source review unless the link is retained as a meaningful learning resource.

### Decision and priority

**Keep the core bilingual lesson and its existing figure.** The generation loop, notation, prefill/decode distinction, fixed-parameter invariant and handoffs to scoring/training are coherent. No new concept, route step, exercise or core visual is justified.

- **P0:** none identified in the core computation.
- **P1:** decide the bilingual Brij link parity and catalogue/remove the unregistered Nishanthan K reference.
- **P2:** consider whether the business-SQL verification example is too domain-specific; keep the serving/latency material collapsed and optional.
- **Validation boundary:** current FR/EN source, route contract, relevant source reviews/synthesis, source-catalogue associations and four SVG source variants were inspected. No Quarto build, live browser rendering, performance benchmark, accessibility test or learner pilot is claimed.

---

## 15. In-context learning — fr/in-context-learning

**Contract:** first page in the context-use stage. Explain how instructions and demonstrations can change a model's response at fixed parameters; distinguish zero-shot, one-shot and few-shot settings; then separate the model-side phenomenon (ICL) from the application-side selection and organization of context (context engineering).

### Fit against the route and page skeleton

The lesson matches the route contract: compare two contexts \(c\) and \(c'\) at fixed \(\theta\), and explain how examples supplied in the prompt can change the prediction without updating the model parameters.

- The opening defines ICL as adaptation conditioned on instructions, examples or patterns in the prompt, explicitly during inference and at fixed weights.
- The page acknowledges that the literature uses a narrower demonstrations-focused definition and a broader instruction-conditioned definition. It states the operational choice made by this learning path rather than silently presenting one definition as universal.
- Zero-shot, one-shot and few-shot are distinguished by the number of solved demonstrations. The classification example is a simple, relevant illustration.
- The section on what the model does with examples correctly places them in the active input sequence: attention and other network operations condition later representations and predictions on the examples; the weights do not thereby change.
- The comparison table separates pretraining, fine-tuning, ICL and RAG by where the adaptation information is supplied and whether parameters change. Its RAG qualification (“not through retrieval itself”) is appropriately narrow.
- The Mermaid diagram makes the context path (prompt + retrieved documents + fixed model parameters) visibly distinct from the fine-tuning path (training examples → loss/optimization → updated parameters).
- The page does not claim that ICL is an explicit optimizer, a gradient update or a durable change to model weights. It also distinguishes ICL from context engineering, which is the application/system work of selecting and arranging what reaches the model.
- The limits section names example quality, number/order, instruction wording, context length/position, similarity and generalization. It avoids presenting few-shot success as proof of robust rule learning or human-like understanding.

### Evidence comparison — six canonical sources, no new ingestion

The [2026-11-27 ICL bibliography reconciliation](../source-reviews/icl-bibliography-reconciliation-2026-11-27.md) already verifies six canonical notices and preserves the distinction between bibliographic presence, source inspection and pedagogical integration. Four atomic extractions and the claim-level review of Min/Yoo, Olsson and Xie are already in the repository. No new ingestion is warranted.

| Source | Distinct contribution | Evidence boundary and use |
|---|---|---|
| Brown et al. (2020), *Language Models are Few-Shot Learners* | Original GPT-3 few-shot framing and demonstration of task adaptation without gradient updates | Bibliographic identity and publication record are verified. The source remains deferred beyond its reference role; do not imply that this page's specific mechanistic claims are established by Brown et al. |
| Min et al. (2022), *Rethinking the Role of Demonstrations* | Decomposes demonstrations into input distribution, label space, input-label mapping and pair format; tests ablations on classification and multiple-choice tasks | The focused paper/figure review and extraction support the four-part table. The random-label result is an aggregate tendency under evaluated settings, not a universal rule; the paper does not test open-ended generation. |
| Yoo et al. (2022), *Ground-Truth Labels Matter* | Re-examines label correctness with different inference methods, metrics and task subsets; defines label-correctness sensitivity and GLER | The focused review shows that correct mappings matter in some configurations and that the measured effect depends on protocol, model, task and prompt. The page correctly avoids treating Yoo as a controlled replication of Min under identical conditions. |
| Olsson et al. (2022), *In-context Learning and Induction Heads* | Mechanistic hypothesis for a copy/induction circuit in some Transformers | The page correctly distinguishes stronger causal evidence in small attention-only models from indirect/correlational evidence for large models with MLPs. Induction heads are not presented as a universal explanation of ICL. |
| Xie et al. (2022), *An Explanation of In-context Learning as Implicit Bayesian Inference* | Formal latent-concept / mixture-of-HMM account in which prompt examples inform a posterior predictive distribution | The collapsed callout states the mixture-of-HMM, delimiter and distinguishability assumptions and bounds the result to the formal framework and synthetic GINC experiments. It does not claim universal Bayesian inference in natural-corpus LLMs. |
| Xiang et al. (2024), *Addressing Order Sensitivity…* | Additional study of demonstration-order sensitivity | Correctly placed under Further reading. The bibliography review says its full protocol must be studied before generalizing its reported differences between causal and prefix-LM models. |

The catalogue associates six source records with both language pages. Their integration statuses are not identical: Brown remains a bibliographic reference; Xiang is optional further reading; Min, Yoo, Olsson and Xie are partially integrated after targeted review. The page's main claims are directly supported by the latter four, with the appropriate task and mechanism boundaries.

### Pedagogy and placement

**Strengths**

- The page moves from observable prompting behavior to the no-weight-update distinction, then to the components of a demonstration and the limits of generalization.
- The four-component demonstration table is the most distinctive teaching contribution: it prevents the simplistic assumption that a demonstration communicates only a correct input-output mapping.
- The Min/Yoo juxtaposition is scientifically careful. It preserves the protocol differences and avoids the two misleading slogans “correct labels do not matter” and “correct labels are always essential”.
- The induction-head and Bayesian explanations are collapsed, excluded from reading-time estimation and explicitly marked as hypotheses/frameworks. They deepen the page without being presented as prerequisites.
- The experimental checklist gives a useful route from conceptual understanding to controlled tests: order, relevance, novel examples, length/position, phrasings and sampling seeds.
- Practice owns transfer questions; the revision page summarizes the fixed-parameter invariant; context engineering is the next page and receives a clear handoff.

**Boundaries**

- Mechanistic circuits and causal ablations belong in the optional Deepen callout, not in the core definition of ICL.
- The Bayesian account is a conditional theoretical explanation, not a canonical description of all LLM internals.
- The details of retrieval pipelines, context assembly, ranking, truncation and memory belong in context engineering/RAG pages. Here RAG is used only to clarify that retrieved information enters the prompt without retrieval itself updating weights.
- No new canonical concept, page, figure or exercise is required. The Mermaid comparison diagram is sufficient for the central context-versus-parameter distinction.

### Decision and priority

**Keep both bilingual lessons and their current structure.** The page is evidence-aware, conceptually bounded and well aligned with the route. No substantive rewrite is justified.

- **P0:** none identified.
- **P1:** none identified.
- **P2:** fresh FR/EN rendering and responsive inspection of the Mermaid diagram and collapsed callouts; verify that the lengthy optional material remains visually secondary.
- **Validation boundary:** current FR/EN page source, Practice and revision pages, route contract, six source records, bibliography reconciliation and Min/Yoo/Olsson/Xie extractions were inspected. No Quarto build, live browser rendering, accessibility test or learner pilot is claimed.

---


## 16. Context engineering — fr/context-engineering

**Contract:** stage context-use, after in-context learning and before scoring. The page explains how an application selects, organizes and transmits information to a model; it does not add a new Transformer computation.

**Scientific fit:** the page distinguishes (1) information available to the surrounding system, (2) information selected and assembled, and (3) the actual token sequence transmitted to the model. It also distinguishes this system-level context from the causal prefix available at each prediction position. ICL, RAG, memory, tool use and fine-tuning are not treated as interchangeable mechanisms. The software-repository example makes selection and provenance concrete.

**Sources and limits:** Anthropic's 2025 engineering article supports context curation and iterative assembly as an industrial practice, not a universal standard. Liu et al.'s *Lost in the Middle* supports position sensitivity in the tested long-context retrieval settings; it is not a universal law for all tasks or models. OWASP's prompt-injection guidance supports the security discussion but is evolving practice guidance, not a single experimental result. These three references appear in the page bibliography but were not found in the canonical source/resource registries at the inspected snapshot; this is a P2 provenance gap, not a reason to ingest them again without a bounded review.

**Decision:** keep the bilingual pages without substantive rewrite. The context/system boundary, the three context levels and the security limitations are useful. No new concept, route step or Transformer operation is justified. The source-level figure was reviewed, but published browser, responsive and accessibility checks remain open.

## 17. Likelihood — fr/vraisemblance

**Contract:** stage scoring. The page scores a continuation already observed under a fixed model and reference prefix. It must remain distinct from generation, training and the predictive entropy of the full next-token distribution.

**Scientific fit:** the chain-rule factorization, product-to-log-sum transition, distinction between total and mean token cost, and perplexity definition are consistent. The page correctly states that the product of conditional probabilities does not imply token independence. It qualifies perplexity comparisons by corpus, tokenizer, evaluated positions, normalization and reduction convention. The transition from predictive entropy to observed-target likelihood, then to cross-entropy at one position, is explicit.

**Source and boundary:** the earlier PR #604 clarification of reference-prefix scoring, teacher forcing and fixed parameters is reused; do not reopen it without a concrete defect. Goodfellow et al. is listed as further reading, but its full text was not re-audited in this tranche. FR/EN structure and mathematical claims align; localized continuation examples are not contradictions.

**Known defects:** the English bits-based perplexity expression contains double-escaped LaTeX for the bar/ell notation; it is recorded under #1732 and must not be edited before that issue's Phase 1 gate is lifted. The English mobile likelihood SVG also used French decimal commas in its visible product formula; the one-line correction is proposed in [PR #2154](https://github.com/JM-Brun/llm-lab/pull/2154). The desktop and accessible description already used decimal points. Neither issue has been browser-render validated.

**Decision:** keep the lesson and its current position. No new section or page is needed. Browser rendering and the LaTeX output remain unverified.

## 18. Cross-entropy — fr/cross-entropy

**Contract:** stage scoring. The page turns a known target and predicted distribution into a local penalty, then hands aggregation to Loss. For target distribution q and prediction p, the core expression is H(q,p) = -sum_i q_i log p_i; the one-hot case is the observed-token NLL.

**Scientific fit:** the distinction from predictive entropy H(p), the one-hot special case, the derivative with respect to logits, the chosen-token/observed-target distinction, the alignment of logits and targets, and the separation between causal visibility and loss masking are correct. Perplexity remains owned by Likelihood. The gradient formula is scoped to an unweighted one-hot target at one position.

**Source comparison:** the PyTorch CrossEntropyLoss API review is bounded to logits, target forms, shapes, ignore_index and reductions; no runtime behavior was independently executed. The 3Blue1Brown Part 2 source, extraction and synthesis already exist. Its codebook mismatch, P/Q versus q/p notation, log-loss justification and soft-target/distillation material are integrated in language-modeling-math (Deepen), not duplicated in Understand. Shannon's coding-theory contribution is not treated as a specification for neural training. Cover & Thomas and the standalone PyTorch LogSoftmax API are linked in the page but were not found in sources.yml/resources.yml at the inspected snapshot.

**Editorial boundary:** the code-length subsection is more detailed than the core target-penalty lesson and partly overlaps the Deepen synthesis. Preserve its useful information, but consider reducing it to a short bridge and a link to the deeper derivation; keep the Practice exercise and its anchor. Collapsed NumPy/PyTorch details remain optional and must not become prerequisites for Understand.

**Known defects:** double-escaped LaTeX commands occur in the code-length block in both language pages and in the matching bilingual exercise. These are source-level findings recorded under #1732. No correction is made before the Foundations gate. The desktop/mobile figure assets were inspected statically and their separate probability/loss scales are correctly explained; no browser rendering is claimed.

**Decision:** keep the core lesson and route. No new concept or page is required. Resolve the LaTeX and source-provenance gaps through their existing owners.

## 19. Loss — fr/loss

**Contract:** stage training. Aggregate per-position penalties over valid targets and explain the reduction that produces the scalar objective. The page correctly separates predictive distribution, local penalty, aggregate loss, gradient and optimizer update.

**Scientific fit:** the mean over valid positions excludes ignored targets from both numerator and denominator. The illustrative token losses (0.511, 0.693 and 0.223 nats) sum to 1.427 and average to 0.476 nats/token. The page distinguishes token mean from sequence/batch aggregation and qualifies weighted-mean conventions. The difference between causal visibility and loss inclusion is explicit: a token may be ignored as a target yet remain visible as an input and influence later valid positions. Teacher forcing is explained as conditioning on reference tokens, not as the loss or optimizer itself; this complements Likelihood rather than duplicating it.

**Sources and ownership:** the PyTorch CrossEntropyLoss source scan already covered ignore_index and reduction semantics, but its related.pages metadata omitted the bilingual Loss pages. That provenance relation is proposed in PR #2150. Build owns shifted-pair construction, windows, packing and implementation; Practice owns the exercises. The Loss lesson only teaches the conceptual contract.

**Practice and visual checks:** the validation-loss exercise correctly shows that averaging batch means without weighting by valid-token counts can reverse model ranking. The visible-target/ignored-target exercise correctly distinguishes input visibility from target inclusion. The four SVG assets separate causal visibility from loss inclusion and include descriptions/alt text. These are source-level checks, not rendered browser or accessibility validation.

**Decision:** keep. No new page, concept or route edge is justified. The source relation is the only metadata change proposed in this tranche.

## 20. Gradients — fr/gradients

**Contract:** receive the scalar loss, derive its local signal with respect to logits, propagate it through the model by the chain rule, and distinguish the resulting parameter gradient from the optimizer update.

**Scientific fit:** for an unweighted one-hot target, d ell/d z_i = p_i - 1[i=y]. For a mean over valid positions, the factor 1/|M| applies and ignored logits receive zero direct derivative from this objective. This does not imply that the corresponding hidden representation receives no gradient: it may influence valid positions through attention as a key/value. The Jacobian-transpose-vector expression is dimensionally consistent when z is the flattened vector of relevant logits. The current affine-head example z = Wh + b with h = (1,2) and g_z = (-0.4,0.2,0.1,0.1) yields d ell/dW = g_z h^T with rows (-0.4,-0.8), (0.2,0.4), (0.1,0.2), (0.1,0.2).

**Source comparison:** the existing PyTorch Autograd and gradcheck reviews cover reverse-mode differentiation, graph recreation, chain-rule traversal, finite-difference checks, double-precision defaults and documented limitations. The existing source review's h=(1,-1) numerical example belongs to the Practice output-projection exercise; the current page's h=(1,2) example was checked separately.

**Known defects:** the desktop FR/EN gradient figures route the loss connector directly to the parameter-gradient box, leaving the logit-gradient box disconnected. PR #2151 changes the connector to enter the logit-gradient box before the chain-rule and parameter-gradient boxes. Mobile variants already state the sequence correctly. The bilingual Practice exercise ex-chain-rule-shared-paths contains double-escaped LaTeX commands; the issue is recorded in #1732. The finite-difference formula should also use theta ± epsilon e_i, or state that only coordinate theta_i varies while all others remain fixed.

**Decision:** keep the three-level explanation. Do not move exercises into the lesson or combine gradient computation with the optimizer step. Review PR #2151 and defer the LaTeX/notation corrections until the Foundations gate is lifted.

## 21. Training loop — fr/training-loop

**Contract:** close the Understand route by connecting batch → forward pass → loss → backpropagation → optimizer update → next iteration, while keeping validation as a fixed-parameter measurement. Build remains the owner of implementation dependencies and code proofs.

**Scientific fit:** the page distinguishes steps, batches and epochs; training, validation and test; and gradient calculation from parameter update. The toy experiment is explicitly a first-order Markov model, not a Transformer. Reproduction with seed 0 and equivalent loss/gradient functions gives the displayed checkpoint sequence: training loss 2.485, 1.599, 1.366, 1.263, 1.206, 1.170, 1.147; validation loss 2.485, 2.030, 2.006, 2.037, 2.078, 2.121, 2.162. This confirms the validation minimum near step 100 and later overfitting in this toy setting. The reproduction did not import the repository package or run the full test suite.

**Sources:** Cameron Wolfe's reviewed article supports causal next-token pretraining and the broad training/inference loop, but it does not explicitly define teacher forcing and its linked NanoGPT implementation was not independently audited. Raschka and OpenAI sources support careful interpretation of perplexity and held-out evaluation; their chart assets were not reused. The optional Adam, AdamW, Goodfellow, Karpathy, PyTorch AdamW and Hugging Face references in Further reading were not found in the source/resource registries and were not audited in this tranche; they remain supplementary links, not inspected evidence.

**Scope precision:** qualify “pretraining is the same loop at scale” as causal next-token pretraining of a GPT. Narrow “supervised fine-tuning and related methods” so it does not imply that all preference- or RL-based post-training uses an unchanged objective and loop. The Post-training page owns those distinctions. The local losses module used by the collapsed code example has no dedicated resources.yml entry; this is a P2 discoverability question, not a mathematical defect.

**Known defects:** double-escaped LaTeX occurs in the bilingual quadratic-stability callout and the matching Practice exercise. These source-level findings are recorded under #1732. The quadratic derivation itself is correct: for a positive-definite quadratic and constant-rate full-batch gradient descent, 0 < eta < 2/lambda_max(H); for lambda = 2, 0 < eta < 1.

**Visual decision:** the bilingual training-loop and optimizer-comparison desktop/mobile SVGs were inspected statically. Their training/validation paths and SGD/Newton/Adam distinctions are coherent; titles, descriptions, alt text and captions are present. No browser, responsive or accessibility-tree validation is claimed.

**Decision:** keep the progression and toy experiment. No new concept, route stage or page is required. Keep optimizer comparisons in the optional exploration layer and route the remaining wording, provenance and rendering issues to their existing owners.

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

- Context engineering: application/system selection and assembly of the context that reaches the model; do not model it as a Transformer layer.
- Likelihood: score an observed continuation under a fixed model and reference prefix.
- Cross-entropy: compute the target-relative penalty at one position; keep the general distribution case and one-hot/NLL relationship explicit.
- Loss: aggregate valid per-position penalties into the training objective, with masks and reduction conventions.
- Gradients: propagate the loss derivative from logits to parameters; keep the optimizer update separate.
- Training loop: repeat forward, loss, backward and parameter update; validation is a fixed-parameter measurement, not an update.

No information should be deleted solely to shorten a page. Every proposed move must name its destination and preserve a working link.

## Immediate next work

1. **Token-count dossier discrepancy rechecked (2026-12-15): resolved in the current tree.** `docs/source-reviews/tokenization-embeddings-source-collection.md` §9.3 already records the canonical French prompt `C'est une bonne situation, ça, scribe ?` and the verified 15 (`gpt2`) versus 11 (`cl100k_base`) comparison; the old `2 + 2 = 4` example is absent from the current dossier. The bilingual `text-data` pages intentionally use distinct localized running examples (French: 15/11; English: “What have the Romans ever done for us?”: 9/9), while the bilingual evaluation pages use the French prompt for a shared comparison. No content edit is needed; the earlier audit queue item was stale.
2. Resolve the bounded editorial follow-ups already identified: language-representation section 6 with #2127; the French Practice link in embedding-space; Shaw-style relative vectors in the positional comparison; the Transformer flow figure and unregistered DEV link; the Q/K/V analogy wording and stale synthesis.
3. Apply the small structural cleanup to causal-masking: remove or populate the empty FR/EN Practice headings. Consider merging the repeated (B,T,V) explanation in logits at its next edit.
4. **Provenance proposed, pending merge:** seven references already cited by the existing bilingual lessons are registered in the existing source catalogue by [PR #2349](https://github.com/JM-Brun/llm-lab/pull/2349): Anthropic, Liu et al., OWASP, PyTorch Softmax, PyTorch LogSoftmax, PyTorch Numerical accuracy, and Cover & Thomas. Records remain `partially-scanned`; see the provenance status below. No duplicate lesson prose is proposed.
5. **Source correction proposed, pending merge:** [PR #2350](https://github.com/JM-Brun/llm-lab/pull/2350) aligns the four entropy SVG variants with their lesson tables, normalizes the French mobile card title, and corrects the French 60% lead/table mismatch. Rendered validation remains with #1729. Cover & Thomas is included in the seven-source provenance batch in PR #2349; inspection was limited to Wiley metadata and table of contents.
6. Resolve the generation page's bilingual Brij-link parity and the unregistered Nishanthan K reference; keep the serving/latency material optional.
7. Source-level review of pages 16–21 is now complete; do not repeat those audits. Route the remaining work to the existing owners: #1729 for visual validation, #1732 for the Foundations read-only gate and LaTeX findings, #78 for Build, #2145 for page-level coordination, and the focused PRs #2150/#2151 for provenance and the gradient visual.
8. Complete rendered FR/EN validation through existing browser-audit owners and record exact evidence. Source inspection is not a substitute for Quarto/browser, responsive or accessibility validation.

---

## Supplemental comparison of complementary teaching resources — 2026-12-15

This section records the remaining work from the follow-up comparison of external pedagogical resources against the existing Understand lessons. It supplements the 21-page-pair source audit above; it does not reopen that audit, create a second page matrix, or authorize a route redesign.

### Scope correction and current baseline

The route count is **21 bilingual page pairs**: 20 canonical Understand lessons plus the **language-representation** concept-bridge. Do not describe this as 21 canonical concept lessons.

The source-level page comparison and FR/EN conceptual-parity pass are complete. The 2026-12-15 reconciliation also records the route/component boundaries. Recent bounded corrections were merged in PRs #2302 (English lookup explanation), #2304 (causal-mask qualification in positional encoding) and #2343 (French embedding example's internal shape consistency). These do not justify repeating the route-wide source audit.

The remaining visual work is owned by [#1729](https://github.com/JM-Brun/llm-lab/issues/1729), not this resource comparison: manual published-page inspection across the route in FR/EN at desktop, tablet and narrow mobile widths; figure/accessibility-tree review; and the bounded MathJax investigation. #2145 should consume that evidence rather than duplicate its checklist. Build implementation remains with #78; Foundations boundaries remain with #1732; the cross-concept resource ledger remains with #86.

### Resource-by-resource disposition

The registry check below was made against the current data/sources.yml and data/resources.yml. Absence from those catalogues is a provenance gap, not proof that a page has not cited or used a source.

| Resource | Relevant lesson | What it adds beyond the current lesson | Decision / remaining work |
|---|---|---|---|
| Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (2025-09-29) | context-engineering | Practical account of iterative context curation across instructions, tools, examples, history and retrieved information. | **Do not add more lesson prose.** The page already cites and uses it. Add a canonical source record and source-to-claim trace; classify it as engineering guidance, not primary experimental evidence. |
| Liu et al., [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) (TACL 2024) | context-engineering | Empirical evidence that the position of relevant information can affect retrieval performance in the tested long-context tasks. | **Do not re-ingest or duplicate the explanation.** The page already cites it. Add a canonical source record and trace the bounded claim. Preserve the study's task/model limits; do not turn the result into a universal law. |
| OWASP, [LLM Prompt Injection Prevention](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | context-engineering | Security guidance for treating retrieved/contextual content as potentially adversarial. | **Provenance proposed in PR #2349.** The relevant attack/defence sections were inspected; retain as living operational guidance, not a single experimental result. |
| Hugging Face, [Perplexity of fixed-length models](https://huggingface.co/docs/transformers/v4.55.4/en/perplexity) | vraisemblance | Explains why disjoint chunks underuse available context, and how overlapping/strided sliding windows score only newly evaluated targets. | **Evaluate as an optional Deepen/Build reference.** Compare against the current lesson and Practice before adding anything. A short example could clarify finite-context evaluation and target masking; do not expand the Understand core unless a genuine conceptual gap remains. Keep the documentation version explicit because API/examples are versioned. |
| M. Seyfi, [The generation loop: prefill and decode](https://mseyfi.github.io/llm-vlm/inference/the-generation-loop-prefill-and-decode.html) | generation | Extends prefill/decode and KV-cache explanations into arithmetic intensity, memory bandwidth, roofline estimates, batching and latency metrics. The session itself is a multi-hour lesson. | **Optional Deepen/Build candidate, not an Understand addition.** The current lesson already explains the generation loop, prefill/decode and KV-cache role. Inspect the exact exercises and assumptions before deciding whether a link adds value. Do not reproduce hardware-specific examples as general laws. |
| Andrej Karpathy, [micrograd](https://github.com/karpathy/micrograd) | gradients | A small reverse-mode autodiff engine over a scalar-valued computation DAG, with a small MLP example. It makes local derivatives and chain-rule accumulation concrete. | **Optional Foundations/Practice candidate.** It is not a tensor-level Transformer training implementation and should not become a prerequisite for Understand. The repository declares MIT; any code reuse still needs attribution and a scoped review. |
| Nick Gustafson interactive attention example; ScratchLLM; previously mentioned temperature/Top-P playground | scaled-dot-product-attention, training-loop, probabilites | Potentially useful cell-by-cell matrix manipulation, training interaction or sampling visualization. | **Deferred / not yet source-qualified.** The prior comparison did not establish a sufficiently precise, stable canonical URL and full inspection record for each candidate. Do not create catalogue records or claim a pedagogical gain until URL, maintenance, licence, numerical behavior and exact contribution are checked. |

### Resources not to ingest again

- BPE/tokenizer explanations, Raschka chapter 2, Karpathy's GPT tokenizer material, Hugging Face Tokenizers, tiktoken, minbpe and SentencePiece already have dedicated source reviews, collections or implementation owners. The follow-up does not justify a second general BPE ingestion.
- Q/K/V and scaled-dot-product attention already have a substantial comparative source dossier and page-level audit. The interactive candidate above is a possible interaction design to test, not a reason to add another descriptive QKV source.
- Jay Alammar, Raschka and Ethayarajh are already used in the relevant source/page audits. Reuse those reviews and their stated inspection limits.

### Remaining actions, ordered

1. **P2 — Close the context-engineering provenance gap.** Resolve the exact Anthropic, Liu et al. and OWASP references cited by the bilingual lesson. Add or reconcile canonical source records in the existing source catalogue, with date/version, source type, inspection status, claim scope and page relation. Extract only bounded claims needed for traceability; do not duplicate existing lesson content.
2. **P2 — Decide whether fixed-window perplexity deserves a destination.** Compare the versioned Hugging Face documentation against the current Likelihood lesson, its Practice companion and existing Deepen material. Record one of: link as optional reference, add a small worked example at the existing destination, or reject as redundant. Preserve the distinction between full-history likelihood and finite-window evaluation.
3. **P2 — Decide the destination of the inference performance resource.** Compare M. Seyfi's roofline/bandwidth treatment against the current Generation lesson and existing Build/Deepen destinations. Retain only the genuinely additional performance reasoning; do not lengthen the core generation lesson.
4. **P2 — Decide whether Micrograd fills a real learning gap.** Compare it with the existing Gradients lesson, gradient-checking exercises and Foundations material. If retained, label it as scalar reverse-mode autodiff intuition, not a Transformer implementation. Otherwise record a reasoned defer/reject decision.
5. **Deferred — Qualify interactive candidates.** Recover exact URLs and inspect the actual interactions before considering catalogue entry. Verify numerical correctness, assumptions, keyboard/mobile behavior, maintenance and licence. A generic name such as “temperature playground” is not a source identity.
6. **After each accepted source decision — update the existing evidence trail.** Apply the #1778 extraction → contribution/claim → published destination → current-presence contract. A bibliography link or source record alone does not establish substantive lesson coverage. Coordinate the cross-concept map with #86; do not create a second ledger.
7. **Keep visual validation separate.** Route-wide rendered inspection and figure accessibility remain with #1729. Record source/render/accessibility states separately; do not mark a page visually validated from source inspection or a successful Quarto build.

### Completion rule

This follow-up is complete when each candidate above has an explicit retain / defer / reject decision, accepted sources have canonical provenance and bounded claim-to-destination evidence, and any justified page change is assigned to its existing owner and validated in FR/EN. It does **not** require a new Understand page, a new resource registry, a new workflow, or a fixed number of external sources.

The guiding rule remains: **compare to discover a concrete learning gain; integrate only that gain; otherwise keep the existing lesson unchanged.**


## Provenance follow-up — 2026-12-15

The catalogue-presence gaps identified in the supplemental comparison have now been addressed in [PR #2349](https://github.com/JM-Brun/llm-lab/pull/2349), which proposes **seven** records in the existing `data/sources.yml`:

- **Context engineering:** Anthropic (2025), Liu et al. (*Lost in the Middle*), and OWASP (*LLM Prompt Injection Prevention*).
- **Probabilities:** PyTorch `Softmax`, `LogSoftmax`, and the general *Numerical accuracy* note.

This is a provenance correction only. The cited material was already present in the bilingual page bibliographies; no lesson text or new learning resource was added. The source records remain `partially-scanned`, preserve unknown reuse/licence states, and state their inspection limits.

Two evidence qualifications matter for future use:

- Liu et al. was checked at abstract/metadata level in this pass; the full paper and experimental protocol still need a separate bounded review before using detailed results or model-specific comparisons.
- PyTorch's `stable` documentation links resolved to different versions during inspection (2.14 for Softmax, 2.13 for LogSoftmax, 2.15 for Numerical accuracy). The Numerical accuracy note has no softmax-specific section; it supports broader floating-point/backend caveats, not the particular stable-softmax algorithm.

The catalogue-presence follow-up for these seven references is complete at the proposed-change level, **subject to review and merge of PR #2349**. This does not close the remaining cross-concept resource-map work in #86, nor the published visual validation in #1729 / #2127.


### Additional bibliography reconciliation — entropy and cross-entropy

The Cover & Thomas reference appearing in both bilingual Entropy and Cross-entropy lessons is also included in [PR #2349](https://github.com/JM-Brun/llm-lab/pull/2349). The catalogue identifies the second edition through the Wiley DOI, authors, publisher and ISBN, and records the relevant table-of-contents entries: Chapter 2 (entropy, relative entropy and mutual information) and Chapter 5 (data compression).

The inspection was bibliographic and table-of-contents level only. The book and its chapters were not read in this pass; no detailed theorem, proof or worked example is attributed to it. The source remains `partially-scanned`. Wiley metadata distinguishes first publication in 2005 from the 2006 print second edition; the catalogue preserves that distinction.

The LogSoftmax record now also points to the Cross-entropy pages, where the same API reference is cited. No duplicate source identity is created for the same stable documentation URL.


## Work completed and remaining — status snapshot 2026-12-15 18:23 CET

This section reconciles the source-level audit, the complementary-resource comparison and the focused pull requests. It is an operational status record, not a claim that the full Understand route has passed visual or pedagogical validation.

### Completed in this work

- [x] Compared the complementary resources against the existing Understand pages and recorded a bounded retain/defer decision for each candidate. The comparison does not justify a new core lesson or broad route rewrite.
- [x] Confirmed that Anthropic and Liu et al. were already cited in the bilingual Context engineering pages; treated their absence from the canonical catalogue as a provenance gap, not missing lesson content.
- [x] Resolved the exact OWASP reference as *LLM Prompt Injection Prevention* and registered the cited guidance with its living-document status.
- [x] Identified the PyTorch Softmax, LogSoftmax and Numerical accuracy references already used by the Probabilities pages. Their different stable-documentation resolutions (2.14, 2.13 and 2.15 respectively) and the absence of a softmax-specific section in Numerical accuracy are recorded.
- [x] Identified the Cover & Thomas reference shared by Entropy and Cross-entropy; recorded the second-edition identity and bibliographic/table-of-contents inspection limits. The LogSoftmax source record is related to Cross-entropy as well as Probabilities.
- [x] Corrected the stale audit action list so that the seven-source catalogue batch is no longer described as unstarted.
- [x] Isolated a concrete bilingual figure/content inconsistency: all four entropy SVG variants had candidate labels that diverged from the lesson tables, and the French lead assigned 60% to the wrong candidate. A focused correction is proposed in PR #2350.
- [x] Kept the work in existing owners and files: the audit in this document, source identities in `data/sources.yml`, visual validation in #1729, and cross-concept resource reconciliation in #86. No new registry, workflow or parallel audit matrix was introduced.

### Proposed changes awaiting review / merge

| PR | Scope | State at snapshot | Remaining gate |
|---|---|---|---|
| [#2347](https://github.com/JM-Brun/llm-lab/pull/2347) | Supplemental comparison and initial follow-up documentation | **Merged** | None for this documentation increment; its contents are on `main`. |
| [#2349](https://github.com/JM-Brun/llm-lab/pull/2349) | Seven canonical source records in `data/sources.yml` | Open, mergeable, not draft | Review source metadata, schema/validator compatibility, then merge only after checks pass. |
| [#2350](https://github.com/JM-Brun/llm-lab/pull/2350) | Four entropy SVGs and one French lesson lead correction | Open, mergeable, not draft | Review the diff; run Quarto/render checks and desktop/mobile/accessibility inspection through #1729. |

The source records remain `partially-scanned`. In particular, Liu et al. was checked at metadata/abstract level, and Cover & Thomas at publisher metadata/table-of-contents level; neither inspection supports detailed claims about unreviewed sections or experiments. Unknown licence/reuse states remain unknown. A source-catalogue validator and CI success are not claimed here.

### Remaining work, ordered by dependency

1. **Review and validate PR #2349.** Check all seven records against the current source schema and conventions; run the existing source-catalogue validator and normal CI. Check for duplicate source identity/URL, correct concept/page relations, and whether the OWASP URL and PyTorch version strings are represented consistently. Do not promote scan status without a fuller inspection.
2. **Review and validate PR #2350.** Confirm the token labels match the actual FR/EN tables and that chart geometry/values are unchanged. Build the site and inspect all four SVGs in their real desktop/mobile page contexts, including mobile wrapping, accessible names/alternative text and MathJax/layout regressions. #1729 owns the rendered inspection.
3. **Continue the bounded editorial queue without reopening the 21-pair source audit:** coordinate language-representation section 6 with #2127; expose the French Practice link in embedding-space; decide whether Shaw-style relative vectors need a clearer comparison in positional encoding; review the Transformer flow figure and DEV link; reconcile Q/K/V analogy wording and its synthesis; remove or populate empty causal-masking Practice headings; consider consolidating the repeated (B,T,V) explanation in logits at its next edit.
4. **Generation provenance/parity:** resolve the Brij-link parity between FR and EN and inspect the exact Nishanthan K reference before deciding whether it deserves a canonical source record or a page change. Keep prefill/decode performance, roofline and serving/latency material optional Deepen/Build content unless a concrete gap in Understand is demonstrated.
5. **Fixed-window perplexity:** compare the versioned Hugging Face reference with the current Likelihood lesson and Practice. Record an explicit retain/defer/reject decision and destination; do not expand Understand by default.
6. **Micrograd:** compare its scalar reverse-mode autodiff example with the existing Gradients lesson and Foundations/Practice. Retain only if it supplies a specific missing learning step; do not describe it as a Transformer training implementation.
7. **Interactive candidates:** defer Nick Gustafson, ScratchLLM and generic temperature/Top-P playgrounds until exact stable URLs and actual interactions have been inspected for numerical correctness, maintenance, licence, accessibility and mobile behavior.
8. **Cross-concept resource map:** reconcile the seven source identities and the remaining accepted/deferred candidates with the existing #86 resource map and #1778 extraction → contribution/claim → destination → current-presence contract. Do not create a second ledger.
9. **Published-route validation:** complete the route-wide FR/EN rendered inspection, responsive checks and figure/accessibility-tree review through #1729; keep Foundations/LaTeX findings with #1732 and Build implementation with #78. Source review, catalogue registration and a successful build are separate evidence states.

### Completion criteria

- [ ] PR #2349 reviewed, validated and merged; source records remain at evidence-appropriate scan status.
- [ ] PR #2350 reviewed, built and visually validated in FR/EN desktop/mobile contexts.
- [ ] Each remaining editorial/resource candidate has a reasoned retain, defer or reject decision and a canonical destination/owner where retained.
- [ ] #86 resource-map links reconcile with canonical source identities and published destinations.
- [ ] #1729 records the exact rendered/accessibility evidence; no page is marked visually validated solely from source inspection.

The 21 bilingual page pairs remain source-reviewed. The work still open is targeted correction, provenance validation, resource-destination decisions and published-artifact verification—not a restart of the page-by-page audit.

## Follow-up after merged integrations — 2026-12-15

This section supersedes the **open/mergeable** labels in the earlier 18:23 status snapshot. That snapshot remains a historical record of the state at that time; the merged pull requests and their validation evidence are recorded here.

### Merged work and validation evidence

| PR | Integrated scope | Current evidence / remaining boundary |
|---|---|---|
| [#2349](https://github.com/JM-Brun/llm-lab/pull/2349) | Seven canonical source records in `data/sources.yml`. | Merged. CI passed, including the source-catalogue validator, extraction-record validation, page metadata, concept/resource checks, lint, type checks and test suite. Quarto full-site render passed. The seven records correctly remain `partially-scanned`; validation of catalogue structure does not deepen source inspection. |
| [#2350](https://github.com/JM-Brun/llm-lab/pull/2350) | Four entropy SVG variants and the French 60% candidate correction. | Merged. CI, Quarto and secret scanning passed. Manual desktop/tablet/mobile and accessibility inspection remains owned by #1729. |
| [#2351](https://github.com/JM-Brun/llm-lab/pull/2351) | Consolidated this audit's completed-work and remaining-gates snapshot. | Merged. Its state table is historical and is superseded by this follow-up. |
| [#2353](https://github.com/JM-Brun/llm-lab/pull/2353) | Six supplementary resources added to six existing topics in both languages (12 page edits): contextualized representations, ICL, entropy, likelihood, RAG evaluation and gradients. | Merged. Quarto and secret scanning passed. At the latest check, the Python quality/domain job had passed and the test-suite job was still running. No new lesson, core-path step, source-catalogue entry, extraction or resource-registry entry was added by this PR. |

### Bounded review of the resources integrated by #2353

- **Hidden-state visualizations:** Alammar's article demonstrates vocabulary projections from intermediate hidden states, including a GPT-2 XL example; Ecco is an open-source interactive visualization library. The page's qualification is important: these projections are diagnostics, not literal thoughts or proof of a layer's causal/semantic role.
- **In-context learning:** the ICLR explanation studies gradient-descent-like behavior in a deliberately simplified Transformer trained for linear regression. It is a useful mechanistic deep dive, not a general explanation of natural-language LLM in-context learning.
- **Semantic entropy:** Farquhar et al. (Nature, 2024) target a bounded class of hallucinations they call confabulations, using uncertainty over meaning-equivalent generations. The paper does not establish detection of all systematic errors or every failure grouped under “hallucination”.
- **RAG evaluation:** ARES distinguishes context relevance, answer faithfulness and answer relevance, and uses a small human-annotated set with prediction-powered inference to mitigate judge error. Automated judge scores remain estimates, not a replacement for end-to-end or human evaluation.
- **Micrograd:** the repository explicitly describes a scalar-valued reverse-mode autodiff engine over a dynamically built DAG. It is an effective mechanism-level teaching aid, not a tensor-level Transformer training implementation.
- **Fixed-window perplexity:** the #2353 v4.44.0 and v4.55.4 documentation files were checked at their tagged source revisions. Both explain sliding/strided windows and mask context-only targets, but v4.44.0 averages window-level losses equally, whereas v4.55.4 weights them by valid target-token count. The bilingual Likelihood pages now propose the v4.55.4 link and source record in #2357; the documented GPT-2 perplexity values were not reproduced.

### Newly exposed provenance work

A check of the current `data/sources.yml` found no exact canonical URL matches for the external references introduced by #2353. There are up to eight distinct source identities to reconcile because the Alammar article and Ecco repository, and the Karpathy lecture and micrograd repository, are separate works:

1. Jay Alammar, *Finding the Words to Say: Hidden State Visualizations for Language Models*.
2. Ecco repository.
3. ICLR Blogposts, *Understanding In-Context Learning in Transformers*.
4. Farquhar et al., *Detecting Hallucinations in Large Language Models Using Semantic Entropy*.
5. Hugging Face, *Perplexity of Fixed-Length Models* (the v4.55.4 page proposed by #2357).
6. Saad-Falcon et al., *ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems*.
7. Karpathy's *The Spelled-Out Intro to Neural Networks and Backpropagation: Building micrograd* lecture.
8. Karpathy's micrograd repository.

This was a **provenance and resource-map gap**, not evidence that the page additions are pedagogically wrong. Eight canonical source records and the v4.55.4 Likelihood link update are now proposed in [PR #2357](https://github.com/JM-Brun/llm-lab/pull/2357). The records preserve `partially-scanned` status and explicit limitations; no extraction items are created merely to mirror links. After validation and merge, reconcile the accepted resources with #86 and the extraction → contribution/claim → destination → current-presence contract in #1778 rather than creating a parallel ledger.

### Remaining work after these merges

1. **#2353 validation is complete:** the test suite, Python quality/domain checks, full Quarto render and secret scanning all passed.
2. **Review and validate [PR #2357](https://github.com/JM-Brun/llm-lab/pull/2357):** it proposes eight canonical source records, including the verified v4.55.4 perplexity reference, and updates the FR/EN Likelihood links. After merge, reconcile the destinations in #86 and the evidence contract in #1778.
3. **Keep the existing editorial queue bounded:** the token-count dossier discrepancy is already resolved in the current tree, and both embedding-space pages already expose their dedicated Practice link. Coordinate language-representation section 6 with #2127; defer the repeated (B,T,V) cleanup to the next logits edit. The Shaw relative-vector and Q/K/V analogy checks found the existing bilingual explanations and source synthesis aligned; no further edit is justified. The Transformer figure/link source-level check is complete; its browser rendering remains with #1729. The empty causal-masking Practice headings are removed in [PR #2369](https://github.com/JM-Brun/llm-lab/pull/2369) (source-level change; rendered review remains with #1729).
4. **Generation references:** Brij-link parity is confirmed (same exact reference in FR/EN; canonical source record already exists). Nishanthan K's *Core Elements of Large Language Models* link is also bilingual; its missing source record is proposed in #2357 with partial search-index inspection and explicit limits. No Generation lesson edit is justified.
5. **Interactive candidates:** continue to defer Nick Gustafson, ScratchLLM and generic temperature/Top-P playgrounds until their exact interactions, numerical correctness, maintenance, licence, accessibility and mobile behavior have been checked.
6. **Published validation:** #1729 remains the owner of manual FR/EN desktop/tablet/mobile visual review, figure accessibility and the bounded MathJax conclusion. #2127 remains the owner of published representations-chain continuity. #2145 consumes those outcomes and should not duplicate their checklists.


### Editorial queue recheck — 2026-12-15

Two queued items were checked against the current `main` source rather than assumed still outstanding:

- The token-count dossier discrepancy was already reconciled: the current tokenization/embeddings source-collection dossier §9.3 contains the French prompt and 15 (`gpt2`) versus 11 (`cl100k_base`) comparison; the former `2 + 2 = 4` example is absent. The bilingual `text-data` pages use intentionally localized running examples (French 15/11; English 9/9), while the bilingual evaluation pages use the French prompt. No content edit is needed.
- Both `site/fr/embedding-space.qmd` and `site/en/embedding-space.qmd` already contain a visible link to their dedicated Practice page. No further link edit is needed.

The empty Practice/Exercises headings in the causal-masking pages were a real source-level defect: both pages already linked to their exercise hubs near the top, while the trailing headings had no content. Their removal is proposed separately in [PR #2369](https://github.com/JM-Brun/llm-lab/pull/2369). This PR does not claim rendered validation.


### Transformer overview figure and DEV reference — source-level check (2026-12-15)

- The bilingual `transformer.qmd` pages both link to Nishanthan K's *Understanding Transformer: The Architecture Behind Modern AI* as optional introductory reading; `site/references.qmd` also lists it in the author's three-part *AI: Under the Hood* series.
- The exact article URL was not present in `data/sources.yml`. Its article body was available through search-index content, while direct page retrieval failed. The new source record is proposed in [PR #2357](https://github.com/JM-Brun/llm-lab/pull/2357) with `partially-scanned` status, unknown publication year/licence, link-only reuse and explicit access limits. No extraction or lesson claim is attributed to it.
- The bilingual GPT data-flow SVGs were inspected at source level. Their title/description and page alt text describe the same autoregressive GPT path: text → tokenization → input representations → repeated blocks → logits → softmax → selection → context extension. Both explicitly label the diagram conceptual and note omitted details (including normalization, residual connections and KV cache). The page places it under “Placing the network in the generation process”, so it serves as an orientation diagram rather than a complete Transformer-block specification.
- **Decision:** retain the existing figure and optional link; no new diagram or lesson text is justified by this check. SVG source inspection does not establish responsive layout, legibility, contrast or browser accessibility; those remain with #1729.


### Positional-mechanism and Q/K/V wording recheck — 2026-12-15

- **Shaw relative representations:** the bilingual `positional-encoding-mechanisms` pages explicitly state that Shaw et al.'s learned relative vectors contribute both to query-key compatibility and to value aggregation. The comparison table, figure caption and source reference preserve the distinction from scalar score biases (T5/ALiBi). The existing positional synthesis and the Shaw extraction independently confirm the two insertion paths. **Decision: retain; no additional explanation or new deep-dive page is warranted.**
- **Q/K/V analogy:** both bilingual `queries-keys-values` pages use one functional recommendation-system analogy, explicitly bound by the difference between continuous learned vectors/weighted aggregation and a discrete catalogue lookup. The Q/K/V coverage matrix already says to keep one canonical analogy; the Nishanthan QKV review rejects adding its search analogy as redundant. The page attributes its additional intuition to the distinct José Parreño source. **Decision: retain; no second analogy or page rewrite.** The current source synthesis remains consistent with the published page.

These are source-level no-change decisions. They do not establish browser rendering or learner outcomes.


### Generation references — source-level reconciliation (2026-12-15)

- The Brij Pandey inference-path LinkedIn reference is present in both `site/fr/generation.qmd` and `site/en/generation.qmd`; the canonical source record already exists in `data/sources.yml`. The earlier parity concern is resolved without a page edit.
- The Nishanthan K *Core Elements of Large Language Models (LLMs): Tokens, Context Windows, Temperature, and Sampling* link is also present in both Generation pages. It was missing from the source catalogue. The search-index result identifies it as part of the author's three-article *AI: Under the Hood* series and gives its broad topic coverage; direct retrieval failed. Its new record is proposed in #2357 as `partially-scanned`, with unknown publication year/licence and link-only reuse. No article claim is used as technical evidence and no lesson text is changed.

### Updated completion state

- [x] #2349 source catalogue batch merged and structurally validated; scan status remains evidence-bounded.
- [x] #2350 entropy source corrections merged and automated checks passed.
- [x] #2351 status documentation merged.
- [x] #2353 supplementary page additions merged.
- [x] #2353 test-suite job final result confirmed (CI, Quarto and secret scanning all passed).
- [ ] New #2353 external references reconciled with the canonical source catalogue and #86 resource map.
- [ ] #1729 and #2127 publish the remaining manual/rendered validation evidence.
- [ ] #2145 performs final coordination and historical-status reconciliation only.

The page-level source audit is not being restarted. The next meaningful work is provenance reconciliation for the newly integrated references and consumption of the existing visual/continuity owners' evidence.

## Reader-facing resource destinations — source-to-page check

The resources added by #2353 were checked against the current FR/EN page source. Their role is **reader-facing resource**: the page offers an optional next step for the learner. The short descriptions characterize the linked resource; they are not being promoted to new lesson claims or used as evidence for claims in the core lesson. Therefore no extraction items are created merely to mirror these links.

| Source identity / identities | Distinct contribution offered to the reader | French destination | English destination | Presence and decision |
|---|---|---|---|---|
| `jay-alammar-hidden-state-visualizations-2021`; `jalammar-ecco-repository` | Inspect vocabulary projections of intermediate hidden states and layer-wise token rankings; retain the explicit warning that these are diagnostics, not literal thoughts or causal explanations. | `site/fr/contextualized-representations-advanced.qmd#pour-continuer` | `site/en/contextualized-representations-advanced.qmd#continue-exploring` | Explicit reader-facing links in #2353. Retain as optional Deepen material. |
| `rossi-yuan-hannagan-icl-transformers-2024` | Explore gradient-descent-like in-context learning in a simplified Transformer trained for linear regression; preserve the restricted scope. | `site/fr/in-context-learning.qmd#pour-approfondir` | `site/en/in-context-learning.qmd#further-reading` | Explicit reader-facing links in #2353. Retain as an optional mechanistic example, not a general explanation of natural-language ICL. |
| `farquhar-semantic-entropy-2024` | Explore uncertainty over meaning-equivalent generations and the bounded confabulation target, distinct from token entropy and systematic errors. | `site/fr/entropy.qmd#pour-poursuivre` | `site/en/entropy.qmd#further-reading` | Explicit reader-facing links in #2353. Retain as an optional research application; do not broaden the lesson's definition of entropy. |
| `saad-falcon-ares-rag-evaluation-2024` | Compare context relevance, answer faithfulness and answer relevance; explain the role and limits of model judges plus a small human-annotated set. | `site/fr/rag-memory-boundaries.qmd`, supplementary details block after `#rag-practice` | `site/en/rag-memory-boundaries.qmd`, supplementary details block after `#rag-practice` | Explicit reader-facing links in #2353. A stable `#ares-evaluation-resource` anchor is proposed in #2357; until that PR merges, cite the details block by its position after the Practice section. |
| `karpathy-micrograd-lecture-2022`; `karpathy-micrograd-repository` | Follow reverse-mode autodiff over a scalar computation DAG, then inspect the educational implementation; keep the distinction from tensor autodiff and Transformer training explicit. | `site/fr/gradients.qmd#pour-approfondir` | `site/en/gradients.qmd#further-reading` | Explicit reader-facing links in #2353. Retain as an optional mechanism-level tutorial and repository. |
| `huggingface-fixed-length-perplexity-v4554` | Compare disjoint and strided sliding windows; inspect context-only target masking and valid-token-weighted loss aggregation in the versioned example. | `site/fr/vraisemblance.qmd#pour-approfondir` | `site/en/likelihood.qmd#further-reading` | The current #2353 link is explicit but points to v4.44.0. PR #2357 proposes the corrected v4.55.4 link and source record; treat that version correction as pending until merged. |

**Traceability boundary:** these rows document the exact reader-facing destinations and editorial dispositions. They do not claim that the linked papers were fully ingested, that their experimental results were reproduced, or that their content was integrated as a lesson claim. Source records proposed in #2357 preserve the inspection scope and scan limitations. Manual rendered and accessibility validation remains with #1729; FR/EN continuity remains with #2127.


## Supplément — lecture en position d'apprenant (2026-12-16)

**Rôle de ce supplément :** consigner uniquement deux défauts de continuité observés lors d'une lecture suivie du parcours, et réconcilier ces constats avec les travaux déjà propriétaires. Ce supplément ne relance pas l'audit source-level 21/21, ne crée pas une deuxième matrice pédagogique et ne revendique aucune validation navigateur ou étude d'apprenants.

### 1. Deux incohérences dans les exemples partagés

| Page | Incohérence source-level | Référence de cohérence | Suivi |
|---|---|---|---|
| `site/fr/entropy.qmd` | L'introduction annonce que « Vous » reçoit 60 %, alors que l'exemple commun et le tableau de la page attribuent 0,6 à « Le ». | `logits`, `probabilites` et le tableau de la page Entropie utilisent « Le » à 0,6. | [Issue #2373](https://github.com/JM-Brun/llm-lab/issues/2373) : aligner le libellé FR ; la page EN utilise son exemple romain distinct et reste cohérente. |
| `site/fr/generation.qmd` | L'introduction annonce « Le » à 0,6 et « Un » à 0,2, tandis que la trace détaillée utilise « Le » à 0,6 et « Il » à 0,2. | La distribution commune et la trace de génération utilisent « Il » à 0,2. | [Issue #2374](https://github.com/JM-Brun/llm-lab/issues/2374) : aligner le libellé FR ; la page EN utilise son exemple romain distinct et reste cohérente. |

Ces deux observations sont des incohérences de libellé dans les pages françaises actuelles. Elles ne remettent pas en cause les calculs probabilistes ni la structure des leçons. Elles sont distinctes de la correction précédente du lead de la page Probabilités, réalisée par #2350.

### 2. Réutilisation des travaux existants — pas de duplication

- **Q/K/V :** l'amélioration de la progression d'une requête individuelle vers le calcul matriciel et l'intégration raisonnée de 3Blue1Brown/Jay Alammar sont déjà proposées dans le [PR #2375](https://github.com/JM-Brun/llm-lab/pull/2375). Ne pas ouvrir une seconde modification concurrente.
- **3Blue1Brown Part 2 — Cross-Entropy :** la source est déjà enregistrée et revue. La synthèse [Cross-entropy, compression and distillation](../source-syntheses/cross-entropy-compression-distillation-2026-11.md) et le pilote #1739 couvrent le coût de code mal adapté, la NLL de pré-entraînement, l'argument de Lagrange et ses hypothèses, les cibles souples, la distillation, KL et les limites de l'analogie gzip. L'issue temporaire #2376 a été fermée comme doublon ; aucune nouvelle ingestion ni seconde revue n'est nécessaire.
- **Jay Alammar / cours DeepLearning.AI 2025 :** l'accès aux vidéos et exemples n'est pas établi. L'issue propriétaire [#758](https://github.com/JM-Brun/llm-lab/issues/758) conserve explicitement ce statut limité et interdit d'inférer le contenu détaillé depuis le seul programme public. L'issue temporaire #2377 a été fermée comme doublon ; ne pas créer une nouvelle tâche concurrente.
- **Attention à produit scalaire :** aucune modification supplémentaire n'est ouverte à partir de la suggestion provisoire de réordonner la page autour d'une requête unique. Le dossier existant considère la leçon et ses visuels satisfaisants au niveau source ; toute nouvelle modification doit démontrer un problème pédagogique concret et respecter le rôle de la page Q/K/V ainsi que celui du masque causal.

### 3. Portée et limites

- La lecture a été menée depuis la perspective d'un apprenant qui suit les transitions entre les pages, avec un focus sur la compréhension conceptuelle.
- Build, exercices et implémentation ne sont pas utilisés pour compenser une explication manquante dans Understand.
- Les sources et audits existants ont été réutilisés ; les ressources 3Blue1Brown Part 2 et le cours 2025 de Jay Alammar n'ont pas été ré-ingérés.
- Les deux défauts sont identifiés dans les fichiers sources FR. Les pages EN ont été vérifiées : elles utilisent un fil narratif romain distinct et leurs exemples sont cohérents. La parité bilingue porte sur le mécanisme et la progression, pas sur l'identité des personnages ou des tokens.
- Aucun rendu publié FR/EN, responsive, clavier, lecteur d'écran ou résultat d'apprentissage n'est déclaré validé. Ces responsabilités restent dans #1729 et #2127.

**Conclusion :** le parcours principal dispose déjà d'une recherche comparative et d'une couverture conceptuelle étendues. La lecture apprenant n'a pas révélé un besoin de nouvelles pages ou d'une refonte globale ; elle a surtout révélé deux incohérences locales dans la continuité d'un exemple commun. La priorité est de les corriger dans les issues dédiées et de laisser les intégrations Q/K/V et les revues de sources à leurs propriétaires existants.
