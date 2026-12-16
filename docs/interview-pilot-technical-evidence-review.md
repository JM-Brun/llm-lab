# Technical evidence review — interview pilot

**Status:** focused desk review of primary papers and official technical documentation  
**Related questions:** `transformer-attention-mechanism`, `kv-cache-inference-tradeoffs`, `rag-retrieval-generation-diagnosis`  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

This review checks the central technical claims required by the three pilot questions. It is not a full literature review, code audit, benchmark reproduction or expert sign-off. References below are selected for the claim they support, not as endorsements of a particular framework.

## 1. Transformer attention

### Claims checked

- Scaled dot-product attention computes query–key dot products, scales by `sqrt(d_k)`, applies softmax and uses the resulting weights to aggregate values.
- Under the paper's stated simplifying assumptions (independent components of Q and K with zero mean and unit variance), the unscaled dot product has variance proportional to `d_k`; scaling is motivated by avoiding large logits that can push softmax into low-gradient regions.
- Multi-head attention uses distinct learned projections and parallel attention operations over different representation subspaces.
- Attention weights alone should not be equated with causal explanations or complete explanations of model predictions.

### Evidence

1. Vaswani et al., *Attention Is All You Need*, §3.2.1–3.2.2 (NeurIPS 2017): https://proceedings.neurips.cc/paper/7181-attentionis-all-you-need.pdf  
   Supports the formula, the conditional variance argument, the softmax-gradient motivation and the multi-head construction.
2. Jain & Wallace, *Attention is not Explanation* (NAACL-HLT 2019): https://aclanthology.org/N19-1357/  
   Reports that attention weights may be poorly aligned with other feature-importance measures and that substantially different attention distributions can yield equivalent predictions.
3. Wiegreffe & Pinter, *Attention is not not Explanation* (EMNLP-IJCNLP 2019): https://aclanthology.org/D19-1002/  
   Important counterpoint: the interpretation debate depends on what counts as an explanation and on the tests used. Avoid teaching a categorical claim that attention can never be informative.

### Review decision

**Technically supported with a wording qualification.** The expected answer should say that attention weights alone do not establish causal importance or provide a complete explanation. It should not assert that attention is never interpretable. The scaling explanation must retain its simplifying assumptions; it is not a complete derivation of optimization behaviour.

## 2. KV cache and autoregressive inference

### Claims checked

- In causal decoding, prior-token keys and values are retained and reused per attention layer.
- At a new decoding step, the current query still attends over the cached prefix keys and values plus the current position. The cache avoids recomputing prior K/V projections; it does not eliminate attention over the prefix.
- A first-order memory estimate for a conventional dense KV cache is:

  `M_KV ≈ 2 × L × B × T × H_KV × D_head × S`

  where `L` is the number of cached layers, `B` the number of active sequences, `T` the cached sequence length, `H_KV` the number of key/value heads, `D_head` the head dimension and `S` bytes per stored element. This assumes both K and V are stored at the same precision and ignores allocator, metadata, padding, replication, sharding and implementation overhead.
- With grouped-query or multi-query attention, `H_KV` can be smaller than the number of query heads. Using the query-head count in the formula would overestimate cache memory in those architectures.
- Cache strategies create different memory, compilation, allocation and latency trade-offs. Sliding-window and other non-standard attention/state-space layers can have different cache behaviour.

### Evidence

1. Hugging Face Transformers, *How caching works*: https://huggingface.co/docs/transformers/main/cache_explanation  
   Explains per-layer K/V reuse, incremental decoding and the fact that the current query uses cached past K/V. The URL points to living `main` documentation, not an immutable version.
2. Hugging Face Transformers, *Cache strategies*: https://huggingface.co/docs/transformers/main/kv_cache  
   Documents Dynamic, Static and Quantized cache trade-offs, sliding-window/chunked layers, and model-specific cache behaviour. Also a living documentation URL.
3. Versioned Transformers v4.57.0 cache explanation: https://huggingface.co/docs/transformers/v4.57.0/cache_explanation  
   Gives a versioned description of cache update and the concatenation of past and current K/V in attention.

### Review decision

**Mechanism supported; memory model is an explicit approximation.** Retain the current question's caveat that layouts and serving implementations vary. Add `H_KV` (not generic attention-head count) to the formula and explicitly state the equal-precision assumption. Do not promise that caching always improves end-to-end throughput: it reduces redundant computation but consumes memory and can constrain concurrency or induce offloading. Ask candidates to identify the actual workload bottleneck.

