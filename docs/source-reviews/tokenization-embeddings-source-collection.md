# Tokenization and embeddings — cross-source synthesis

**Validated collection snapshot (2026-11-26; PR #1696 CI).** The canonical source register contains **32** explicit `tokenization-embeddings` source memberships, joined to **12 extraction files and 45 atomic items** through `extraction.source_id -> source.id -> source.collections`. Across the full repository, the same report counted 150 source records, 112 extraction files, 552 atomic items and 125 canonical concepts. These are inventory measures, not measures of scan completeness, evidence quality or pedagogical adequacy. The five new pedagogical extractions in PR #1696 are included in the 12/45 collection totals. Earlier 2026-11-19 figures (25/0/0) are historical snapshots and are superseded. Regenerate these measures with `site/tools/report_source_coverage.py`; do not hand-maintain counts. No source scan was repeated. Exact metadata and asset-level reuse gaps remain unresolved as described below and in #156.

**Status:** living source collection · **Review date:** 2026-11-26  
**Catalogue:** [data/sources.yml](../../data/sources.yml)  
**Migration map:** [Tokenization and embeddings source migration map](tokenization-embeddings-source-migration-map-2026-11.md)  
**Method transfer assessment:** [Source-to-knowledge method transfer validation](../source-syntheses/tokenization-embeddings-method-transfer-validation-2026-11.md)  
**Owning issue:** [#458](https://github.com/JM-Brun/llm-lab/issues/458)

## 1. Purpose and evidence boundary

This dossier compares the source families already audited in #114, #147, #82 and #96. It is a synthesis of prior work, not a new exhaustive review of tokenization or embedding research.

For historical comparison only, the 2026-11-05 transfer-pilot branch contained 48 records (four Q/K/V/KV-cache plus 44 tokenization/embeddings-related records); its pre-pilot `main` baseline contained 47 (four plus 43). Those snapshots are superseded by the current repository-wide catalogue of 150 source records, of which 32 are explicitly assigned to this collection. The registry distinguishes papers, documentation, repositories, videos, courses and articles. A record's existence does not mean every component was scanned.

The source set is selected because it was already cited, inspected or used in the project. It is not a representative sample of all tokenizer research, embedding research or educational resources.

### Scan boundaries that must remain visible

- Karpathy's tokenizer video was reviewed through public chapter markers and a third-party rendered transcript; the full audiovisual work was not watched.
- The Hugging Face course audit covers relevant BPE, WordPiece, Unigram and construction sections, not the entire course.
- Ahia, Wegmann and some other research sources were reviewed at abstract/metadata level; do not imply full-paper methodology review where the source audit says otherwise.
- Ali, Arnett, Ethayarajh, Li and Steck have more detailed primary-source reviews recorded in #114; preserve each paper's own model, task, corpus and experimental boundaries.
- Sentence Transformers, Hugging Face and PyTorch documentation are living resources. Their inspected pages were not pinned to immutable documentation revisions unless explicitly recorded.
- The Rushang Chauhan image, Arnett/Petrov/Hugging Face figures and other embedded assets remain under the site-wide rights workflow in #156. Attribution and repository-level licences are not substitutes for asset-level permission.
- The two ByteByteGo articles and two Vizuara course resources now have explicit canonical URLs in the catalogue. This does not imply that their full sites/courses were scanned. A potentially separate Vizuara embeddings resource remains unresolved; do not create a guessed record.

## 2. Source families and their distinct roles

| Family | Representative records | What the sources contribute | What they do not establish |
|---|---|---|---|
| Tokenizer construction and encoding | OpenAI GPT-2 encoder; Karpathy video; Raschka Ch. 2; Hugging Face course; Gage; Sennrich; tiktoken; minbpe; HF Tokenizers; SentencePiece | Exact GPT-2 regex → UTF-8 bytes → reversible byte-to-Unicode mapping → BPE merge order; Unicode/bytes distinctions, vocabulary and IDs, training vs encoding, algorithm families and implementation boundaries | One universal tokenizer pipeline, equivalence between all BPE variants, or complete production compatibility from a toy example |
| Corpus preparation | Raschka Ch. 2; ByteByteGo resources (historical review); canonical LLM Lab corpus pages | Document-level collection/filtering/deduplication, evaluation-aware partitions, tokenizer fitting, encoding and training-example hand-off | A single fixed order suitable for every corpus or a guarantee that deduplication alone prevents leakage |
| Multilingual tokenizer evaluation | Ahia; Ali; Wegmann; Arnett 2025; TokLens; Catherine Arnett 2024 | Language-dependent token costs, token premium/fertility/parity measures, tokenizer design trade-offs, experimental effects and evaluation caveats | A universal tokenizer ranking, a causal account of every language disparity, or a guarantee that lower token count improves downstream quality |
| Token and contextualized embeddings | Bengio et al. (2003); Levy & Goldberg (2014); Mikolov; Ethayarajh; Rushang Chauhan; Raschka Ch. 2 | Jointly learned word features; SGNS as an implicit shifted-PMI factorization under stated noise assumptions; static word-type vectors vs token lookup vectors; contextual states varying by context | Equivalence between Bengio's fixed-window model, Word2Vec and Transformer embeddings; a universal SGNS-to-PMI identity; or proof that a particular attention head performs a linguistic task |
| Sentence embeddings and geometry | Li et al.; Steck et al.; Sentence Transformers documentation | Anisotropy, sentence-level pooling/geometry, limits of raw cosine similarity, metric choice and model/API-specific behavior | Universal conclusions about every embedding model or a claim that cosine similarity directly measures semantic similarity |
| Interactive and visual learning | Hugging Face BPE visualizer; Polo Club Transformer Explainer; Vizuara pedagogical review | Manipulable views, question-led exploration, source-code cross-checks and interactive forward-pass observation | Faithful production-tokenizer execution from every visualizer, generalization from GPT-2 small to all LLMs, or learning outcomes for LLM Lab without a separate study |

### Pedagogical source coverage: what each resource explains

The explanatory resources are not interchangeable. The following matrix distinguishes source content, pedagogical role and the form of metadata retained in the repository. “Extraction” means a source-local graph/route plus atomic items; an existing source review can be the appropriate representation when an extraction would duplicate claims or overstate inspected evidence.

| Resource | Distinct contribution to understanding tokenization | Representation in the repository | Evidence boundary |
|---|---|---|---|
| Andrej Karpathy, *Let's build the GPT Tokenizer* | Unicode code points → UTF-8 bytes → byte-level BPE; pair merging; learned merge ranks; regex pre-tokenization; special tokens | Existing detailed extraction: `data/extractions/andrej-karpathy-gpt-tokenizer-video.yml` | Transcript/chapter-marker reconstruction; not a full audiovisual review |
| Sebastian Raschka, Chapter 2 | Text units, vocabulary, token IDs, encode/decode; contrast between an educational tokenizer and a pretrained GPT-2 tokenizer | New extraction: `data/extractions/sebastian-raschka-llms-from-scratch-ch02.yml` | Reuses #96/#114; no new notebook execution or claim of exhaustive revision coverage |
| Hugging Face LLM Course, Chapter 6 | Three concrete tokenizer constructions (BERT/WordPiece, GPT-2/BPE, XLNet/Unigram); components, trainers, corpus iterator, encoding outputs | Dedicated pedagogical audit: `huggingface-course-tokenizer-pedagogical-audit-2026-11-19.md`; no duplicate atomic extraction | Selective section audit; living course; examples were not executed |
| Vizuara, *Tokenization from Scratch* | Teaching progression from fundamentals to inspectable notebooks/figures and a case study | New extraction: `data/extractions/vizuara-tokenization-from-scratch-bpe.yml` | Pedagogical review in #147; not a full course scan and no figure reuse rights established |
| ByteByteGo, *How LLMs See the World* | Contrastive examples involving whitespace, punctuation, numbers, code and multilingual text | New extraction: `data/extractions/bytebytego-how-llms-see-world-2025.yml` | Selective review in #147; examples are not universal tokenizer outputs or causal evidence about reasoning |
| Hugging Face Tokenizers documentation | Configurable encoding components: normalization, pre-tokenization, model, post-processing; decoding is separate | Existing implementation/documentation audit: `tokenization-implementations-huggingface-tiktoken-minbpe-2026-11.md`; no duplicate extraction | Version- and binding-specific API caveats; static documentation inspection |
| OpenAI tiktoken | Difference between educational Python BPE and production native core; regex, mergeable ranks, special-token policy, offsets and tests | Dedicated implementation audit: `tiktoken-implementation-audit-2026-11-19.md`; no duplicate generic BPE extraction | Pinned static code/test inspection; tests and benchmarks were not run |
| OpenAI GPT-2 `encoder.py` | Exact order of regex pre-tokenization, UTF-8 byte conversion, reversible byte-to-Unicode mapping and BPE merges; explains `Ġ` as byte 32 | New source record and extraction: `data/extractions/openai-gpt2-byte-level-bpe-encoder-2019.yml` | Pinned static inspection; no code execution, vocabulary/merge-file audit or tokenizer-training reproduction; Modified MIT code licence verified |
| Karpathy minbpe | Five-step progression: minimal byte-level BPE → regex pre-tokenization → pretrained merge reconstruction → special-token policy → comparison with other families | New extraction: `data/extractions/karpathy-minbpe.yml` | Pinned static inspection; tests and training were not executed |
| Google SentencePiece | Raw Unicode input, whitespace handling and the distinction between a tokenizer toolkit and its supported BPE/Unigram models | New extraction: `data/extractions/google-sentencepiece-documentation.yml` | Limited to the overview and normalization material recorded in the source audit |

The extraction records are deliberately selective. The Hugging Face course and tiktoken already have source-specific reviews whose explicit decisions caution against duplicating technical claims; those reviews remain their canonical meta-representations. The source-local graph in each extraction is an editorial reconstruction, not a claim that the external author published that graph.

### Cross-source concept spine

The sources jointly support several related but non-identical progressions:

1. **Representation:** text → Unicode code points → encoded bytes (when the tokenizer uses a byte-level base).
2. **Tokenizer pipeline:** optional normalization → pre-tokenization → segmentation model and vocabulary → post-processing; decoding is a separate reconstruction operation.
3. **Algorithm families:** subword tokenization → BPE / WordPiece / Unigram; BPE's pair-merging principle must not be conflated with Gage's byte-pair compression or every GPT tokenizer convention.
4. **Tokenizer lifecycle:** corpus selection → tokenizer training/fitting → vocabulary and merge/model parameters → encoding new text → token IDs → decoding.
5. **Model interface:** token IDs → tokenizer-compatible embedding lookup; IDs are only meaningful relative to the vocabulary and model weights they accompany.
6. **Evaluation:** token fertility / sequence length / vocabulary size → compute and context-budget effects → downstream evaluation; multilingual averages must not hide language-specific disparities.

These are projections of the knowledge graph, not one mandatory universal execution order. Corpus preparation, tokenizer fitting, ordinary encoding and model training remain distinct operations. In particular, the training corpus used to fit a tokenizer and held-out evaluation partitions must be handled according to the evaluation protocol.

## 3. Cross-source synthesis by learner question

### 3.1 What is a token, and what is the tokenizer actually doing?

**Convergence.** Karpathy, Raschka, Hugging Face and the implementation repositories all support the separation between raw text representation, tokenizer preprocessing, token vocabulary/IDs and model input. The project's distinction between Unicode code points, UTF-8 bytes, token strings and token IDs is necessary: they are different representations, not interchangeable names for the same object.

**Complementarity.**
- Karpathy's transcript-based walkthrough contributes a byte-level, implementation-oriented narrative.
- Raschka provides a compact build-from-scratch route and a concrete notebook structure.
- Hugging Face's course provides a broader comparison of BPE, WordPiece and Unigram.
- The tiktoken educational module and minbpe make algorithm steps inspectable.
- SentencePiece highlights raw-Unicode input, whitespace handling and the fact that a tokenizer library may support more than one algorithm family.

**Qualification.** Gage's 1994 algorithm is byte-pair compression. NLP subword BPE adapts the pair-merging idea to vocabulary construction and token encoding; GPT-style byte-level BPE adds tokenizer-specific conventions. The three should not be described as the same algorithm unchanged.

**Project decision.** Keep the existing division: high-level text-data overview, dedicated tokenizer-strategies deep dive, Unicode page and separate implementation examples. Do not duplicate the BPE implementation or turn the overview into a library catalogue.

### 3.2 What belongs to corpus preparation, and what belongs to tokenization?

The historical ByteByteGo/Vizuara review and the canonical corpus lesson support a useful boundary:

- Corpus-level operations act on documents or dataset partitions: collection, provenance, parsing, filtering, deduplication and split design.
- Tokenizer-level operations transform text according to a tokenizer configuration: normalization, pre-tokenization, model-specific segmentation, post-processing and decoding.
- Tokenizer fitting is a learned step and must respect evaluation boundaries; held-out text must not leak into a learned vocabulary when the goal is an unbiased held-out evaluation.
- Training examples are a later stage: sequence windows, shifted targets, packing and masks belong to their own lesson.

Deduplication and splitting interact. The project correctly avoids prescribing a universal order and explains why chunks or near-duplicates from one source should not be distributed naively across partitions.

**Project decision.** The bilingual text-data pipeline added in PR #148 is the canonical treatment. The migration adds source traceability, not another pipeline page.

### 3.3 How should tokenizer quality be measured across languages?

The studies do not measure one interchangeable quantity.

| Study | Scope and contribution | Boundary to preserve |
|---|---|---|
| Ahia et al. (2023) | Tokenization cost/utility across 22 languages in commercial API settings | Results belong to the evaluated APIs and benchmarks; they are not timeless properties of all models |
| Ali et al. (2024) | 24 tokenizer configurations and decoder-only models at 2.6B scale; tokenizer choice affected results in the studied training/evaluation setup | Five European languages, one seed, uneven task counts and protocol-specific compute estimates |
| Wegmann et al. (2025) | Task sensitivity to language variation and tokenizer/pre-tokenizer design | Reported pre-tokenizer effect is scoped to BERT-base experiments |
| Arnett et al. (2025) | ~7,000 monolingual tokenizers across 97 languages; token premiums, vocabulary and pre-tokenization effects | No language model was trained; compression results do not establish downstream LM quality |
| TokLens (2026) | Six intrinsic metrics and comparisons across tokenizer configurations/languages | Correlations are not causal evidence; intrinsic metrics and MMLU-ProX use different sample subsets |
| Catherine Arnett (2024) | A pedagogical/community article about tokenizer recycling and fertility | Article experiments are not a universal tokenizer ranking; figure rights are a separate question |

**Synthesis.** Tokenizer design can affect sequence length, cost and downstream performance in particular conditions. Yet fertility, parity, token count and compression do not collapse into a universal measure of quality. Intrinsic metrics may fail to predict downstream results, and a shorter sequence is not by itself evidence of a better model.

**Project decision.** Keep numerical study details and caveats in the advanced tokenizer-design deep dive. Keep the essential path focused on what tokenization does and why it matters.

### 3.4 What does “embedding” mean at different stages?

Bengio et al. (2003) provide an earlier neural probabilistic language-model account: a learned vector per word type is trained jointly with a conditional-probability function over a fixed context window. Their generalization argument is that similar learned features allow one observed sentence to inform a neighborhood of related sequences. This is distinct from Mikolov et al.'s CBOW/Skip-gram objectives and from contextual Transformer states. Bengio et al. explicitly note that a single point per word may not serve polysemous words well, but their proposed multiple-vector extension is future work, not an evaluated result.

Levy and Goldberg (2014) give SGNS a mathematical interpretation as implicit factorization of a shifted PMI word-context matrix. The compact equation depends on unigram negative sampling and an ideal high-rank assumption; the paper notes the 3/4-power noise distribution used by the word2vec implementation but does not fully analyze it. The paper distinguishes PMI, PPMI and SPPMI, and shows that finite-dimensional SGNS is weighted factorization rather than ordinary unweighted SVD. Its results are task-dependent and limited to the reported English-Wikipedia evaluations.

Mikolov et al. provide historical context for static word-type vectors learned from local context. A Transformer begins with an embedding lookup indexed by token ID, then transforms these vectors through layers into contextualized hidden states.

Ethayarajh's study helps explain context dependence and anisotropy in the specific ELMo/BERT/GPT-2 models evaluated. It does not imply that every model/layer behaves identically. The Rushang Chauhan article offers a high-level visual bridge across the pipeline, but the image's reuse rights remain unresolved in #156.

**Project decision.** The static-vs-contextualized distinction is already integrated in PR #152 and the bilingual embedding/contextualization pages. No second embeddings overview is justified.

### 3.5 What can cosine similarity tell us about embedding geometry?

The source set provides three complementary cautions:

1. **Ethayarajh (2019):** anisotropy affects interpretation of cosine similarity between contextualized occurrences; the study uses layer- and measure-specific baselines.
2. **Li et al. (2020):** BERT sentence embeddings can be anisotropic in the studied setup; BERT-flow is a particular post-hoc transformation, with a transductive target-split caveat.
3. **Steck et al. (2024):** cosine similarity can be non-unique under specified regularized linear factorization/autoencoder objectives; the analytic result is not a theorem about all deep LLM embeddings.

Sentence Transformers documentation further shows that cosine is not the only available metric; dot product, Euclidean and Manhattan options exist, and normalized embeddings can make dot product operationally equivalent to cosine.

**Project decision.** The current cosine-similarity page is appropriately bounded. Do not convert it into an exhaustive API catalogue or imply that a cosine score is a semantic truth value.

### 3.6 What do interactive visualizers really show?

The Hugging Face community BPE visualizer is useful as a schematic of merge operations, but its inspected implementation does not reproduce the full tokenizer pipeline (normalizer, pre-tokenizer, byte-level mapping and post-processing). It should not be treated as a faithful GPT-2 token-boundary trace.

Polo Club's Transformer Explainer offers a different and stronger complement: an interactive GPT-2-small forward pass with source files mapped to visible stages. The code audit also exposed a top-p implementation that truncates logits to the top 50 before computing cumulative probability. This is a useful implementation lesson, not an exact implementation of full-vocabulary nucleus sampling.

**Project decision.** Keep the visualizers optional and critically annotated. LLM Lab's own equations, Python examples and tests remain the source of truth for its canonical explanations.

## 4. Source routes versus LLM Lab's learner route

The source set offers several local teaching sequences, but these should not be concatenated into one mega-course.

| Learning function | Source perspectives | Canonical LLM Lab treatment | Curriculum decision |
|---|---|---|---|
| Understand text representation | Karpathy, Raschka, Hugging Face | text-data → Unicode text → tokenization strategies | Keep the overview short; send byte/Unicode detail to the dedicated page |
| Understand tokenizer construction | BPE, WordPiece, Unigram, tiktoken, minbpe, SentencePiece | tokenizer strategies + reproducible examples | Keep algorithm comparison in deep dive; no second implementation |
| Understand corpus preparation | ByteByteGo review, Raschka, corpus lesson | text-data → training examples | Keep document-level preparation separate from tokenizer internals |
| Understand token embeddings | Mikolov historical contrast, Raschka implementation | embedding-space | Explain lookup and dimensions without adding Word2Vec implementation |
| Understand contextualization | Ethayarajh, Rushang visual, Polo Club interaction | contextualized-representations → attention mechanisms | Keep the same token ID / different context explanation and causal caveats |
| Evaluate embedding similarity | Li, Steck, Sentence Transformers | cosine-similarity | Preserve model/task scope; do not teach cosine as universal semantic similarity |
| Evaluate tokenizer quality | Ahia, Ali, Wegmann, Arnett, TokLens | tokenizer-design-evaluation | Keep advanced research synthesis optional; no essential-path expansion |

The canonical route remains: text and corpus → tokenizer → token IDs → embedding lookup → positional information → contextualized hidden states. The project concept graph records semantic identities and relations; the source-local graphs/routes remain editorial reconstructions. Neither is a replacement for the other.

### 4.1 From canonical concepts to learner-facing pages

The new concept layer is useful only if each concept resolves to an appropriate explanation. This crosswalk keeps the graph connected to the existing bilingual curriculum without turning the graph itself into a second course.

| Conceptual cluster | Canonical concepts | Primary learner-facing destination | Boundary of the explanation |
|---|---|---|---|
| Text representation | `text-normalization`, `byte-level-encoding` | [Unicode text](../../site/fr/unicode-text.qmd) → [Text and data](../../site/fr/text-data.qmd) | Character encodings and byte representations precede tokenizer-specific segmentation; byte-level encoding is not a universal requirement. |
| Tokenizer and its pipeline | `tokenizer`, `tokenization`, `tokenizer-pipeline`, `pre-tokenization`, `token-post-processing`, `special-token` | [Tokenization strategies](../../site/fr/tokenization-strategies.qmd) | The page explains configurable components and their effects; it should not imply that every tokenizer uses the same stages or order. |
| Segmentation families | `subword-tokenization`, `byte-pair-encoding`, `wordpiece`, `unigram-tokenization` | [Tokenization strategies](../../site/fr/tokenization-strategies.qmd) | BPE, WordPiece and Unigram are related subword approaches, not interchangeable algorithms or universal GPT conventions. |
| Tokenizer fitting | `tokenizer-training` | [Corpus preparation](../../site/fr/corpus-preparation.qmd) + [Tokenization strategies](../../site/fr/tokenization-strategies.qmd) | Fitting vocabulary/model parameters belongs to the training-data lifecycle; it is distinct from encoding a new prompt. |
| Vocabulary and encoding | `token-vocabulary`, `token-encoding`, `token`, `token-id`, `token-decoding` | [Text and data](../../site/fr/text-data.qmd), with algorithm detail in [Tokenization strategies](../../site/fr/tokenization-strategies.qmd) | Tokens, IDs and decoded text are distinct representations. An ID is meaningful only relative to a particular vocabulary and tokenizer configuration. |
| Model hand-off | `tokenizer-compatibility`, `token-id`, `token-embedding` | [Text and data](../../site/fr/text-data.qmd) → [Embedding space](../../site/fr/embedding-space.qmd) | The tokenizer's IDs index the embedding table paired with the model weights; this is an interface constraint, not a semantic property of the integer ID. |
| Empirical evaluation | `tokenizer-evaluation`, `token-fertility`, `multilingual-tokenization` | [Designing and evaluating a tokenizer](../../site/fr/tokenizer-design-evaluation.qmd) | Fertility, sequence length, vocabulary size, system cost and downstream quality are separate measurements; none alone establishes overall quality. |

The page links above name the French source files; the corresponding English pages carry the same conceptual roles. The bilingual concept registry supplies the language-specific resource links.

**Reading graph edges correctly matters.** Structural and functional relations such as `part-of`, `produces`, `applies-to` and `contributes-to` describe different kinds of conceptual connection. They are not automatically chronological steps. Only the explicitly typed `prerequisite` relation represents a learning dependency, and even those local dependencies do not define a single total order. In particular, tokenizer training/fitting is a lifecycle operation on a training corpus; encoding a prompt is an inference-time operation. Neither should be silently folded into the other's execution sequence.

### 4.2 Evidence-aware source-to-concept mapping

The backfill also updates the provenance layer beneath the concept graph: seven existing source extractions now map their atomic items to canonical concepts, and eleven source records expose the corresponding source-level concept coverage. The source-level list summarizes a source's overall contribution; item-level mappings are a narrower, evidence-linked subset and are the preferred trail for a particular claim.

Three deliberate distinctions prevent misleading aggregation:

- **Fertility is not a synonym for token count.** Ali et al., TokLens and TokCollate define or use fertility with an explicit unit denominator. Ahia et al. compare average tokens per parallel sentence for API-cost questions; Arnett et al. use corpus token count (CTC) and token premiums. Both explicitly avoid treating whitespace-delimited fertility as a comparable cross-language measure. Those sources therefore support tokenizer evaluation and multilingual tokenization, but are not mapped to `token-fertility`.
- **Within-language variation is not crosslingual inequity.** Wegmann et al. study task-sensitive variation within English and the effect of pre-tokenizer boundaries. Their extraction maps to `pre-tokenization` and `tokenizer-evaluation`, not to `multilingual-tokenization`. This prevents the source from being used as evidence for a claim it does not test.
- **Vocabulary, IDs and evaluation remain separate concepts.** Sources are mapped to `token-vocabulary` when they inspect vocabulary construction/allocation or overlap; `token-id` is retained where the source explicitly explains the integer lookup interface. Intrinsic metrics and downstream model results map to `tokenizer-evaluation`, not to a generic claim that one tokenizer is better.

This is a provenance backfill from already-inspected source extractions and reviews, not a new source scan. It does not upgrade any source's scan status or strengthen the underlying empirical claims.

## 5. Integration decisions

| Contribution | Decision | Rationale |
|---|---|---|
| More ByteByteGo examples for whitespace, case, numbers, Unicode, multilingual text and code | already-covered | Existing EN/FR contrastive mini-lab has reproducible, version-qualified prompts |
| Vizuara question-led micro-lesson | already-covered / integrate-by-reference | Existing question-led mini-lab, BPE merge trace and optional interactive visualizer provide the useful teaching form |
| Second BPE implementation | reject for current scope | Would duplicate the trace and add maintenance without a demonstrated learning gap |
| Gage vs NLP BPE distinction | integrated | A concise bilingual historical note is present via PR #155 |
| Static Word2Vec vs Transformer embeddings | integrated | Existing bilingual embedding-space lesson via PR #152 |
| Special-token API allow-list and untrusted-input caveat | integrated | Existing bilingual tokenizer lesson via PR #151 |
| Multilingual tokenizer evaluation protocols and limitations | integrated | Advanced bilingual deep dive updated via PR #326/#332 |
| Embedding geometry and metric caveats | integrated | Existing cosine-similarity and contextualization pages reconciled via PR #333 |
| Hugging Face visualizer limitations | integrated by reference | Optional external resource is qualified via PR #168 |
| Polo Club interactive forward-pass and top-p caveat | integrated by reference | Interactive companion is source-audited via PR #186/#188 |
| Byte-level production tokenizer implementation | defer | Not required by current conceptual path; only add if a concrete Build milestone requires it |
| Negative sampling, detailed pooling, API catalogues | defer | Optional depth, not a prerequisite for the current GPT build path |
| Multimodal tokenization | defer | Outside the current text-only learning slice |

## 6. Canonical project impact — updated 2026-11-26

The tokenization backfill in PR #1696 changes the knowledge model and its source provenance, not the learner-facing curriculum.

- **Concept graph:** 21 bilingual canonical concepts were added for the tokenizer, tokenization operation and pipeline, normalization, pre-tokenization, subword families, vocabulary, IDs, encoding/decoding, special tokens, tokenizer training/compatibility and evaluation. Twenty-five typed relations connect these concepts to the existing token and embedding concepts. The additions distinguish structural, functional and pedagogical relations; they do not impose one universal tokenizer execution sequence.
- **Source graph:** five new source-local extractions and pedagogical routes were added for Raschka, Vizuara, ByteByteGo, minbpe and SentencePiece. The Hugging Face Course, Hugging Face Tokenizers and tiktoken retain their dedicated review-only representations because another atomic extraction would duplicate existing evidence or overstate the inspected scope.
- **Source-to-concept traceability:** source-level concept coverage is mapped in `data/sources.yml`, and seven existing source extractions now map individual atomic items to canonical concepts. The mapping deliberately distinguishes token fertility from tokens-per-sentence/CTC and within-language variation from crosslingual evaluation.
- **Pages:** no learner-facing page content was changed in this backfill. The existing division remains: `text-data` explains the input path at overview level; `unicode-text` handles character/byte representation; `tokenization-strategies` explains pipeline components and segmentation algorithms; `tokenizer-design-evaluation` handles empirical trade-offs; `embedding-space` explains the model-side lookup and vector representation.
- **Learning routes:** no new core route step or prerequisite was justified. The knowledge graph enriches conceptual navigation; source-local routes describe how an individual source teaches its subject and are not mandatory curriculum paths.
- **Exercises/experiments:** existing dedicated exercise pages, the contrastive tokenizer mini-lab and the BPE trace remain the canonical practical activities. The overview continues to link to practice rather than absorbing the exercise collection.
- **Build/implementation:** no new tokenizer implementation, benchmark or training run is proposed by this source backfill.
- **Generated map:** the bilingual generated map projections must include the new concepts and relations. Their tracked artifacts are regenerated as part of PR #1696 and must remain reproducible from `data/concepts.yml`.
- **Coverage snapshot:** the validated collection inventory is 32 source records, 12 extraction files and 45 atomic items. Repository-wide totals are 150 sources, 112 extraction files, 552 atomic items and 125 canonical concepts. These are inventory counts, not evidence-quality or learning-outcome metrics.
- **Visual assets:** no asset was added, removed, replaced or modified. Rights remain with #156.
- **New learner-facing pages:** none.

## 7. Provenance, validation and open work

### Existing integration evidence

- #146 — text → token pipeline and contextualized-representation companion pages.
- #148 — corpus preparation pipeline.
- #149 — tokenizer pre-processing comparisons.
- #151 — special-token handling.
- #152 — static Word2Vec vs Transformer embeddings.
- #155 — compression BPE vs NLP subword BPE vs byte-level BPE.
- #168 — community BPE visualizer implementation caveats.
- #172/#173 — Raschka Chapter 2 and Hugging Face course coverage audits.
- #186/#188 — Polo Club Transformer Explainer integration and top-p implementation caveat.
- #326/#332/#333 — TokLens and tokenizer/embedding research-source reconciliation.
- #147 — completed pedagogical comparison of Vizuara and ByteByteGo.

These are evidence pointers, not substitutes for inspecting the final repository state. PR merge state and CI evidence should be rechecked before this dossier is declared complete.

### Structured extraction progress — 2026-11-05

Five primary research papers had source-scoped atomic extraction records by the 2026-11-05 snapshot, based on direct inspection of their published PDFs:

- [Ali et al. (2024)](../../data/extractions/ali-tokenizer-choice-llm-training-2024.yml): five items covering intrinsic versus extrinsic evaluation, controlled decoder-only comparison, downstream effects, the limits of fertility/parity as proxies, and the scope of the training-compute estimate.
- [Wegmann et al. (2025)](../../data/extractions/wegmann-tokenization-language-variation-2025.yml): five items covering task-dependent robustness versus sensitivity to linguistic variation, pre-tokenizer boundaries, task-sensitive results, a task-aware proxy, and the paper's within-English scope.

**Why these two are complementary rather than duplicates.** Ali et al. evaluates tokenizer configurations across languages and measures their effects on decoder-only LMs. Wegmann et al. asks a different question: whether tokenization should preserve or suppress *within-language* variation depending on the downstream task's label semantics. The former informs multilingual efficiency and model-training trade-offs; the latter connects tokenizer design to task objectives and linguistic form. These are separate evaluation axes and should not be collapsed into a single “tokenizer fairness” claim.

- [Ethayarajh (2019)](../../data/extractions/ethayarajh-contextualized-representations-2019.yml): four items covering contextuality measures, anisotropy-adjusted baselines, layer-wise findings and the MEV bound.
- [Li et al. (2020)](../../data/extractions/li-bert-flow-sentence-embeddings-2020.yml): four items distinguishing sentence-level BERT embeddings, anisotropic geometry, BERT-flow and the target-distribution adaptation caveat.
- [Steck et al. (2024)](../../data/extractions/steck-cosine-similarity-embeddings-2024.yml): four items covering regularization-dependent geometry, non-uniqueness, uniqueness without semantic validity, and the simulated-data boundary.

**Why these three are complementary rather than duplicates.** Ethayarajh studies contextualized *word/token occurrences* across layers and defines measures that separate context-specificity from anisotropy. Li studies pooled *sentence embeddings* from BERT and proposes a particular normalizing-flow calibration. Steck gives an analytical counterexample in *regularized linear matrix-factorization models*, showing that learned cosine geometry can depend on the training objective. Together they distinguish three different levels of analysis—contextual token representations, sentence-vector distributions and objective-induced embedding geometry. None establishes a universal property of all current LLM embeddings.

**Integration decision.** Both records map to existing bilingual advanced content. No new concept, page, figure, exercise or route step is justified. The value of this backfill is inspectable evidence, explicit scope boundaries and a reusable basis for future comparisons—not more learner-facing prose.

**Evidence boundary.** The papers' main text and relevant tables/figures were inspected. Code, raw data, supplementary material and independent reproduction were not. Both source records therefore remain partially scanned; the extraction files do not imply complete source audits.

### Structured extraction progress — second research backfill

At that historical stage, two further primary papers had been converted into source-scoped extraction records, bringing the collection to **eight structured extractions** (Karpathy plus seven research papers). The later 2026-11-26 backfill adds five pedagogical extractions; the current total is **12**, as reported in the header.

- [Arnett et al. (2025)](../../data/extractions/arnett-explaining-mitigating-crosslingual-tokenizer-inequities-2025.yml): five atomic items covering token premium/CTC measurement, controlled monolingual tokenizer design, language-feature and whitespace effects, language-specific vocabulary sizing, and SuperBPE with its measured-versus-estimated boundaries.
- [Chiu (2026), TokLens](../../data/extractions/chiu-toklens-acl-srw-2026.yml): six atomic items covering the six intrinsic metrics, benchmark/sample design, the English null result, multilingual mixed-effects associations, the Qwen2.5 family analysis, and complementarity with Qtok.

**The three multilingual studies now form a useful evaluation matrix rather than one undifferentiated “fairness” topic.**

| Study | Primary unit / design | What it can support | What it cannot support |
|---|---|---|---|
| Ali et al. (2024) | Controlled decoder-only LM training under selected tokenizer configurations | Downstream effects under a matched training-compute design | A universal tokenizer ranking across languages and tasks |
| Arnett et al. (2025) | Approximately 7,000 monolingual tokenizers across 97 languages; CTC on parallel FLORES text | Language-linked compression differences and tokenizer-design interventions | Downstream LM quality: no LMs were trained with these tokenizers |
| Wegmann et al. (2025) | Within-English linguistic variation and task-dependent sensitivity | Why tokenization should be evaluated against label semantics and task objective | Crosslingual inequity or multilingual compression claims |
| TokLens (Chiu, 2026) | 24 existing tokenizers across 15 languages, then smaller benchmark-overlap analyses | A multi-metric audit framework and scoped observational associations with multilingual scores | Causal attribution to tokenizer quality independent of pretraining data |

**A particularly important metric distinction:** Arnett et al. use corpus token count on parallel FLORES material to compare content-matched compression; TokLens parity uses tokens-per-character on native, non-parallel Wikipedia corpora with a shared character budget. Their denominators and corpus designs differ. They should not be merged into one parity statistic. TokLens fertility/STRR also use whitespace units, which are not linguistic words for Chinese, Japanese and Thai. The detailed extraction records preserve these protocol boundaries.

**Integration decision.** No new canonical concept, learner-facing page, visual asset or route step is proposed. The advanced tokenizer-evaluation lesson already contains the relevant high-level findings. The added value is a machine-readable evidence layer that makes protocols, denominators, results and limitations directly comparable. In particular:
- Arnett's optimal-vocabulary result counters the simplistic assumption that uniformly increasing vocabulary size removes crosslingual token premiums.
- Arnett's SuperBPE results are not equivalent to a proven downstream-model improvement; the paper did not train LMs and some optimal-SuperBPE results are estimated rather than trained.
- TokLens' English benchmark null result and multilingual associations are not contradictory: they concern different benchmark/language subsets, with different statistical power and controls.
- TokLens and Qtok are complementary at different levels: corpus-run output metrics versus vocabulary-entry composition/allocation.

**Evidence boundary.** The published PDFs and selected figures/tables/appendices were inspected. The TokLens repository README and Arnett's linked project destination were identified, but code, raw data and tokenizer artifacts were not executed or independently audited. Both sources remain partially scanned.

### Structured extraction progress — API cost and accessibility perspective

- [Ahia et al. (2023)](../../data/extractions/ahia-do-all-languages-cost-the-same-2023.yml): six atomic items covering token-count billing, controlled byte-level BPE comparisons, estimated API cost disparities, context-window/few-shot utility, socio-economic correlations and reproducibility limits.

**Why this source adds a distinct perspective.** The previous studies primarily measure tokenizer compression, linguistic-form sensitivity or statistical associations with benchmark performance. Ahia et al. traces tokenization to the *user-facing consequences* of a fixed per-token API: higher token counts can increase historical API usage costs and reduce the number of in-context examples or the amount of source text that fits in a fixed context window. It also relates language-level cost and utility patterns to country-level HDI proxies.

This contribution should be used with strict boundaries:
- The reported cost ratios are based on 2023 model/API conditions and are not current price estimates.
- The context-window experiment is tied to historical ChatGPT and BLOOMZ API limits; BLOOMZ's weak few-shot behaviour and truncation are separate confounds.
- The socio-economic analysis is ecological: a country-level HDI proxy is associated with language-level observations, not evidence about every individual speaker or a causal effect.
- FLORES-200 is translated text; the paper uses CC100 as a proxy for unavailable ChatGPT training-language statistics.

**Integration decision.** This adds a meaningful social-accessibility lens to the source compilation, but no new canonical concept or learner route is required. The existing advanced tokenizer-evaluation page is the appropriate reference point. A future optional lab could combine parallel text, a tokenizer, a fixed context budget and a per-token price assumption to let learners quantify how sequence length propagates into cost and few-shot capacity; that is a candidate experiment, not an approved page change.

**Evidence boundary.** The full main paper and main figures/tables were inspected. The linked repository, raw evaluation data and API/model snapshots were not independently audited or executed. The source remains partially scanned.

### Structured extraction progress — static word-vector foundations

#### Bengio et al. (2003)

- [Bengio, Ducharme, Vincent & Jauvin (2003)](../../data/extractions/bengio-et-al-neural-probabilistic-language-model-2003.yml): three atomic items covering distributed-feature generalization, joint representation/predictor learning, and the authors' single-vector polysemy limitation.

**Why this source remains useful.** It supplies an earlier neural probabilistic language-model account of distributed word representations: the word-feature table and conditional predictor are learned jointly, and similar feature vectors support generalization beyond exact n-gram matches. This is distinct from the CBOW/Skip-gram objectives of Word2Vec. The authors' polysemy caveat is explicit, but their proposed multiple-vector extension is not evaluated. The source is already linked in both Deepen pages; no second explanation is added to the Understand preview.

**Evidence boundary.** The full 19-page JMLR PDF was inspected, including the model formulation, experimental protocol, conclusion and references; Figure 1 was inspected in the rendered PDF. No figure was copied, and no code or experiment was reproduced. Related precursor/follow-up papers were not scanned, so the source remains partially scanned.

#### Levy & Goldberg (2014)

- [Levy & Goldberg (2014)](../../data/extractions/levy-goldberg-sgns-implicit-matrix-factorization-2014.yml): four atomic items covering the shifted-PMI derivation, the negative-sampling distribution assumption, PMI/PPMI/SPPMI distinctions, and weighted factorization/task boundaries.

**Why this source remains useful.** It connects the SGNS training objective to explicit word-context association statistics, but only under stated assumptions. The optional Deepen subsection preserves the distinction between PMI and mutual information, between PPMI and SPPMI, and between implicit SGNS factorization and explicit SPPMI construction. The general noise-distribution formula is labelled as an algebraic extension of the paper's local objective; the 3/4-power variant is not presented as fully derived or experimentally validated by this paper.

**Evidence boundary.** The full 9-page NeurIPS PDF text was inspected, including equations (1)–(13), Tables 1–2 and the experimental protocol. The PDF screenshot endpoint did not expose figure/table image bytes, so visuals were not visually inspected. The linked word2vecf implementation was not retrieved or executed and no experiment was reproduced. The source remains partially scanned.

#### Mikolov et al. (2013)

- [Mikolov et al. (2013)](../../data/extractions/mikolov-word2vec-2013.yml): five atomic items covering the log-linear architecture, CBOW, Skip-gram, hierarchical softmax and the limits of the analogy benchmark.

**Why this source remains useful despite the existing lesson.** The bilingual embedding-space page already explains the essential static-versus-contextual distinction and gives the CBOW/Skip-gram mental models. The source extraction preserves additional historical details without duplicating that learner-facing explanation:
- CBOW averages shared context projections and predicts the middle word; the original experiment uses both left and right context.
- Skip-gram predicts surrounding words from a centre word and samples a variable context radius.
- The inspected paper describes hierarchical softmax with a Huffman tree. It should not be casually described as the negative-sampling paper: negative sampling is associated with later word2vec follow-up work.
- The analogy benchmark is a specific exact-match, single-token evaluation; it does not establish that vector arithmetic is a universal model of semantics.

**Integration decision.** No new page or route step is warranted. The existing historical paragraph in the embedding-space lesson remains the right level for the core path. The extraction provides an evidence-backed source for optional detail and prevents the common conflation of the original CBOW/Skip-gram paper with later word2vec implementation variants.

**Evidence boundary.** The full arXiv v3 PDF and main architecture/evaluation figures and tables were inspected. The historical code and pretrained vectors were not retrieved or executed; the negative-sampling follow-up was not scanned. The source remains partially scanned.

### Method-transfer validation

The source-to-knowledge workflow has now been retrospectively assessed against this broader collection. The [transfer-validation report](../source-syntheses/tokenization-embeddings-method-transfer-validation-2026-11.md) records the current catalogue/extraction baseline, what transfers from the Q/K/V calibration case, the limitations exposed, and the next validation gates. This is documentation/synthesis evidence, not browser, rights or learner-outcome validation.

### Remaining migration tasks

1. Continue only where an already-audited source has a distinct, evidence-backed contribution not yet represented in the collection. Do not create extraction records solely to increase coverage counts.
2. Reconcile whether a separate Vizuara embeddings resource exists and recover its exact identity only from historical evidence; the currently registered ByteByteGo/Vizuara resources already have canonical URLs.
3. Add source-specific review records only where a durable review cannot be represented adequately by this dossier and migration map.
4. Keep asset rights verification in #156 and deferred browser review in #320/#329.
5. Re-run catalogue/extraction validation and the bilingual Quarto workflow after extraction files and any generated projections are added.

### Final assessment

The source collection reinforces and qualifies the existing curriculum more than it expands it. Its strongest added value is a structured comparison of tokenizer design and multilingual evaluation, a precise distinction between static and contextual representations, and methodological caveats around embedding geometry and interactive visualizers. The right outcome is a traceable compilation of perspectives, not a larger sequence of overlapping lessons.


## 8. Implementation audit — Hugging Face, tiktoken, minbpe and GPT-2 (2026-11-18; GPT-2 follow-up 2026-12-15)

The targeted static review is recorded in [Hugging Face / tiktoken / minbpe implementation audit](tokenization-implementations-huggingface-tiktoken-minbpe-2026-11.md). Its main distinction is between the configurable Hugging Face pipeline, tiktoken's production-oriented native BPE core plus educational Python module, and minbpe's readable Basic/Regex/GPT4 variants. The review inspected pinned repository revisions for tiktoken and minbpe; the Hugging Face published `latest` documentation remains mutable. No code was executed, no benchmark was run, and no compatibility claim was experimentally reproduced.

A separate pinned review of [OpenAI's original GPT-2 encoder](https://github.com/openai/gpt-2/blob/9b63575ef42771a015060c964af2c3da4cf7c8ab/src/encoder.py) adds the exact implementation order: regex pre-tokenization, UTF-8 conversion, reversible mapping of all 256 byte values to Unicode symbols, then BPE merges within each regex piece. It explains `Ġ` as the mapping for byte 32 (space). The repository is archived and exposes encoding/decoding with fixed merge ranks, not the tokenizer-training run. Its Modified MIT code licence was verified at the pinned revision; the code was not executed and the vocabulary/merge assets were not independently inspected.

**Disposition:** no additional extraction is warranted for the already-reviewed Hugging Face, tiktoken and minbpe resources. The original GPT-2 encoder is a separate primary implementation source, so its focused extraction is justified by the exact byte-mapping and operation-order evidence missing from the existing summaries. No code was executed, no benchmark was run, and no compatibility claim was experimentally reproduced.

**Graph links:** keep the canonical concept chain unchanged: `token` is linked to the bilingual tokenization pages; `token-embedding` is linked to the bilingual embedding-space pages; the computational graph connects `token-ids` → `token-context` → `embedding-lookup` → `token-embeddings`. The `token-ids` node now also links to the bilingual tokenization-strategies pages. No new scientific relation or concept is inferred from implementation code.


### Hugging Face documentation qualification (2026-11-18)

The expanded primary documentation audit is recorded in [the implementation comparison](tokenization-implementations-huggingface-tiktoken-minbpe-2026-11.md). At the inspected Tokenizers documentation commit, the `rc0` bindings expose a narrower surface than the conceptual pipeline guide might suggest: load/encode/decode are supported, while component authoring, editing, saving and training are not exposed. The API reference also marks several `Encoding` and `Tokenizer` properties as unavailable in `rc0`. The quicktour's `offsets` example conflicts with the API reference's availability note; its Python and Rust examples also use different index units (Unicode character positions versus UTF-8 byte offsets). Keep this as a version-specific documentation/API caveat, not a general statement about all Hugging Face Tokenizers releases. No code was run.


## 9. Editorial architecture and page-by-page synthesis — 2026-11-26

This section connects the source synthesis to the current bilingual learner-facing architecture. It is an editorial disposition of the existing evidence, not a new source scan or a claim that the proposed page edits have already been implemented.

### 9.1 Readiness: ingestion and knowledge modelling

The collection is sufficiently modelled to support editorial integration:

- 32 explicit source memberships in `tokenization-embeddings`;
- 12 extraction files and 45 atomic items;
- 21 new bilingual concepts and 25 typed conceptual relations;
- five pedagogical source models (Raschka, Vizuara, ByteByteGo, minbpe and SentencePiece);
- seven existing extractions enriched and conceptual coverage reconciled for 11 sources.

The matrix and source-family synthesis in this dossier remain the canonical comparison. Existing source reviews are the right representation where a new extraction would duplicate claims or overstate inspection depth. Inventory counts do not measure source completeness, evidence strength, pedagogical quality or learner outcomes.

**Readiness decision:** do not restart broad ingestion, create a parallel registry, or create extraction records to meet a numeric target. Continue source work only for a concrete unresolved claim, an independently useful contribution or a testable implementation question. The remaining evidence tasks are listed in §9.5.

### 9.2 Canonical page architecture

Keep the existing page set. No full page merge, deletion or new concept page is justified by this audit.

| Page | Canonical responsibility | Editorial disposition |
|---|---|---|
| `text-data` (Understand, FR/EN) | Essential model: text → tokens → vocabulary/IDs → embedding lookup | Keep as the approximately 15-minute core lesson. Preserve the worked French GPT-2 example `C'est une bonne situation, ça, scribe ?` and its controlled comparison (GPT-2: 15 tokens; `cl100k_base`: 11), the distinction token/ID/embedding/contextual representation, and tokenizer–vocabulary/configuration–weights compatibility. Clarify context budget, system compute/latency and downstream quality as separate consequences. |
| `tokenization-and-tokenizers` (Deepen hub, FR/EN) | Domain map, conceptual orientation and routes into specialist material | Keep as a hub, not a glossary or a second mandatory Understand step. It distinguishes fixed-tokenizer encoding from tokenizer construction/fitting and routes readers by question. |
| `unicode-text` (Deepen child, FR/EN) | Unicode code points, UTF-8 bytes, graphemes and normalization | Keep as a compact, distinct foundation. Do not mechanically merge it into algorithm explanations. |
| `tokenization-strategies` (Deepen child, FR/EN) | Token units/granularity, tokenizer pipeline, normalization/pre-tokenization, BPE, WordPiece and Unigram | Keep as the canonical mechanism page. Remove the duplicated full GPT-2/`cl100k_base` comparison table in favour of a link to the canonical worked example in `text-data`; retain compatibility anchors until inbound links are audited. Move the offsets/alignment discussion later in the page as an applied API topic, not a separate concept/page. |
| `tokenizer-design-evaluation` (Deepen child, FR/EN) | Vocabulary size, compression/length, intrinsic metrics, system costs, downstream evidence and multilingual evaluation | Keep as the canonical advanced evaluation page. Reorganize around the decision question and evidence protocol; consolidate repeated bibliographies and move mechanism-focused resources to `tokenization-strategies`. Preserve scientific results, figures, citations and rights-tracking. |
| `corpus-preparation` (Build companion) | Corpus provenance, filtering, deduplication, contamination, splits and tokenizer fitting | Keep classified as Build, linked from the hub but not made a Deepen child. |
| `training-examples` (Build companion) | IDs → input/target examples, shifts, teacher forcing, windows, packing, padding and masks | Keep as a separate Build step; do not conflate training-example construction with tokenization. |

The hub's three hierarchical Deepen children are `unicode-text`, `tokenization-strategies` and `tokenizer-design-evaluation`. The two Build companions remain linked extensions, not children in the Deepen hierarchy.

### 9.3 Content disposition and conceptual boundaries

**Understand — retain the essential thread**

- Text is converted into an ordered sequence of discrete tokens; a token is not necessarily a word and may include whitespace or punctuation.
- The vocabulary maps token strings to integer IDs. An ID is a local index, not a magnitude or semantic representation.
- IDs select initial vectors through the model's embedding table; this lookup is distinct from later contextualization.
- Token boundaries and IDs depend on the tokenizer, vocabulary, configuration and version. IDs are not portable across vocabularies; tokenizer and model weights must agree.
- Keep one early, resolved example with visible spaces and punctuation, plus the controlled tokenizer contrast. The same worked example should lead into the embeddings page.
- Explain that longer token sequences affect context budget and system cost, but token count alone is not a quality metric.

**Understand — condense or redirect the supplement**

- Replace or relocate the broad Unicode → Transformer → contextualized-representations diagram: it exceeds the immediate lesson result (text → IDs → initial vectors). Move it to the general architecture page only if it has a clear function there; otherwise use a simpler navigation cue to embeddings, position and contextualization.
- Condense “two uses, two routes” to a short transition toward the existing Build pages; the hub already owns the distinction between encoding and tokenizer fitting.
- Remove the unrelated `llm-evolution#tool-using-systems` link from the tokenizer deepening list.
- Keep direct links to Unicode, tokenization strategies and embeddings.
- State briefly that normalization, pre-tokenization, vocabulary, special-token and decoding conventions belong to the concrete tokenizer/checkpoint contract; explain them in Deepen.

**Deepen — preserve detail while reducing duplication**

- In `tokenization-strategies`, retain the worked BPE explanation, algorithm distinctions and concrete pipeline cases. Remove only the repeated tokenizer-comparison table; link to the canonical Understand example instead. Keep case, whitespace, Unicode, numbers, code and emoji as discriminating test cases, while rationalizing repeated explanations.
- Correct the composed/decomposed Unicode example's destination to `unicode-text`.
- Keep offsets/alignment material, but place it after algorithm explanations and examples under an applied heading such as “Alignment in practice”. Offsets currently describe API alignment/output behaviour, not an autonomous canonical concept.
- Keep tokenizer training versus encoding distinct. The hub owns the high-level conceptual distinction; `corpus-preparation` owns the Build procedure. The strategies page should explain only the relationship between learned vocabulary/merge rules and later encoding.
- In `tokenizer-design-evaluation`, retain empirical evidence and its protocol limits. Consolidate repeated research references into one thematic bibliography; each entry should state the question, contribution and limitation. Move BPE explainers, algorithm videos, visualizers, implementation tutorials and the Hugging Face pipeline illustration to `tokenization-strategies`, preserving provenance and the #156 asset-rights follow-up.

**Conceptual boundaries that must survive editing**

1. Unicode representation (code points and UTF-8 bytes) is not tokenization.
2. A tokenizer pipeline may include normalization → pre-tokenization → segmentation/model and vocabulary → post-processing; components and order depend on the implementation.
3. Tokenizer training/fitting learns vocabulary and rules from a corpus. It is neither ordinary prompt encoding nor LLM weight training.
4. Encoding applies a fixed tokenizer and returns IDs. Decoding follows that tokenizer's conventions.
5. IDs index both input embeddings and output classes, but are local to a vocabulary/checkpoint contract.
6. Training-example construction follows tokenization and belongs to Build.
7. Intrinsic tokenizer metrics, system costs and downstream task quality are different evaluation dimensions.
8. Crosslingual versus multilingual evaluation, and within-language variation versus between-language disparity, must not be collapsed into one claim.

### 9.4 Knowledge graph and metadata constraints

- Reuse the existing canonical concepts, domains, metadata, page map and graph exports; do not create a parallel taxonomy.
- Link each concept only to pages that actually teach it. Distinguish semantic relations, computational dependencies and pedagogical prerequisites.
- Do not promote offsets to a standalone concept unless an independent learning objective for token↔text alignment is established.
- Keep page-level metadata machine-readable and out of rendered lesson prose.
- Preserve the separation of Understand, Build, Deepen and Practice. Exercises remain on dedicated Practice pages.
- Keep FR/EN content equivalent in learning outcomes, examples and navigation, while allowing language-appropriate surface text.

### 9.5 Remaining work — ordered and evidence-aware

The ingestion/model layer is ready; the remaining work is primarily editorial integration and validation.

1. **Finalize `text-data` (Understand; #1492).** Apply the keep/condense/redirect decisions in §9.3 to both languages. Check the early worked example, encode/decode round trip, tokenizer/checkpoint contract, separate context/cost/quality consequences, same-ID transition into embeddings, supplement links and compatibility anchors. Then validate rendered FR/EN output, trace and metadata on the delivered commit. Measure the approximately 15-minute reading target with the existing learner pilot; word count alone is not validation.
2. **Reorganize `tokenization-strategies` (coordinated by #1698 and source follow-through #1319).** Remove the duplicated comparison table only after auditing incoming links and preserving old anchors as needed. Move offsets later; correct the Unicode link; transfer mechanism resources from the evaluation page with their citations, URLs and rights notes. Preserve the worked algorithm explanations and avoid shortening that loses technical distinctions.
3. **Reorganize `tokenizer-design-evaluation` (#1667).** Validate the narrative opening and the order: decision question → vocabulary/budget → reproducible protocol → intrinsic measures with denominators → system costs → downstream evidence → linguistic/multilingual effects → no-single-metric synthesis. Consolidate the bibliography and move mechanism resources without dropping evidence or figures.
4. **Verify the hub and Build boundaries.** Confirm the three Deepen children and that `corpus-preparation` / `training-examples` remain Build companions. Verify routes, reciprocal links, page metadata, cards, generated map and graph exports.
5. **Run final integration checks.** On the actual delivery SHA, run targeted source/concept/relationship validation, Python tests relevant to the changed material, Quarto FR/EN rendering, local-link and anchor checks, and browser checks at narrow/mobile and desktop widths. Test keyboard navigation and visible focus; keep automated checks distinct from manual accessibility review.
6. **Validate learning separately from rendering.** Use the existing learner pilot to test whether a reader can explain text → tokens → IDs → embeddings, identify why IDs are tokenizer-local, distinguish tokenizer fitting from encoding, and find the appropriate Deepen page without being led. Record observed outcomes rather than inferring them from a successful build.
7. **Keep experiments conditional.** Execute selected SentencePiece upstream tests and/or a cross-library behavioural comparison only if the unresolved question has a distinct pedagogical or compatibility payoff. Pin versions, specify discriminating cases and expected outputs, and report actual execution. Static inspection, CI and example tests are not experimental equivalence evidence.

**Recommended execution order:** complete and validate `text-data`; then reorganize `tokenization-strategies` and `tokenizer-design-evaluation` as one coordinated Deepen editorial lot; finish with hub/graph/render/accessibility and learner checks. Do not create a page per algorithm, a new workflow per concept, or another ingestion infrastructure layer.

### 9.6 Ownership and coordination

- [#1698](https://github.com/JM-Brun/llm-lab/issues/1698) owns the cross-page Understand/Deepen architecture and sequencing.
- [#1492](https://github.com/JM-Brun/llm-lab/issues/1492) owns the Understand `text-data` implementation and learner-facing validation.
- [#1667](https://github.com/JM-Brun/llm-lab/issues/1667) owns the advanced tokenizer evaluation narrative and its evidence.
- [#1319](https://github.com/JM-Brun/llm-lab/issues/1319) owns source evidence, extraction follow-through, selected upstream tests and graph/source reconciliation.
- [#156](https://github.com/JM-Brun/llm-lab/issues/156) continues to own asset-level rights verification.

This dossier is the shared editorial reference. The issues track implementation and validation; they should link here rather than reproduce the full matrix independently.


### 9.7 Embedding-space — page-by-page synthesis and implementation decisions

The embedding work has a different editorial shape from tokenizer construction: the core lesson is intentionally narrow, while the historical, geometric and task-oriented comparisons belong to Deepen. The source audit is sufficiently mature to support this division; the remaining work is selective integration and validation, not another broad source scan.

#### Source evidence and its limits

The Hesam Sheikh Hessani tutorial is represented by:
- catalogue record \`hesam-sheikh-hessani-llm-embeddings-explained-2025\` (partially scanned; integration status remains partial; licence unknown; text and figures link-only);
- five atomic items in \`data/extractions/hesam-sheikh-hessani-llm-embeddings-explained-2025.yml\`;
- a source-specific review in \`hesam-sheikh-hessani-llm-embeddings-explained-2026-11.md\`.

The extraction's source-local graph and teaching route are editorial reconstructions, not author-published canonical structures. Its useful contribution is the visual bridge from a real model's input table to cosine neighbours and a token graph. The static code inspection identified important implementation risks: checkpoint-specific dimensions, tokenizer/model vocabulary mismatch after adding a special token, decoding/re-tokenizing to recover IDs, string-based graph node identity, and loss of direction when top-k neighbours are rendered as an undirected graph.

The live atlas has not been operated and the implementation has not been executed. No checkpoint-level result, benchmark, responsive usability result or learner outcome is claimed. The earlier \`llm-mechanics\` repository and the Space-linked \`primer-llm-embeddings\` repository are distinct; only the latter's relevant source paths were inspected statically.

The source record has no explicit \`collections\` assignment in the current catalogue. Under the membership contract in #1306, thematic tags and page links are not grounds to infer membership. It is therefore used here as a related source and is not added to the validated \`tokenization-embeddings\` collection count.

#### Canonical page responsibilities

| Destination | Owns | Keep out |
|---|---|---|
| \`site/{fr,en}/embedding-space.qmd\` — Understand | Token ID as vocabulary-local row address; lookup \(E_{i,:}\); matrix shape \(V\times d\); distinction between row index and vector; same ID → same initial lookup; concise explanation that \(E\) is learned | Word2Vec history, TF-IDF, general embedding taxonomy, cosine theory, sentence retrieval, atlas implementation |
| \`site/{fr,en}/gpt-model-walkthrough.qmd\` — Build | Tensor shapes and actual lookup in the GPT implementation; parameter table in the forward pass; code-level relation to model weights and training | A second conceptual overview or a separate generic embedding implementation |
| \`site/{fr,en}/embeddings-deep-dive.qmd\` — Deepen | Sparse/dense families; TF-IDF vs learned word vectors; Word2Vec; contextual, sentence/document and multimodal representations; learning objectives; task-dependent quality; evaluation and non-LLM applications | Re-teaching the row-address mechanism at the same level of detail as Understand |
| \`site/{fr,en}/cosine-similarity.qmd\` — Deepen | Dot product, Euclidean distance, cosine, normalization, anisotropy, hubness, metric choice and limits of semantic interpretation | A general history of embedding families or claims that cosine is a universal semantic score |
| \`site/{fr,en}/linearite-embeddings.qmd\` — Deepen | Linear representation, decodability, functional use, probes, superposition and counterexamples | A synonym for geometric proximity or a claim that all concepts are linearly encoded |
| \`site/{fr,en}/contextualized-representations.qmd\` — Understand | How later network computation turns initial lookups into position- and context-dependent states | Sentence/document embedding methods or a second explanation of the embedding-table lookup |
| \`site/{fr,en}/exercises/embedding-space.qmd\` — Practice | Self-check questions, active-recall cards, the tiny NumPy table, and the distinct Apple Embedding Atlas exploration | New theory that belongs in the lesson or an assertion that the Hesam atlas has been reproduced |

The Apple Embedding Atlas activity in the Practice page is a separate tool and activity from Hesam's DeepSeek token atlas. Do not conflate their data, implementation or evidence.

#### Cross-source synthesis: what should survive in the learner-facing material?

1. **Identity before geometry.** Raschka's implementation-oriented route and the Hesam case study both support direct lookup by token ID. Preserve IDs as canonical row identity; decoded strings are labels, not a safe key for recovering rows.
2. **Static lookup before contextualization.** The input table maps a fixed ID to an initial vector. Context-dependent hidden states are produced later by the network. Sentence/document vectors are a further, task-specific representation.
3. **Objective before interpretation.** Mikolov's static word-vector work, contextual representation research and sentence-embedding methods optimize different objectives over different objects. Do not collapse them into a single chronological ladder or one interchangeable geometry.
4. **Metric before neighbour claim.** A nearest-neighbour result is conditional on checkpoint, representation source/layer, normalization, metric, \(k\), candidate set and self-neighbour policy. It does not establish synonymy, substitutability or retrieval quality.
5. **Projection before visual conclusion.** PCA/t-SNE/UMAP and graph layouts are derived views. Their visible clusters and edges do not certify the original high-dimensional distances or a semantic ontology.
6. **Evaluation before quality claim.** Intrinsic geometry, downstream task performance, robustness, coverage and operational cost are separate evaluation dimensions.

#### Metadata and graph decisions

- Reuse the existing canonical \`token-embedding\` concept (importance \`core\`, domains \`text-tokenization\` and \`mathematical-tools-geometry\`) and \`contextualized-representation\`; do not create a generic \`embedding-space\` concept merely to mirror the page title.
- Keep the page's editorial tags as \`type:concept-lesson\`, \`destination:understand\`, \`topic:embedding-space\`, \`level:core\`, language and publication status. The concept's multiple domains do not justify forcing a single page-level domain.
- Preserve the page-map distinction between \`suggested_route\`, \`hierarchy\` and \`related\`. The route remains \`text-data → embedding-space → positional-encoding\`; cosine similarity and linearity remain optional Deepen children, not mandatory intermediate steps.
- Keep source-local \`src-*\` nodes, canonical concepts, computational operations, page navigation and guided-route stages as separate structures. Promote no source-local edge automatically.
- Keep revision support on the Understand page concise; place the active-recall cards with the existing Practice questions rather than adding a second visible revision panel to the lesson.

#### Remaining work, ordered by evidence value

1. **Review the bilingual page diff and rendered trace.** Confirm the worked GPT-2 token ID agrees with the upstream Text and data example in both languages (the FR prefix's final token is ID 5633; the EN prefix's final token is ID 30). Confirm the toy sequence remains explicitly synthetic and does not imply tokenizer universality.
2. **Validate the learning statement.** Check that the concise note about \(E\) being learned is aligned with the Build implementation and the loss/gradient lessons; do not imply that the tokenizer learns embedding values.
3. **Validate Practice parity.** Check all five FR/EN recall cards, their answer reveals, the existing NumPy example and the Apple Atlas activity; keep the cards as recall aids, not substitutes for applied exercises.
4. **Check Deepen boundaries.** Ensure the broad taxonomy, cosine geometry and linearity questions remain in their existing pages, with reciprocal links and no duplicate core lesson.
5. **Run source/metadata and concept validators, Python tests for embedding inspection, full bilingual Quarto render, local-link/anchor checks and the existing browser suite.** Report each check separately; do not infer visual accessibility or learning outcomes from a successful build.
6. **If a real-checkpoint lab is later justified**, pin model and tokenizer revisions, library versions, dtype/device, matrix shape, normalization, candidate and top-k policies; preserve IDs end-to-end; execute the code and inspect the live atlas before claiming reproducibility. This remains optional and does not block the conceptual lesson.

**Decision:** keep the current core route and page boundaries. The immediate learner-facing change is limited to making the learned status of the embedding table explicit and adding short recall cards to the existing Practice page. No new concept, page, route, source collection, workflow or model-download dependency is warranted.


### 9.8 Validation snapshot after the first CI run

The first CI run on the original branch revision completed 832 tests successfully and failed only the two locale variants of \`test_map_artifacts_freshness.py\`. Both failures identified the same deterministic omission: the newly authored Practice heading (\`Cartes de révision\` / \`Recall cards\`) was absent from the corresponding generated \`section_headings\` arrays.

The bilingual Quarto site/browser audit completed successfully on that revision. Python quality and domain checks also passed (25 steps); secret scanning passed.

The two generated map records have since been updated to include the new heading. The branch was rebased onto the current \`main\` commit to retain the intervening text-data and learning-page-workflow changes. The map update was applied as the exact one-item delta indicated by the failing test output; the generator itself could not be executed in the available environment. Therefore:
- the stale-artifact discrepancy identified by CI has been corrected in both tracked files;
- the generator command remains the authoritative reproducibility check;
- a fresh CI run on the final rebased head is still required before merge;
- no claim is made that the final revision has passed CI or that a learner pilot has been performed.

The first failure was not caused by the embedding lookup explanation, its exercises, or the Python quality checks. It was a generated-navigation freshness issue introduced by the new Practice heading.


### 9.9 Cross-page transition audit: text → lookup → position → context

A targeted review of the French and English pages confirms that the conceptual hand-offs are coherent and that the route should remain unchanged.

| Step | What the learner should carry forward | Boundary to preserve |
|---|---|---|
| \`text-data\` → \`embedding-space\` | The tokenizer-specific final GPT-2 token ID (FR example: \`5633\`) identifies a row in the matching model's embedding table. | The ID is meaningful only with the matching tokenizer/vocabulary; it is not a vector or a portable semantic number. |
| \`embedding-space\` → \`positional-encoding\` | A token ID retrieves an initial vector; repeated occurrences of the same ID retrieve the same row at fixed parameters. | The lookup itself does not encode sequence position or mix neighbouring-token information. |
| \`positional-encoding\` → \`contextualized-representations\` | The architecture must account for order; absolute embeddings and relative mechanisms are distinct choices. | RoPE rotates projected queries and keys inside attention; it is not a universal position vector added to the token lookup. |
| \`contextualized-representations\` → Transformer details | Later blocks produce states dependent on the accessible context and the architecture's position mechanism. | The same initial lookup does not imply identical contextualized states. |

The route is pedagogical, not a claim that every architecture has a standalone positional-encoding layer between lookup and the Transformer. The contextualized-representations page correctly qualifies this: position handling is architecture-dependent, and RoPE is injected inside attention. Its numbered pipeline has also been revised so the position-handling step no longer reads as a universal operation before the Transformer blocks: it now states that position is handled either in the input representation or inside attention.

The audit found one stale cross-page exercise destination in both embedding-space lessons. It pointed to the old page-specific text-data exercise anchor, while the current text-data lesson and the canonical lookup exercise use \`exercises-text-data.qmd#ex-text-data-embedding-lookup\`. The FR and EN links have been aligned to that destination. The exercise exists in both locale collections and its preparation section links back to the embedding-space lesson.

No new route edge, concept, prerequisite or page is justified by this audit. The existing sequence and page ownership remain appropriate.

**Remaining validation:** run the fresh CI on the final PR head; confirm the map generator reproduces both committed map files; and verify the corrected exercise anchors in the rendered bilingual site. This source-level review does not replace browser inspection or a learner pilot.


### 9.10 Architecture-neutral statement about repeated lookup rows

The bilingual matrix explanation originally said that repeated IDs produce identical rows before positional information is “added”. That wording could imply that every architecture adds a positional vector directly to the token embedding. It is not architecture-neutral: RoPE acts on projected queries and keys inside attention, and relative biases can modify attention scores without adding a vector to the lookup.

The FR and EN statements now say that repeated IDs yield identical rows of the initial lookup matrix before any architecture-specific position-dependent processing. This preserves the mathematical claim while leaving the location and form of positional handling to the positional-encoding lesson.


### 9.11 Revision-support metadata parity

The bilingual lesson front matter already declares the stable \`revision-summary\` anchor and describes the recall support. After adding five active-recall cards to the dedicated Practice pages, the FR/EN \`revision_support\` notes were updated to mention those cards alongside the three answered lesson questions and the guided exploration. The metadata now describes the actual support available without moving cards or exercises back into the main lesson.



### 9.12 Page-level diversity pilot — tokenization strategies (2026-11-30)

**Selected page pair:** `site/{fr,en}/tokenization-strategies.qmd`. This is a deliberate extension from the initial Understand-only pilot perimeter to a Deepen page: its source set includes primary papers, official documentation, implementation repositories, courses, tutorials, blogs and visualizers. The purpose is to test the diversity protocol against a substantially different corpus, not to declare the wider Deepen area audited.

#### Page contract and visible source set

The page is an optional Deepen lesson on segmentation granularity, tokenizer pipeline components, BPE/WordPiece/Unigram, tokenizer training versus inference-time encoding, offsets/alignment, counterexamples and implementation resources. It explicitly stops before embedding lookup; the main Understand page and the tokenizer-design/evaluation page retain their separate responsibilities.

A direct read of the current source registry finds **32 source records** whose `related.pages` includes the bilingual tokenization-strategies pair. This is an association/discovery set, not a 32-source bibliography and not a count of sources supporting individual claims.

The two published language versions each contain **43 distinct URL strings** in the page source. Their link sets differ only in three locale-specific Hugging Face course URLs. Thirteen URL strings point to different timestamps of the same Karpathy video; other URLs include subpaths of the same repository/course, an image asset, and internal project issue/review links. Therefore URL count is not source count.

The page directly links the two primary historical papers most relevant to its BPE distinction:
- Gage (1994), *A New Algorithm for Data Compression*: the general byte-pair replacement/compression algorithm.
- Sennrich, Haddow and Birch (2016), *Neural Machine Translation of Rare Words with Subword Units*: an NLP adaptation of pair merging for subword segmentation.

The page explicitly distinguishes these from the later design choices of GPT-style byte-level BPE. Other visible resources are implementation/API documentation, code repositories, courses, interactive visualizers and tutorial/video explanations. They have different evidential roles and must not be counted as independent corroboration of the historical papers.

#### Association-set profile

| Dimension | Current associated records | Interpretation |
|---|---:|---|
| Source type | 9 blogs; 6 repositories; 5 papers; 4 courses; 3 documentation records; 2 videos; 2 tutorials; 1 book chapter | Broad format coverage, but not every associated record is a visible page reference |
| Technical level | 17 intermediate; 9 introductory; 4 advanced; 2 mixed | Mixed audience and depth; the page's optional Deepen role is consistent with the presence of introductory entry resources and advanced technical references |
| Language | 32 English | Source-language concentration is real; the bilingual project page is the translation/accessibility layer. No language quota is implied |
| Scan status | 32 partially scanned | No associated source is represented as fully inspected |
| Integration status | 19 integrated; 8 reviewed; 3 partially integrated; 1 deferred; 1 rejected | These are distinct editorial dispositions, not a quality score or a direct measure of source use |
| Explicit collection membership | 23 `tokenization-embeddings`; 8 with no `collections` decision; 1 explicit empty list | Do not infer membership from tags, page links or thematic proximity; #1306 owns these decisions |

The 32 records span several distinct evidence functions:

| Function | Representative source records | Evidence boundary |
|---|---|---|
| Historical and mathematical foundations | Gage 1994; Sennrich et al. 2016 | Two different historical steps; neither alone specifies a modern production tokenizer |
| Tokenizer pipeline and algorithm documentation | Hugging Face Tokenizers; SentencePiece; Hugging Face course | Official documentation/course material supports the documented components and examples, not universal behaviour across versions |
| Inspectable implementations | OpenAI `tiktoken`; Karpathy `minbpe`; Hugging Face Tokenizers; SentencePiece; Raschka Chapter 2 | Repository/code references support bounded implementation inspection; linked code is not automatically executed or exhaustively tested |
| Pedagogical explanations and visualizers | Karpathy video; Philip Müller; Cornell; Saurav P97; Vizuara; ByteByteGo; Mike X Cohen | Useful for teaching sequence, examples and interaction; visualizations are not proof of production tokenizer behaviour |
| Evaluation and trade-offs | Goldman et al. 2024; Schmidt et al. 2024; TokCollate 2026; related multilingual-evaluation resources | These records are also associated with `tokenizer-design-evaluation`; their presence here is an adjacent cross-page relation, not evidence that the current mechanism lesson cites or relies on their empirical claims |

#### Claim-family/source-role crosswalk

The existing collection synthesis in §§2–5 already separates source families by learner question. The page-level crosswalk below reuses that work rather than creating a duplicate claim registry. It maps the main claims and explanations in `tokenization-strategies` to the appropriate source families and preserves the evidence boundary.

| Page claim / learner question | Relevant source records | Evidence role and boundary |
|---|---|---|
| A tokenizer is a configurable pipeline, not just a segmentation algorithm | `huggingface-tokenizers-pipeline-docs`, `google-sentencepiece-documentation`, `huggingface-course-tokenizers-chapter6` | Official documentation/course sources for normalization, pre-tokenization, model, post-processing and decoding. Component availability and order remain implementation/version-dependent |
| Historical BPE and its NLP adaptation are related but not identical | `philip-gage-byte-pair-compression-1994`, `sennrich-subword-nmt-2016` | Primary sources for two distinct historical steps: general byte-pair compression and subword segmentation for NMT. Neither alone specifies GPT-style byte-level BPE |
| GPT-style byte-level BPE: bytes, pre-tokenization, merges, vocabulary and encoding | `andrej-karpathy-gpt-tokenizer-video`, `sebastian-raschka-llms-from-scratch-ch02`, `openai-tiktoken-educational-bpe`, `karpathy-minbpe` | Pedagogical and implementation sources. Static reviews and transcript/chapter reconstruction support the described path; they do not prove exhaustive compatibility or execution of the linked implementations |
| WordPiece and Unigram differ from BPE in training/encoding behaviour | `huggingface-course-tokenizers-chapter6`, `huggingface-tokenizer-algorithms-summary`, `google-sentencepiece-documentation`, `huggingface-llm-course` | Course and model documentation for bounded algorithm descriptions and examples; do not infer a universal ranking or interchangeable outputs |
| Special-token policy, decoding and implementation-specific behaviour | `openai-tiktoken-repository`, `openai-tiktoken-educational-bpe`, `karpathy-minbpe`, `huggingface-tokenizers-pipeline-docs` | Static implementation/API reviews distinguish educational Python paths, production native paths, special-token allow-lists and library-specific decoding. Tests were not executed in this pilot |
| Offsets are alignment metadata, not a segmentation family | `huggingface-tokenizers-pipeline-docs`, `openai-tiktoken-repository` | API/implementation documentation for offsets and source alignment; this is not evidence that all tokenizers expose identical offset semantics |
| Visual explanations help inspect merge intuition but are not production traces | `philip-mueller-bpe-explainer`, `cornell-byte-pair-visualizer`, `sauravp97-hf-bpe-visualizer-article`, `andrej-karpathy-gpt-tokenizer-video` | Pedagogical resources. The Saurav implementation audit explicitly limits its fidelity; the Cornell tool is deferred and the visual assets remain subject to inspection/rights limits |
| Vocabulary size, fertility, multilingual costs and downstream evaluation | `goldman-unpacking-tokenization-2024`, `schmidt-tokenization-more-than-compression-2024`, `varis-stephen-libovicky-tokcollate-2026`, `catherine-arnett-tokenizer-fertility`, `ahia-do-all-languages-cost-the-same-2023` | These sources are associated with both this page and `tokenizer-design-evaluation`; their primary evidence belongs to the evaluation page. Do not treat them as direct support for the algorithm-mechanics claims here |

This is a role map, not a claim that every source is directly cited in the learner-facing page. Exact source passages, inspected scope and localizers remain in the existing source reviews and extraction items named by the source records. No new extraction is warranted merely to duplicate that evidence.

#### Findings and limits

1. **The protocol distinguishes association from citation.** The 32 `related.pages` records and 43 URL strings must not be presented as 32 independent sources. The page has a smaller set of direct references, and several links are multiple locators into one source identity.
2. **The visible bibliography has complementary evidence classes.** Gage and Sennrich support distinct historical claims; official docs specify implementation/API behaviour; repositories expose inspectable code; tutorials and visualizers support intuition and exploration. These are complementary, not interchangeable.
3. **The research papers associated with tokenizer evaluation belong primarily to the evaluation page.** Goldman, Schmidt and TokCollate are shared cross-page associations with `tokenizer-design-evaluation`; do not count them as direct evidence for BPE/WordPiece/Unigram mechanics unless a page-specific claim is mapped to their inspected material.
4. **Source independence remains unknown.** Repeated authors/platforms and tutorial material may share upstream explanations. The current association inventory does not establish independent corroboration or replication.
5. **All associated source records are partially scanned.** The source reviews preserve scope limits; no full-source inspection, code execution, benchmark reproduction or learner outcome is implied by the registry status.
6. **Two dispositions need careful interpretation, not automatic deletion.** `jothi-moorthy-llm-processing-linkedin` is marked rejected, while `cornell-byte-pair-visualizer` is deferred. Both still have page associations; the former is not a visible page link, while the latter is linked as an optional visualizer. This is not sufficient by itself to remove either `related.pages` entry because the field also serves discovery/provenance. Their roles should remain explicit in any future relation audit.
7. **Some visible URLs are subpages or alternate locators.** Hugging Face course chapter links, Tokenizers documentation subpages, the Gage bibliographic record, Raschka's book page and repository paths, and the course illustration asset should be reconciled to their canonical source identities without creating duplicate source records. Asset reuse remains under #156.

#### Decision

The diversity protocol transfers to this corpus: it separates the page's direct references, source-to-page discovery associations, evidence functions, inspection status, integration disposition and collection membership. It exposes concentration and role ambiguity without reducing quality to a source count.

**No canonical source-page association is removed in this pass.** The current evidence does not prove that a particular association is a false positive; rejected/deferred integration status is not itself a relation error. No source, extraction, collection membership, concept relation, page content, route or locator contract is changed by this audit.

#### Remaining work

- [ ] Reconcile the visible external URL targets to canonical source IDs, especially documentation subpages and alternate repository/book URLs; keep image-asset rights under #156.
- [ ] Map the page's central claims (BPE history, pipeline components, WordPiece/Unigram behaviour, offsets and implementation caveats) to the existing extraction/review locators. Reuse existing dossiers; do not create duplicate extractions.
- [ ] Decide whether the rejected Jothi and deferred Cornell page associations are retained as discovery/audit provenance or should be narrowed under a future explicit relation-role convention. Do not remove them based only on integration status.
- [ ] Keep source-independence claims unknown until provenance chains are inspected. Do not add a language quota or maximize diversity for its own sake.
- [ ] Return to manual rendered-page and learner validation after this documentary pilot; source diversity does not establish pedagogical effectiveness.



### 9.13 Reconciliation des 12 extractions de la collection — 2026-11-30

Cette section remplace les dénominateurs historiques « sept extractions » conservés dans certains handoffs. Le rapport canonique exécuté dans le job CI de la PR #1874 confirme **32 sources membres, 12 fichiers d'extraction et 45 items atomiques** pour `tokenization-embeddings`. Le rapprochement nominatif du registre `data/sources.yml` avec `data/extractions/` retrouve exactement les 12 fichiers ci-dessous.

| Source ID | Items | Contribution principale / décision dominante |
|---|---:|---|
| `andrej-karpathy-gpt-tokenizer-video` | 5 | Walkthrough byte-level BPE, pré-tokenisation et tokens spéciaux ; transcription partielle, pas de revue audiovisuelle |
| `sebastian-raschka-llms-from-scratch-ch02` | 3 | Vocabulaire, IDs, encode/decode et frontière tokenizer jouet / tokenizer pré-entraîné |
| `philip-gage-byte-pair-compression-1994` | 3 | Source primaire historique sur la compression par paires d'octets ; ne spécifie pas le BPE NLP moderne |
| `ali-tokenizer-choice-llm-training-2024` | 5 | Protocole d'évaluation intrinsèque/extrinsèque et résultats dépendants du modèle ; destination principale : évaluation |
| `mikolov-word2vec-2013` | 5 | CBOW, Skip-gram et softmax hiérarchique ; contexte historique des représentations, pas une spécification de tokenizer |
| `ethayarajh-contextualized-representations-2019` | 4 | Mesures géométriques de contextualité et anisotropie, avec portée liée aux modèles étudiés |
| `li-bert-flow-sentence-embeddings-2020` | 5 | Embeddings de phrases BERT et normalizing flow ; résultats et protocole propres à l'étude |
| `karpathy-minbpe` | 2 | Comparaison pédagogique Basic/Regex/GPT4Tokenizer et politique des tokens spéciaux ; inspection statique |
| `google-sentencepiece-documentation` | 2 | Distinction toolkit / algorithme et traitement du texte brut/espaces ; documentation et configuration dépendantes de version |
| `bytebytego-how-llms-see-world-2025` | 2 | Exemples de frontières de tokens et dimension multilingue ; localisateurs historiques sans sous-sections stables |
| `vizuara-tokenization-from-scratch-bpe` | 1 | Parcours pédagogique interactif ; ne constitue pas une trace de comportement de production |
| `jose-parreno-garcia-llms-explained-part-3-tokenization-training-2025` | 8 | Explication large reliant tokenisation, entraînement, génération et coût ; plusieurs formulations sont explicitement qualifiées/corrigées ou différées |

#### Distribution des décisions enregistrées

| Disposition des items | Nombre |
|---|---:|
| `already-covered` | 19 |
| `integrate-by-reference` | 19 |
| `clarify` | 3 |
| `defer` | 2 |
| `cite` | 1 |
| `correct` | 1 |
| **Total** | **45** |

Ces dispositions sont des décisions éditoriales item par item ; elles ne mesurent ni la qualité globale d'une source ni son degré d'indépendance. Les 19 items `already-covered` ne justifient pas de nouvelles sections. Les 19 `integrate-by-reference` appellent une référence ou une utilisation ciblée, pas nécessairement une reprise de contenu. Les trois clarifications et la correction doivent être vérifiées à leur destination avant de modifier le texte publié.

Le champ `candidate_destinations` des items montre que **19 des 45 items**, provenant de **8 sources**, sont associés à la paire `tokenization-strategies` ; les 26 autres items sont destinés à d'autres pages ou à des sujets adjacents (évaluation des tokenizers, représentations/contextualisation, etc.). Ce nombre décrit une destination candidate dans les extractions, **pas** 19 citations présentes dans la page ni 19 preuves indépendantes. Les associations de source au niveau `related.pages`, les destinations candidates item-level et les références effectivement visibles dans le texte restent trois mesures distinctes.

#### Audit des localisateurs

Les 45 items ont des localisateurs répartis comme suit :

- 5 `timestamp` (transcription de la vidéo Karpathy) ;
- 39 `section` ;
- 1 `code-symbol` (variantes minbpe).

La plupart des articles scientifiques disposent de références précises aux sections, pages, tableaux, figures ou équations (Gage, Ali et al., Mikolov et al., Ethayarajh, Li et al.). Les localisateurs qui méritent une reprise ciblée sont ceux qui ne permettent pas de retrouver rapidement un passage unique :

- les trois entrées Raschka désignent des ensembles de sections du chapitre 2 plutôt qu'un sous-titre ou un notebook précis ;
- les deux entrées SentencePiece pointent vers « overview » et « normalization documentation » sans version/page exacte ;
- les deux entrées ByteByteGo indiquent explicitement que la revue antérieure n'a pas conservé d'ancre stable ;
- l'entrée Vizuara décrit une progression de cours sans unité précise (chapitre, notebook ou figure).

Les huit localisateurs de José Parreño sont des titres de sections d'article ; ils sont plus discriminants que « article body », mais il reste à vérifier leur stabilité et à ajouter des pages/ancres uniquement si l'édition consultée les expose. Les timestamps Karpathy sont localisables dans la transcription consultée, mais ne remplacent pas une inspection audiovisuelle ; le statut partiel doit rester visible.

**Ne pas réécrire en masse les localisateurs.** Prioriser ceux qui sont effectivement utilisés pour justifier une affirmation de la page, vérifier l'édition et le support consultés, puis améliorer le localisateur seulement si un repère stable existe. Une référence large mais honnête est préférable à une précision inventée.

#### Décisions d'expérimentation

**SentencePiece v0.2.3 — no-go pour une exécution upstream dans le périmètre pédagogique actuel.** L'audit statique épinglé au commit `eafd99cf3b8bfa5101c2c5f42aab2cc39947938` et les documentations officielles suffisent pour les affirmations actuellement retenues : SentencePiece est un toolkit pouvant utiliser plusieurs familles de modèles, et le traitement du texte brut/espaces relève de conventions de tokenizer. Les pages ne prétendent pas démontrer par exécution les sorties exactes de normalisation, byte fallback, N-best/sampling ou de décodage pour une configuration donnée. Exécuter les tests upstream maintenant ajouterait une maintenance d'environnement sans fermer une lacune de preuve nécessaire à ces affirmations. Réouvrir ce choix si une page ou un laboratoire affirme un comportement précis dépendant de ces options ; dans ce cas, épingler version, configuration, commandes et résultats.

**Comparaison comportementale tiktoken/minbpe/Hugging Face — no-go en l'absence d'une hypothèse discriminante.** Les audits statiques établissent déjà leurs finalités et niveaux d'abstraction différents : bibliothèque native et encodages nommés (tiktoken), implémentation didactique de variantes (minbpe), pipeline configurable et bindings dépendants de version (Hugging Face). Une comparaison globale risquerait de comparer des objets non équivalents. Ne lancer une expérience que pour répondre à une question concrète (par exemple l'effet d'une frontière de pré-tokenisation ou la sémantique d'un token spécial), avec versions et configurations épinglées, entrées communes et sorties attendues définies avant exécution. Aucun benchmark de vitesse ou de qualité n'est justifié à ce stade.

#### Travail restant, ordre d'exécution

1. **P0 — localisateurs utilisés par la page :** relier les affirmations effectivement présentes dans `tokenization-strategies` à leurs items ou dossiers d'audit, puis vérifier d'abord les huit localisateurs larges listés ci-dessus lorsqu'ils sont réellement mobilisés. Ne pas traiter les 45 items comme 45 citations de la page.
2. **P1 — dispositions correctives :** vérifier la traduction éditoriale des items `clarify` / `correct` de Gage et José Parreño, et que les limites d'étude d'Ali, Ethayarajh et Li restent attribuées à leurs modèles/protocoles.
3. **P1 — 20 sources sans extraction :** conserver leur disposition et leur rôle dans le registre ; ne créer une extraction que si une affirmation précise ne peut être étayée par la revue existante et qu'un item atomique nouveau apporte une valeur réelle.
4. **P2 — vidéo et visualiseurs :** garder visibles les limites de transcription Karpathy, d'inspection audiovisuelle et de reproduction des visualiseurs ; les ressources pédagogiques n'établissent pas les comportements de production.
5. **Après stabilisation du contenu :** vérifier les liens FR/EN et les projections du graphe sur le commit intégré, puis laisser les contrôles de rendu/accessibilité et de validation apprenant suivre leurs propriétaires (#483/#447).

Les tâches d'appartenance restent sous #1306 ; le rapprochement source/extraction et l'inventaire global des localisateurs restent sous #1211/#1226. Cette section n'ajoute ni registre canonique, ni concept, ni relation, ni workflow. Elle réconcilie le dossier de collection avec le dénominateur actuel et explicite les arbitrages d'exécution.


### 9.14 Affirmation-to-evidence crosswalk for the bilingual tokenization-strategies pages — 2026-12-01

The 45-item extraction audit records 19 items from eight sources with `candidate_destinations` including `tokenization-strategies`. A candidate destination is not proof that the page cites or uses that item. This crosswalk narrows the evidence to claims and references actually present in the current bilingual pages. It does not turn all 19 items into citations.

| Published claim / page location | Evidence actually used | Locator and evidence boundary | Decision |
|---|---|---|---|
| BPE training learns merges; encoding later reuses the learned order (section “Tokenizer training versus encoding at inference”) | Karpathy tokenizer walkthrough, item `bpe-training-encoding` | Transcript timestamp 23:50–57:36. The extraction is transcript-based; the audiovisual work was not reviewed in full. Do not generalize its implementation conventions to every tokenizer. | Supported at the stated level. Keep the training/encoding distinction and the partial-scan qualification. |
| Regex pre-tokenization partitions input before BPE (pipeline and checkpoint examples) | Karpathy walkthrough, item `pretokenization`; Hugging Face Course Chapter 6, normalization/pre-tokenization material | Karpathy transcript 57:36–1:11:38; exact regex behavior is implementation/version-specific and the extraction does not reproduce the full GPT-2/GPT-4 patterns. The checkpoint table is explicitly attributed to the Hugging Face course and is labelled pre-tokenizer output, not final token IDs. | Supported with the existing qualifications. Do not present the transcript as validation of exact regex outputs. |
| Special-token spellings are distinct from ordinary merges; API allow-lists control parsing | Karpathy walkthrough, item `special-tokens`; minbpe item `special-token-policy`; tiktoken encoding API | Karpathy transcript 1:18:15–1:28:42; minbpe locator: `exercise.md`, step 4 and `RegexTokenizer.encode`; tiktoken API is linked directly in the page. These are implementation-specific examples, not a universal API contract. | Supported. Preserve the warning about untrusted input and intentional insertion by a trusted formatting layer. |
| A minimal BPE implementation is not equivalent to a model-compatible tokenizer (implementation comparison) | minbpe item `implementation-layers`; existing tiktoken/minbpe/Hugging Face implementation audit | Code-symbol locator: `BasicTokenizer`, `RegexTokenizer`, `GPT4Tokenizer`. Static inspection only; no execution or cross-library compatibility test. | Supported as an implementation-boundary comparison only. Do not imply behavioral equivalence or measured compatibility. |
| SentencePiece is a toolkit supporting multiple model families, not one algorithm | SentencePiece documentation, item `library-versus-algorithm`; official SentencePiece project documentation | Locator: overview and supported-model information. The locator is broad and the documentation is mutable; configuration and behavior depend on version/model. | Supported for the category distinction. No claim is made about every option or exact runtime output. |
| SentencePiece uses raw text and treats whitespace as a tokenizer convention | SentencePiece documentation, item `raw-text-and-whitespace` | Locator: overview and normalization documentation. This remains a broad section locator; no stable narrower anchor was recovered in the existing audit. | Retain the bounded statement. Do not add claims about exact normalization, byte fallback, sampling or decoding behavior. |
| A teaching tokenizer and a pretrained GPT-2 tokenizer are distinct paths (Raschka resource caveat) | Raschka Chapter 2 item `toy-versus-pretrained-tokenizer`; existing Chapter 2 source audit | Locator: Chapter 2 simple-tokenizer and pretrained-GPT-2-tokenizer sections. The page links to the specific BPE notebooks and tests, but the inspected upstream revision was not recovered; keep `revision: null`. No fresh execution is claimed. | Supported as a distinction. Do not upgrade revision provenance or claim exhaustive compatibility. |
| Historical byte-pair compression differs from NLP subword BPE (section “Historical distinction”) | Gage (1994), item `byte-pair-substitution`; Sennrich et al. (2016), historical source audit | Gage locator: §1 Theory, Listing 1, pp. 1 and 7; it supports the pair-replacement compression description, not a GPT tokenizer specification. Sennrich is an abstract-level historical check for subword segmentation in NMT; it is not evidence for GPT-style byte-level BPE. | Supported with the current distinction. Keep the two historical steps separate. |

#### Candidate items deliberately not treated as evidence for current page claims

- Karpathy `unicode-bytes` is primarily owned by the Unicode/UTF-8 lesson; the video is an optional resource here, not the proof for the Unicode lesson's detailed byte examples.
- Karpathy `sentencepiece-multimodal` remains deferred. The optional video timestamp is a pointer to an out-of-scope extension, not a multimodal-tokenization claim in this page.
- Gage `blockwise-processing-and-decoding` is not described in the published historical paragraph. The page does not claim the blockwise memory layout or stack-expansion details.
- Gage `reported-benchmark` is not reproduced numerically. The paper is cited for historical context; no compression ratio, runtime, or superiority claim is made.
- ByteByteGo `non-obvious-token-boundaries` is not cited in these pages. The whitespace/punctuation table is an LLM Lab explanatory example and must not be retro-attributed to ByteByteGo.
- Vizuara `interactive-bpe-learning` is not cited in these pages; its course progression remains a candidate resource, not support for a published mechanism claim.
- The four José Parreño items (`tokenization`, `tokenizer-families`, `token-count-confusion`, `encoding-decoding`) are not cited or used as evidence in the current tokenization-strategies pages. The token-count confusion is addressed independently in the bilingual `corpus-preparation` pages through an explicit distinction between training-token occurrences, vocabulary size, and model parameters; they do not import the article's “13 trillion tokens” figure. The proposed probability-knobs analogy does not appear in `language-modeling-math`, and the encoding/decoding item is not used to describe Transformer architecture. No unsupported claim needs correction in `tokenization-strategies` on this basis.

#### Scope and remaining work

This crosswalk establishes the evidence actually used by the current tokenization-strategies pages; it does not certify every claim in the broader tokenization hub or tokenizer-design-evaluation pages. The 19 candidate-destination count remains a source-graph measure, not a citation count. The current bilingual pages preserve the same core distinctions and qualifications in the inspected sections.

Remaining work is limited to:
1. Recheck the two broad SentencePiece locators only if a future page claim needs a more specific behavior or option; otherwise keep the honest overview-level locator.
2. Recover an immutable Raschka revision only if historical Git evidence makes it possible; do not substitute the current upstream head.
3. Verify FR/EN local links and graph projections on the commit that integrates the crosswalk.
4. Keep visual-asset rights under #156 and rendered/manual/learner validation under #483/#447.

No page text, extraction item, source identity, concept, relation, collection membership, or experiment is changed by this crosswalk.
