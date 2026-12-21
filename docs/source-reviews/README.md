# Source reviews and comparative collections

This directory contains source-specific reviews and navigation to living multi-source collections, which are maintained separately in [docs/source-syntheses/](../source-syntheses/). It is the human-readable review layer for the machine-readable catalogue in [data/sources.yml](../../data/sources.yml) and atomic evidence records in [data/extractions/](../../data/extractions/).

Source reviews assess individual sources. Cross-source dossiers compare perspectives and record aggregate integration decisions; neither replaces the canonical concept graph, bilingual learning pages or project learning route.

## Tabular foundation models

Reader-facing synthesis: [Tabular foundation models — EN](../../site/en/tabular-foundation-models.qmd) · [Modèles de fondation tabulaires — FR](../../site/fr/tabular-foundation-models.qmd). TLP is treated as a hybrid case study within the broader family, not as a separate TFM family.

| Source | Scope | Entry point | Current state |
|---|---|---|---|
| NVIDIA / Kumo Labs — Tabular-Language Predictor (TLP) | Combines a tabular foundation encoder with an LLM through a learned projector; tabular in-context learning, synthetic semantic alignment, low-data classification and benchmark/runtime claims | [Topic review](tabular-foundation-models-2026-12.md) · [NVIDIA technical announcement](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model) · [arXiv paper](https://arxiv.org/abs/2612.11190) · [Model card](https://huggingface.co/nvidia/Kumo-Labs-Tabular-Language-Predictor) | NVIDIA article inspected directly; LavX article reconstructed from indexed text and cross-checked; MLQ URL inaccessible; primary paper only abstract-inspected. The optional bilingual Deepen page is integrated; no canonical concept integration is intended. |

## Compression and information theory

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Karthik Shashidhar — LLMs and compression algorithms | Critical assessment of the LZW analogy, predictive coding, domain-frequency claims and evidence limits | [Source review](karthik-shashidhar-llms-compression-algorithms-2024.md) · [Comparative synthesis](../source-syntheses/compression-two-meanings-2026-11.md) | Full article text reviewed; anecdotal claims are not treated as empirical evidence |
| Wayland Zhang — Information Theory Is All You Need | Entropy, cross-entropy/KL, attention/MI, Landauer, predictive compression and V-information; includes an audit of the linked notebook | [Source review](wayland-zhang-information-theory-llm-2026-11.md) · [Comparative synthesis](../source-syntheses/information-theory-and-llms-2026-11.md) | Full article and 18 English-notebook cells inspected statically; notebook not executed; invalid attention/MI visualization rejected |
| Lewis — Intelligence and compression | Two-part MDL, causal sequence prediction, model updating, AIXI and active inference | [Source review](lewish-intelligence-and-compression-2025.md) · [Structured extraction](../../data/extractions/lewish-intelligence-and-compression-2025.yml) · [Source dossier](../source-syntheses/compression-intelligence-and-inference-efficiency-2026-11.md) · [Cross-source synthesis](../source-syntheses/compression-intelligence-cross-source-2026-11.md) | Article text reviewed; creator attribution, figures, code/data, outbound resources and rights remain partially scanned |
| Notion — Intelligence = Compression | Predictive compression, Hutter Prize, Kolmogorov complexity/AIXI and cognitive-architecture claims; claim-by-claim qualification | [Source review](notion-intelligence-compression-2026-11.md) · [Structured extraction](../../data/extractions/notion-intelligence-compression-summary.yml) | All visible page text reviewed; author/date/revision, linked-resource audit and reuse rights remain unknown; retained as critical context |
| AIXI and computability deep dive | Kolmogorov complexity, Solomonoff semimeasure, AIXI computability, ε-optimal variants and resource-bounded AIXI(t,l) | [Technical review](aixi-kolmogorov-computability-2026-11.md) · [Cross-source synthesis](../source-syntheses/kolmogorov-aixi-computability-2026-11.md) · [Bilingual lesson](../../site/en/universal-artificial-intelligence.qmd) | Relevant sections of Hutter (2007), Leike & Hutter (2015) and Hutter et al. (2024) inspected; proofs not audited line-by-line; no implementation benchmark |

## Curriculum and learning-path comparisons

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Hesam Sheikh — How I Studied LLMs in Two Weeks | Article roadmap plus the author's Days 003–016 journal; attention, fine-tuning, hallucination, distillation, advanced inference, ViT, NLU and multimodality | [Source review](hesam-sheikh-llm-study-roadmap-2026-11.md) · [Structured extraction](../../data/extractions/hesam-sheikh-llm-study-roadmap-2024.yml) · [Author's study journal](https://github.com/hesamsheikh/ml-retreat) | Article and daily README text inspected; image assets and three overview PDFs remain unaudited; route retained by reference, not adopted as canonical curriculum |

| Comparison | Scope | Entry point | Current state |
|---|---|---|---|
| Raschka and Hugging Face learning paths | From-scratch GPT implementation versus ecosystem/task-oriented LLM curriculum; transferable design principles and implications for LLM Lab | [Comparative audit](learning-path-comparison-2026-11-05.md) | Dated structural comparison (2026-11-05); not a learner-outcome evaluation |
| Raschka and LLM Lab: positional information and Q/K/V | Focused comparison of Raschka's integrated implementation-led sequence with LLM Lab's separate Understand and Build routes; reuses Chapter 3/4 audits and the existing Q/K/V learning-graph model | [Focused audit](../audits/raschka-vs-llm-lab-positional-attention-learning-crosswalk-2026-12-10.md) | Dated crosswalk (2026-12-10); no new lesson or concept justified; source scans and implementation evidence remain with their existing owners |

## Living collections

| Collection | Scope | Entry point | Current state |
|---|---|---|---|
| Tokenization and embeddings | Text representation, tokenizer construction, corpus preparation, multilingual evaluation, embeddings and similarity geometry | [Cross-source synthesis](tokenization-embeddings-source-collection.md) · [Migration map](tokenization-embeddings-source-migration-map-2026-11.md) · [Hesam's interactive embedding guide](hesam-sheikh-hessani-llm-embeddings-explained-2026-11.md) · [Gage (1994) primary audit](gage-1994-primary-audit.md) · [Sennrich et al. (2016) primary audit](sennrich-2016-primary-audit.md) | 32 source records, 12 extraction files and 45 atomic items in the validated 2026-11-26 report (PR #1696). Counts are joined through `extraction.source_id -> source.id -> source.collections`; historical snapshots are superseded. See the collection synthesis for source-to-concept coverage. |
| Q/K/V and attention | Query, Key, Value, self-attention, scaled dot-product attention and related teaching perspectives | [Q/K/V source collection](qkv-source-collection.md) · [Learning-graph comparison](qkv-learning-graph-comparison-2026-11.md) · [Raschka self-attention review](raschka-understanding-coding-self-attention-2024.md) | Initial source records and structured extractions integrated; Raschka's implementation walkthrough added with access limits recorded |
| Visual learning tools: Embedding Atlas and Neuronpedia | Interactive embedding-data exploration versus evidence-led inspection of SAE features and model internals | [Focused review and bilingual integration](embedding-atlas-neuronpedia-integration-2026-11.md) · [Initial ten-resource triage](visual-learning-resources-2026-11.md) | Bilingual guided labs integrated; sources remain partially scanned; no benchmark or model-internals experiment reproduced |

## Tokenization source models

The tokenization collection now distinguishes source-specific meta-representations from atomic evidence extraction:

| Source | Representation |
|---|---|
| Karpathy GPT Tokenizer | [Structured extraction](../../data/extractions/andrej-karpathy-gpt-tokenizer-video.yml) |
| Raschka, Chapter 2 | [Structured extraction](../../data/extractions/sebastian-raschka-llms-from-scratch-ch02.yml) |
| Hugging Face Course, Chapter 6 | [Pedagogical audit](huggingface-course-tokenizer-pedagogical-audit-2026-11-19.md) |
| Vizuara, Tokenization from Scratch | [Structured extraction](../../data/extractions/vizuara-tokenization-from-scratch-bpe.yml) |
| ByteByteGo, How LLMs See the World | [Structured extraction](../../data/extractions/bytebytego-how-llms-see-world-2025.yml) |
| Hugging Face Tokenizers | [Implementation/documentation audit](tokenization-implementations-huggingface-tiktoken-minbpe-2026-11.md) |
| OpenAI tiktoken | [Implementation audit](tiktoken-implementation-audit-2026-11-19.md) |
| Karpathy minbpe | [Structured extraction](../../data/extractions/karpathy-minbpe.yml) |
| Google SentencePiece | [Structured extraction](../../data/extractions/google-sentencepiece-documentation.yml) |

The current concept model adds 21 tokenization-specific concepts and typed relations; five new source extractions complement the existing Karpathy extraction and the source-specific Hugging Face/tiktoken reviews. Use the cross-source synthesis for the comparative concept spine. The extraction records retain source-local graphs and teaching routes; the canonical concept registry remains a separate project-level model. Existing reviews remain the representation of record where a new extraction would duplicate already-audited claims or exceed the evidence.

## Model editing and research on model capabilities

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Mayank Kejriwal — “Language Models Can Rewrite Their Own Weights” | Gradient-free self-editing, activation-informed weight interventions, paired evaluation, repair of a deliberately corrupted copy, and limits of recursive-self-improvement claims | [Source review](kejriwal-language-models-self-rewriting-2026.md) · [Structured extraction](../../data/extractions/kejriwal-language-models-self-rewriting-2026.yml) · [Primary paper](https://arxiv.org/abs/2611.21885) | Partial indexed scan of the commentary and text-extracted primary-paper material; figures, code/data, full discussion and reuse rights remain uninspected; linked as an optional Deepen research case |

## Introductory overviews and social-media explainers

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| ByteByteGo — How LLMs Learn from the Internet | Introductory overview of corpus preparation, pretraining, Transformer architecture, post-training and deployment; no new atomic contribution beyond existing lessons | [Source review](bytebytego-how-llms-learn-from-internet-2025.md) | Supplementary orientation only; broad claims are not treated as primary evidence; no extraction |
| Jose Parreño Garcia — “The 3-layer framework behind chatGPT & friends” | Classical ML analogy for corpus collection, base-model training and fine-tuning; critical assessment of truthfulness, reasoning and the confounded model comparison | [Source review](jose-parreno-garcia-how-llms-work-three-layers-2026-11.md) · [Structured extraction](../../data/extractions/jose-parreno-garcia-how-llms-work-three-layers-2025.yml) | Full article and both embedded images inspected; retained by reference only because the bilingual overview and post-training lessons already cover the technical content |
| Damien Benveniste — “How LLMs Encode Token Position” | Short-form comparison of learned absolute vectors, sinusoids, RoPE and ALiBi; distinguishes positional information from causal visibility | [Source review](aiedge-positional-encoding-2026-11.md) · [Structured extraction](../../data/extractions/aiedge-how-llms-encode-token-position-2026.yml) · [Cross-source synthesis](../source-syntheses/positional-encoding-source-synthesis-2026-11-26.md) | Partial indexed scan only; full article, figures, examples and implementation remain uninspected |
| Jothi Moorthy — “When you type a prompt, the LLM sees numbers, not words” | Five-stage prompt → token IDs → embeddings → Transformer → next-token overview | [Source review](jothi-moorthy-llm-processing-linkedin-2026-11.md) | Author text inspected; infographic and comments not inspected; redundant with the bilingual Understand path, so no canonical integration |

## LLM programming, evaluation and prompt optimization

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Damien Benveniste — “How DSPy Searches for Better Prompts” | Demonstration search, joint instruction/demo configuration search and reflective prompt evolution; distinguishes scalar scores from diagnostic feedback | [Source review](aiedge-dspy-prompt-optimization-2026-12.md) | Partial indexed scan only; full article, detailed optimizer procedures, numerical cost analysis, figures, code and linked references remain uninspected; no extraction or curriculum change |

## Alternative architectures and primary evidence

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Primary evidence — SSMs, diffusion LMs and JEPA/world models | Claim-level audit of Mamba, Mamba-2/SSD, Gated DeltaNet, D3PM, LLaDA, I-JEPA and V-JEPA 2; separates sequence mechanism, objective and inference semantics | [Primary-source audit](post-llm-architectures-primary-evidence-2026-12.md) | Seven primary papers registered with bounded partial-scan records; no new learner pages or canonical concepts added. |
| Rost Glukhov — “What Comes After LLMs? Mamba, Diffusion & World Models” | Comparative overview of selective SSMs, diffusion language models, JEPA/world models and hybrid architectures; claim-level qualification against selected primary sources | [Source review](rost-glukhov-what-comes-after-llms-2026-12.md) · [Structured extraction](../../data/extractions/rost-glukhov-what-comes-after-llms.yml) | Partial indexed scan of the English canonical counterpart; requested French page was not directly retrievable. Selected Mamba, Mamba-2, VL-JEPA and diffusion claims checked. No canonical concepts or pages added pending registry/page audit. |

## Knowledge boundaries, memorization and generalization

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| LLM knowledge boundaries: memorization, generalization, context and retrieval | Parametric versus non-parametric knowledge, distributional memorization, generalization, ICL mechanisms, retrieval complementarity and diagnostic experiment design | [Source review](llm-knowledge-boundaries-2026-12.md) · [Bilingual RAG/memory page](../../site/en/rag-memory-boundaries.qmd) | Six sources registered; bounded review of abstracts/selected sections; integrated into the existing bilingual page. No model probes, dataset reproduction, Quarto render or site tests claimed. |

## Inference memory and recurrent architectures

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Monea et al. — Shared memory in looped Transformers | Looped Prediction Transformer, shared KV cache across recursions, context-memory efficiency, perplexity and gradient-flow interpretation | [Source review](monea-et-al-shared-memory-looped-transformers-2026.md) · [arXiv paper](https://arxiv.org/abs/2610.02383) · [IBM Research explainer](https://research.ibm.com/blog/what-if-sharing-memory-could-make-ai-smarter) | Full 26-page arXiv v1 PDF and complete IBM explainer inspected; code/checkpoints not audited and no reproduction performed |


## Cross-concept resource map

This map is an **index to existing evidence and destinations**, not a second source catalogue or syllabus. Each row identifies complementary resource roles and points to the dossier that owns detailed comparisons. A source's presence here does not imply full inspection, current API compatibility, or permission to reuse its assets.

| Concept family | Pedagogical / visual angle | Primary or official grounding | Implementation / interactive angle | Existing owner and integration decision |
|---|---|---|---|---|
| Tokenization and BPE | [Hugging Face Course tokenizer audit](huggingface-course-tokenizer-pedagogical-audit-2026-11-19.md) | [Gage (1994)](gage-1994-primary-audit.md); [Sennrich et al. (2016)](sennrich-2016-primary-audit.md) | [Karpathy minBPE tests](minbpe-exercises-tests-audit-2026-11-19.md); [tiktoken implementation audit](tiktoken-implementation-audit-2026-11-19.md) | [Tokenization/embeddings collection](tokenization-embeddings-source-collection.md). Core tokenization and Build references are integrated. Keep educational whitespace-profile BPE distinct from GPT-2/tiktoken compatibility and from corpus preparation/splitting. |
| Embedding lookup and geometry | [Hesam Sheikh's interactive embedding guide](hesam-sheikh-hessani-llm-embeddings-explained-2026-11.md) | [PyTorch embedding API](pytorch-embedding-api-2026-11-19.md) | [Apple Embedding Atlas / Neuronpedia review](embedding-atlas-neuronpedia-integration-2026-11.md) | [Embedding-space contribution pilot](../source-syntheses/embedding-space-intellectual-contributions-pilot-2026-11.md). Lookup semantics belong in the core path; interactive projection is optional and must not be mistaken for the original high-dimensional geometry. |
| Positional information | [Raschka positional embeddings review](raschka-positional-embeddings-2026-11.md) | [Sinusoidal encoding](sinusoidal-positional-encoding-2026-11.md); [RoPE](roformer-rope-2021.md) | Compare insertion points and transformations; no single interactive tool is treated as authoritative | [Positional-encoding synthesis](../source-syntheses/positional-encoding-source-synthesis-2026-11-26.md). Core taxonomy is integrated; preserve the distinction between position information and causal visibility. |
| Q/K/V and attention | [Transformer attention pedagogical comparison](transformer-attention-pedagogical-comparison-2026-11.md) | [Vaswani et al.](vaswani-attention-formulation-2026-11.md); [MQA](shazeer-fast-transformer-decoding-mqa-2019.md); [GQA](ainslie-et-al-gqa-2023.md) | [PyTorch SDPA API](pytorch-sdpa-api-reference-2026-11.md) | [Four-source Q/K/V comparison](../source-syntheses/qkv-four-source-comparison-2026-11.md). Core Q/K/V and scaled attention are integrated; MQA/GQA/MLA and sparse/windowed variants remain optional architecture/inference comparisons. |
| Transformer block and from-scratch Build | [Illustrated Transformer / Transformer Explainer comparison](transformer-attention-pedagogical-comparison-2026-11.md) | [Vaswani attention formulation](vaswani-attention-formulation-2026-11.md) | [Karpathy GPT-2 reproduction review](karpathy-reproduce-gpt2-2026-12.md); [Raschka GPT-2 checkpoint review](rasbt-gpt2-checkpoint-repository-2026-12.md) | [Transformer-block walkthrough source audit](../source-syntheses/transformer-block-walkthrough-source-audit-2026-11.md) and [Raschka project audit](../audits/raschka-project-level-pedagogical-audit-2026-12-03.md). Raschka remains the implementation backbone; checkpoint inspection is not checkpoint execution or a reproduced training run. |
| Prediction, loss, gradients and training | [Karpathy learning-graph review](karpathy-deep-dive-learning-graph-2026-11.md) | [PyTorch logits/gradients documentation audit](logits-gradients-pytorch-docs-2026-11-27.md) | [Raschka Appendix D training-loop audit](../audits/raschka-appendix-d-training-loop-audit-2026-11-09.md) | [Generation/scoring/training contribution audit](../source-syntheses/understand-generation-scoring-training-contributions-audit-2026-11.md). Preserve one predictive distribution with distinct generation, scoring and training branches; gradients are computed, the optimizer updates parameters. |
| Generation and inference systems | [Brij Pandey inference/generation diagram review](brij-pandey-inference-generation-2026-11.md) | [Modular LLM Inference Handbook](https://handbook.modular.com/) | [Raschka LLM memory calculator review](raschka-llm-memory-calculator-2026-12.md) | Existing bilingual generation lessons own autoregressive decoding and KV-cache foundations. Serving-level scheduling, batching and prefix reuse are optional operational extensions, not a second explanation of the token loop. |
| Post-training and knowledge updates | Existing bilingual post-training lesson and its comparative review | Original ROME/MEMIT papers and the continual-learning evidence are assessed in [the knowledge-update dossier](knowledge-update-methods-2026-12.md) | No model-editing or continual-training reproduction is claimed | [Knowledge-update methods review](knowledge-update-methods-2026-12.md). Integrated as optional Deepen material; keep learning objective, parameter-update surface and temporal maintenance separate. |
| LLM evaluation | Bilingual [LLM evaluation Deepen page](../../site/fr/llm-evaluation.qmd) | HELM, MT-Bench, HELMET and official evaluation guidance are synthesized in the [evaluation dossier](../source-syntheses/llm-evaluation-sources-2026-12.md) | No new Practice/Build experiment is considered integrated | **Integrated in Deepen** through merged [PR #2428](https://github.com/JM-Brun/llm-lab/pull/2428). The page teaches evaluation design; it does not claim that every cited benchmark or judge has been reproduced locally. |

### How to interpret this map

- **Primary/official grounding** supports technical claims; pedagogical sources contribute sequencing, intuition or visual form. These roles are not interchangeable.
- **Implementation** means a code/API or interactive reference worth inspecting; it does not mean LLM Lab has imported, executed or reproduced it.
- **Integrated** means a documented learner-facing destination exists. A catalogue association, source review, extraction or PR under review is not sufficient by itself.
- A row may intentionally have no interactive source or no new page. Do not add a resource merely to fill a cell; record the missing learning operation only when a concrete learner problem remains.

## How to navigate the evidence

1. **Catalogue** — source identity, version, scan history, rights and links to related artifacts.
2. **Extraction** — atomic claims, examples, equations, code, limitations and pedagogical reconstruction with exact locators.
3. **Source review** — technical correctness, evidence quality, pedagogical value and disposition.
4. **Collection dossier** — cross-source convergence, complementarity, disagreements, route comparison and project impact.
5. **Visual asset register** — asset-level provenance and rights; separate from article-level source scanning.

See the [source integration workflow](../workflows/source-to-learning-system-integration.md), its [templates](../workflows/templates/), and the [source-to-knowledge validation protocol](../workflows/source-to-knowledge-validation.md). The workflow distinguishes source-local graphs/routes from the canonical concept graph and learner routes; the validation protocol checks both the knowledge product and the repeatability of the method.

## Scope and status rules

- A source appearing in the catalogue does not imply that it was fully scanned.
- Text, figures, code/data, comments, linked resources, metadata and rights have independent evidence boundaries.
- Unknown values remain unknown; do not infer publication metadata, revisions, licences or permission.
- A useful source may be redundant with the project and still be retained as a reference; no page edit is required.
- A collection can have no curriculum impact. Source quantity is not a quality metric.
- Do not remove or replace existing visual assets as part of rights auditing; follow the preservation policy and issue #156.

## Knowledge updating and adaptation

| Comparison | Scope | Entry point | Current state |
|---|---|---|---|
| Continued pretraining, fine-tuning, model editing, continual learning and retrieval | Separates learning objective, parameter update surface and temporal maintenance; compares domain adaptation, LoRA, ROME/MEMIT, forgetting and long-form evaluation | [Comparative dossier](knowledge-update-methods-2026-12.md) · [Bilingual post-training lesson](../../site/en/post-training.qmd) | Abstract-level cross-source synthesis; five source records added; no training/editing benchmark reproduced and no site render claimed |

## Model editing and research on model capabilities

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Mayank Kejriwal — “Language Models Can Rewrite Their Own Weights” | Gradient-free self-editing, activation-informed weight interventions, paired evaluation, repair of a deliberately corrupted copy, and limits of recursive-self-improvement claims | [Source review](kejriwal-language-models-self-rewriting-2026.md) · [Structured extraction](../../data/extractions/kejriwal-language-models-self-rewriting-2026.yml) · [Primary paper](https://arxiv.org/abs/2611.21885) | Partial indexed scan of the commentary and text-extracted primary-paper material; figures, code/data, full discussion and reuse rights remain uninspected; linked as an optional Deepen research case |

## Introductory overviews and social-media explainers

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| ByteByteGo — How LLMs Learn from the Internet | Introductory overview of corpus preparation, pretraining, Transformer architecture, post-training and deployment; no new atomic contribution beyond existing lessons | [Source review](bytebytego-how-llms-learn-from-internet-2025.md) | Supplementary orientation only; broad claims are not treated as primary evidence; no extraction |
| Jose Parreño Garcia — “The 3-layer framework behind chatGPT & friends” | Classical ML analogy for corpus collection, base-model training and fine-tuning; critical assessment of truthfulness, reasoning and the confounded model comparison | [Source review](jose-parreno-garcia-how-llms-work-three-layers-2026-11.md) · [Structured extraction](../../data/extractions/jose-parreno-garcia-how-llms-work-three-layers-2025.yml) | Full article and both embedded images inspected; retained by reference only because the bilingual overview and post-training lessons already cover the technical content |
| Damien Benveniste — “How LLMs Encode Token Position” | Short-form comparison of learned absolute vectors, sinusoids, RoPE and ALiBi; distinguishes positional information from causal visibility | [Source review](aiedge-positional-encoding-2026-11.md) · [Structured extraction](../../data/extractions/aiedge-how-llms-encode-token-position-2026.yml) · [Cross-source synthesis](../source-syntheses/positional-encoding-source-synthesis-2026-11-26.md) | Partial indexed scan only; full article, figures, examples and implementation remain uninspected |
| Jothi Moorthy — “When you type a prompt, the LLM sees numbers, not words” | Five-stage prompt → token IDs → embeddings → Transformer → next-token overview | [Source review](jothi-moorthy-llm-processing-linkedin-2026-11.md) | Author text inspected; infographic and comments not inspected; redundant with the bilingual Understand path, so no canonical integration |

## LLM programming, evaluation and prompt optimization

| Review | Scope | Entry point | Current state |
|---|---|---|---|
| Damien Benveniste — “How DSPy Searches for Better Prompts” | Demonstration search, joint instruction/demo configuration search and reflective prompt evolution; distinguishes scalar scores from diagnostic feedback | [Source review](aiedge-dspy-prompt-optimization-2026-12.md) | Partial indexed scan only; full article, detailed optimizer procedures, numerical cost analysis, figures, code and linked references remain uninspected; no extraction or curriculum change |