### Suggested rubric precision

A strong memory-model answer may give a verbal scaling argument rather than a memorized formula, but it must distinguish KV heads from query heads when the architecture uses GQA/MQA. A strong serving answer separates prefill from decode and names the relevant SLO/throughput measurements.

## 3. RAG failure diagnosis and evaluation

### Claims checked

- Retrieval relevance, answer faithfulness/grounding and answer relevance are distinct evaluation dimensions.
- Retrieval recall/coverage and ranking quality should not be collapsed into answer correctness.
- Automated LLM judges are evaluators with their own error modes, not ground truth.
- A small human-labelled validation set can be used to estimate or correct evaluator error; it does not eliminate the need to inspect domain shift and label quality.
- Oracle-context tests are diagnostic counterfactuals, but changing the context can alter prompt length, ordering and generation behaviour; they do not prove a single root cause without controls.

### Evidence

1. Saad-Falcon et al., *ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems* (NAACL-HLT 2024): https://aclanthology.org/2024.naacl-long.20/  
   Separates context relevance, answer faithfulness and answer relevance; uses LM judges and prediction-powered inference with a human-annotated validation set. The repository's corresponding source record is `saad-falcon-etal-ares-rag-evaluation-2024`, which is only partially scanned.
2. Ragas, *Available metrics*: https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/  
   Lists separate metrics for context precision, context recall, response relevancy and faithfulness, among others. This is living documentation; metric names, implementations and APIs may evolve.
3. Ragas, official Context Precision documentation: https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/  
   Relevant to ranking/order-sensitive retrieval evaluation. The project source record `ragas-official-evaluation-metrics-docs` records a limited inspection of Context Precision, Context Recall and migration guidance, not a package execution.
4. OpenClassrooms, *Mettez en place un RAG pour un LLM*: https://openclassrooms.edu/fr/courses/8532116-mettez-en-place-un-rag-pour-un-llm  
   Useful French pedagogical support. The source record says only selected lessons and initial Ragas metric definitions were inspected; it is not the primary authority for the full diagnostic rubric.

### Review decision

**The diagnostic decomposition is sound; evaluation claims need careful phrasing.** ARES supports the separation of evaluation dimensions and the use of human-labelled validation for automated judges. Ragas provides practical metric definitions, but no metric should be presented as a complete or unbiased measure of system quality. The question should explicitly accept different valid metric suites if the candidate explains what each metric measures and what it misses.

### Suggested rubric precision

A score of 2 for measurement requires (a) at least one retrieval-stage measure, (b) a separate answer/grounding measure, and (c) a credible evaluation-set design with answerable, unanswerable or ambiguous cases as appropriate. Do not require Ragas or ARES by name.

## 4. Revisions required in the pilot

1. Add the source IDs and claim-specific citations below each question's evidence section.
2. Correct the KV-cache memory formula to use `H_KV` and state its assumptions.
3. Qualify the attention interpretability wording so it does not turn a contested literature into an absolute.
4. In RAG, state explicitly that automatic metrics and LLM judges are fallible, and that retrieval and generation metrics answer different questions.
5. Keep the pilot as reviewed-draft material pending a second technical reviewer. The current review is desk-based and cannot establish inter-rater reliability or psychometric validity.

## 5. Evidence-to-question map

| Question | Existing source IDs in `data/sources.yml` | Additional primary references reviewed here |
|---|---|---|
| Transformer attention | `nishanthan-k-qkv-transformers-devto` (introductory, partially scanned) | Vaswani et al. 2017; Jain & Wallace 2019; Wiegreffe & Pinter 2019 |
| KV cache | `huggingface-transformers-kv-cache-explanation` (living main docs, partially scanned, deferred) | Hugging Face versioned v4.57.0 cache explanation; current cache strategies documentation |
| RAG | `dailydose-foundations-rag-2024`; `ragas-official-evaluation-metrics-docs`; `saad-falcon-etal-ares-rag-evaluation-2024`; `openclassrooms-rag-course` | ARES NAACL 2024; official Ragas metric documentation |

No source scan status in the canonical catalogue is changed by this review. A URL checked during this review does not automatically mean the corresponding source record has been fully scanned or integrated.
