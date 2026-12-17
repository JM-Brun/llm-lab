# Interview pilot — three fully specified LLM questions

**Status:** pilot draft; not yet part of a canonical question registry  
**Parent design:** [interview question bank design](interview-question-bank-design.md)  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

This document turns three high-value prompts into reviewable interview items. It deliberately tests different forms of competence: mechanistic understanding, inference-systems reasoning, and end-to-end diagnosis. The answer outlines are assessment references, not scripts candidates must reproduce verbatim.

---

## Q1 — Transformer attention: from equation to limitations

**ID proposal:** `transformer-attention-mechanism`  
**Domain:** `architectures-mechanisms`  
**Difficulty:** intermediate → advanced  
**Duration:** 10–12 minutes  
**Type:** mechanism explanation + mathematical reasoning  
**Concept anchors:** `self-attention`, `attention-score`, `attention-weight`, `scaled-dot-product-attention`, `multi-head-attention`, `attention-mask`

### Prompt — FR

Dans un Transformer, expliquez le calcul de l'auto-attention à produit scalaire mise à l'échelle, depuis les représentations d'entrée jusqu'à la sortie. Quel est le rôle distinct de Q, K et V ? Pourquoi divise-t-on les scores par la racine de la dimension des clés ? Expliquez ensuite l'intérêt de plusieurs têtes et deux limites importantes de l'interprétation habituelle de l'attention.

### Prompt — EN

In a Transformer, explain scaled dot-product self-attention from input representations to its output. What are the distinct roles of Q, K and V? Why are the scores divided by the square root of the key dimension? Then explain the purpose of multiple heads and two important limitations of the usual interpretation of attention.

### Expected answer — essential elements

1. For an input matrix `X`, learned projections produce `Q = XW_Q`, `K = XW_K`, and `V = XW_V` (ignoring biases and implementation-specific layout).
2. Pairwise compatibility scores are computed from query–key dot products. For key dimension `d_k`, the standard form is `softmax(QK^T / sqrt(d_k) + M)V`, where `M` represents an applicable mask (often additive with blocked positions assigned a very negative value).
3. Q expresses what a position is looking for; K expresses how a position can be matched; V carries the content aggregated after the weights are computed. This is a functional distinction, not three independently stored semantic labels.
4. Under a simplified independence/variance argument, dot-product variance grows with `d_k`; scaling helps keep logits in a range where softmax gradients do not become excessively small. The candidate should state that this is an intuition under assumptions, not a complete account of training dynamics.
5. Multiple heads use different learned projections and can represent different interaction patterns/subspaces. Avoid claiming that each head necessarily corresponds to a clean human-interpretable linguistic relation.
6. A causal mask prevents a decoder position from attending to future positions during autoregressive training/inference. Other masks can encode padding or application-specific constraints.

### Strong-answer extensions

- Distinguishes attention scores (pre-normalization compatibility) from attention weights (normalized coefficients).
- Explains that attention mixes value vectors and is embedded in a larger block with residual paths, normalization and feed-forward transformations.
- Notes the quadratic growth in pairwise attention interactions with sequence length for standard dense self-attention, while qualifying that alternative attention designs change the trade-off.
- Distinguishes attention weights as a routing/aggregation mechanism from a faithful explanation of model decisions. Attention alone does not establish causal feature importance or explain the full computation.

### Follow-up probes

- What changes if the causal mask is removed during next-token training?
- If all query–key scores have very large magnitude, what can happen to the softmax and gradients?
- Does a high attention weight prove that the attended token caused the output? What additional evidence would you seek?

### Common failure modes

- Treats Q, K and V as interchangeable embeddings.
- Omits the scaling term or cannot explain its purpose.
- Confuses attention scores with attention weights.
- Claims each head has a fixed, human-readable semantic role.
- Equates an attention map with a causal explanation.

### Scoring rubric

| Dimension | 0 — insufficient | 1 — adequate | 2 — strong |
|---|---|---|---|
| Computation | Cannot describe the data flow or equation | Correctly describes projections, scores, softmax and value aggregation | Gives a coherent shape-aware account and handles masks correctly |
| Q/K/V roles | Conflates the roles | Gives the matching and aggregation distinction | Explains roles precisely without anthropomorphic overclaiming |
| Scaling | No explanation or incorrect claim | Gives the variance/logit intuition | States assumptions and connects scale to softmax saturation/gradients |
| Heads and limitations | Treats heads as magic or interpretable by default | Explains parallel projected attention and one limitation | Explains subspace diversity and distinguishes attention from causal explanation |

**Interpretation:** 0–2 = weak; 3–5 = workable but gaps remain; 6–8 = strong. A high score requires correctness in the computation dimension; polished communication cannot compensate for a wrong mechanism.

### Evidence and links to existing knowledge

- Canonical concepts: `self-attention`, `attention-score`, `attention-weight`, `scaled-dot-product-attention`, `multi-head-attention`, `attention-mask`.
- Existing learning paths referenced by the concept registry include `fr/scaled-dot-product-attention`, `en/scaled-dot-product-attention`, `fr/queries-keys-values`, and `en/queries-keys-values`.
- External evidence: `nishanthan-k-qkv-transformers-devto` is an introductory, partially scanned source; do not treat it as the sole authority.
- Primary reference: Vaswani et al., *Attention Is All You Need*, §3.2.1–3.2.2 (2017), https://proceedings.neurips.cc/paper/7181-attentionis-all-you-need.pdf — scaled-dot-product formula, conditional variance argument and multi-head projections.
- Interpretability debate: Jain & Wallace, *Attention is not Explanation* (2019), https://aclanthology.org/N19-1357/; Wiegreffe & Pinter, *Attention is not not Explanation* (2019), https://aclanthology.org/D19-1002/. The defensible conclusion is not that attention can never be informative, but that attention weights alone do not establish causal importance or provide a complete explanation.
- The concept registry remains authoritative for concept definitions and learning-resource links; this interview item must not duplicate those definitions as a second ontology.

---

## Q2 — KV cache: inference benefit, memory cost and bottlenecks

**ID proposal:** `kv-cache-inference-tradeoffs`  
**Domain:** `inference-efficiency`  
**Difficulty:** intermediate → advanced  
**Duration:** 10–12 minutes  
**Type:** mechanism explanation + architecture trade-off  
**Concept anchors:** `kv-cache`, `autoregressive-generation`, `inference-time-compute`, `quantization`

### Prompt — FR

Un modèle Transformer génère une réponse token par token. Expliquez précisément ce que conserve le KV cache et quel recalcul il évite. Puis analysez ses coûts mémoire et ses effets sur la latence et le débit lorsque la longueur du contexte, le nombre de couches ou le nombre de requêtes simultanées augmentent. Citez au moins deux leviers d'optimisation et leurs compromis.

### Prompt — EN

A Transformer generates a response one token at a time. Explain exactly what the KV cache stores and which recomputation it avoids. Then analyse its memory cost and its effects on latency and throughput as context length, layer count, or concurrent request count increase. Give at least two optimization levers and their trade-offs.

### Expected answer — essential elements

1. In causal autoregressive decoding, the keys and values computed for previous positions are reused at later decoding steps. The cache is maintained per layer (and per relevant attention head/group); the exact layout depends on the implementation.
2. Without a cache, the model would repeatedly recompute key/value projections for the already processed prefix at each generation step. With a cache, the new token's K/V are computed and appended, while the query for the current step attends to cached previous K/V plus the current position.
3. The cache does not eliminate attention over the prefix: the current query still has to interact with cached keys and aggregate cached values. It reduces redundant projection/recomputation, not the need to read and use the relevant history.
4. A useful approximate memory relation is `M_KV ≈ 2 × N_layers × batch_size × N_tokens × N_KV_heads × d_head × bytes_per_element`. This assumes K and V use the same precision and excludes allocator/metadata overhead, padding, replication and implementation-specific layout. `N_KV_heads` is the number of key/value heads (which may be smaller than query-head count with GQA/MQA), not necessarily the total number of attention heads.
5. Longer contexts, more layers, more KV heads, higher precision and more concurrent sequences increase memory demand. Cache pressure can constrain batch size or cause memory movement/offloading and throughput degradation.
6. Distinguishes prefill (processing the prompt, often highly parallel) from decode (sequential token generation, often sensitive to memory bandwidth and per-token latency). The bottleneck depends on model, hardware, context and serving workload.

### Strong-answer extensions

- Grouped-query attention or multi-query attention reduces the number of distinct KV heads and therefore cache size, with architectural quality/compatibility trade-offs.
- KV quantization reduces bytes per cached value but introduces quantization error and implementation complexity.
- Paged/block-based cache allocation can reduce fragmentation and improve scheduling; it does not make the underlying information free.
- Sliding-window or bounded-context attention can cap cache growth where the model architecture and task permit it, but can discard useful long-range information.
- Prefix caching or shared-prefix reuse can reduce duplicated work/storage across requests with common prefixes, subject to correctness and isolation constraints.
- Distinguishes time-to-first-token, inter-token latency and aggregate throughput rather than treating 'latency' as a single metric.

### Follow-up probes

- If the context length doubles, what happens to KV memory under otherwise fixed conditions?
- Why might a server with a faster GPU still be bottlenecked by KV cache traffic?
- What is the difference between reducing the number of KV heads and quantizing the cache?
- Which measurements would you collect before deciding to enable cache quantization?

### Common failure modes

- Says the cache stores generated tokens or the whole conversation text rather than per-layer keys and values.
- Claims KV caching removes all repeated attention computation.
- Discusses only model-weight memory and ignores cache memory.
- Assumes quantization is lossless or has no workload-dependent quality impact.
- Reports a single latency number without separating prefill, time-to-first-token and decode behaviour.

### Scoring rubric

| Dimension | 0 — insufficient | 1 — adequate | 2 — strong |
|---|---|---|---|
| Cache mechanism | Cannot identify cached tensors | Correctly explains reuse of prior K/V | Explains per-layer reuse and what computation remains |
| Memory model | Ignores scaling variables | Identifies context, layers, heads and precision | Gives a sound approximate formula and explains assumptions |
| Serving behaviour | Confuses prefill and decode | Identifies distinct phases and concurrency effects | Connects workload, bandwidth, scheduling and service metrics |
| Trade-offs | Lists optimizations without costs | Explains two plausible levers and costs | Selects levers against a measured bottleneck and quality/SLO constraints |

**Interpretation:** 0–2 = weak; 3–5 = workable but gaps remain; 6–8 = strong. A high score requires a correct explanation of what is cached and what work remains.

### Evidence and links to existing knowledge

- Canonical concepts: `kv-cache`, `autoregressive-generation`, `inference-time-compute`, `quantization`.
- Existing learning paths referenced by the concept registry include `fr/generation`, `en/generation`, `fr/llm-computational-complexity`, and `en/llm-computational-complexity`.
- Canonical source: `huggingface-transformers-kv-cache-explanation` (living `main` documentation; partially scanned and deferred in the source catalogue): https://huggingface.co/docs/transformers/main/cache_explanation.
- Cache policy and implementation trade-offs: Hugging Face Transformers, *Cache strategies*: https://huggingface.co/docs/transformers/main/kv_cache. For a versioned cache-update explanation, see https://huggingface.co/docs/transformers/v4.57.0/cache_explanation.
- The approximate memory formula is an assessment aid, not a byte-exact specification. It assumes equal K/V precision and a conventional dense cache; adapt it for GQA/MQA, sliding-window layers, paging, sharding and allocator overhead. Cache reuse does not remove attention over the cached prefix and does not guarantee higher end-to-end throughput under every serving workload.

---

## Q3 — RAG failure: isolate retrieval, context and generation

**ID proposal:** `rag-retrieval-generation-diagnosis`  
**Domain:** `inference-efficiency`  
**Difficulty:** intermediate → advanced  
**Duration:** 12–15 minutes  
**Type:** applied system diagnosis + experimental design  
**Concept anchors:** `retrieval-augmented-generation`, `document-retrieval`, `context-injection`

### Prompt — FR

Un système RAG répond de manière incorrecte à une question dont la réponse figure pourtant dans le corpus documentaire. Décrivez une démarche expérimentale permettant de déterminer si l'échec vient de la récupération des documents, de la construction du contexte transmis au modèle ou de la génération. Pour chaque étape, indiquez les observations à collecter, un test discriminant et une intervention possible. Comment évitez-vous de conclure trop vite à partir d'un exemple isolé ?

### Prompt — EN

A RAG system answers a question incorrectly even though the answer is present in its document corpus. Describe an experimental procedure to determine whether the failure comes from document retrieval, construction of the context sent to the model, or generation. For each stage, state what to log, one discriminating test, and a possible intervention. How do you avoid drawing conclusions from a single example?

### Expected answer — essential elements

1. Establish a reproducible case: preserve the query, corpus/index version, retrieval configuration, retrieved chunks, ranking scores, prompt actually sent to the model, model/version, decoding settings and final answer.
2. Retrieval stage: verify that the answer-bearing passage exists in the indexed corpus and is retrievable. Inspect candidate recall, ranking, chunk boundaries, metadata filters, query formulation and reranker effects. A useful counterfactual is to supply a known relevant passage or inspect retrieval with a controlled query.
3. Context-construction stage: verify that retrieved passages survive filtering, truncation, deduplication and prompt assembly; inspect exact ordering and token budget. Compare the logged final prompt with the retrieval output. A controlled intervention is to inject the known answer-bearing passage directly into the context.
4. Generation stage: with the same model and controlled decoding, test whether the model can answer from the verified context. Inspect instruction conflicts, ambiguity, evidence attribution and whether the model ignores or misreads the evidence. Compare a minimal prompt with the production prompt.
5. Interpret interventions carefully: oracle context tests whether retrieval is a necessary cause of failure, but changing context can also alter prompt length/order and therefore generation. Change one factor at a time where feasible.
6. Build a labelled evaluation set that includes answerable, unanswerable and ambiguous queries; measure retrieval and answer quality separately. Report aggregate behaviour and relevant slices, not just a memorable failure.

### Strong-answer extensions

- Separates retrieval recall/coverage from ranking quality (e.g. whether a relevant passage appears at all versus whether it appears high enough to be used).
- Defines retrieval metrics appropriate to the task and separately evaluates answer correctness, groundedness/faithfulness and citation support.
- Uses stage-level traces with stable identifiers and privacy-aware logging; notes that logging full prompts/documents may expose sensitive data.
- Tests chunk size/overlap, lexical+dense hybrid retrieval, query rewriting, reranking, context ordering and context budget as distinct interventions rather than changing all at once.
- Includes negative controls: queries whose answers are absent, contradictory documents, stale documents, and distractor passages.
- Considers that the model may answer from parametric knowledge despite missing evidence; a correct answer alone does not prove that retrieval worked.

### Follow-up probes

- Retrieval returns the right passage, but it is truncated before the answer. Which subsystem owns the failure?
- The model answers correctly when given the passage manually, but not in production. What would you compare next?
- How would you measure whether a reranker improves the system rather than merely changing the retrieved list?
- What should the system do when no sufficiently relevant evidence is found?

### Common failure modes

- Immediately changes the embedding model without locating the failure stage.
- Treats retrieval score as proof of relevance or answer correctness.
- Inspects retrieved chunks but not the exact final prompt after truncation and templating.
- Uses one successful hand-crafted example as evidence of general improvement.
- Evaluates only answer fluency or exact-match correctness and ignores grounding and abstention.

### Scoring rubric

| Dimension | 0 — insufficient | 1 — adequate | 2 — strong |
|---|---|---|---|
| Failure decomposition | Treats RAG as one opaque component | Separates retrieval, context assembly and generation | Defines testable boundaries and captures the actual data flow |
| Diagnostic tests | Suggests broad tuning without controls | Proposes a discriminating test per stage | Uses counterfactual/oracle tests and understands their confounders |
| Measurement | Relies on anecdotal examples or one metric | Proposes a representative set and stage-specific metrics | Includes slices, negative controls, grounding and uncertainty |
| Intervention reasoning | Applies fixes without causal rationale | Matches interventions to suspected stages | Uses controlled changes and evaluates system-level side effects |

**Interpretation:** 0–2 = weak; 3–5 = workable but gaps remain; 6–8 = strong. A high score requires explicit inspection of the exact prompt delivered to the model and separation of retrieval from generation quality.

### Evidence and links to existing knowledge

- Canonical concepts: `retrieval-augmented-generation`, `document-retrieval`, `context-injection`.
- Existing learning pages referenced by the concept registry include `fr/rag-memory-boundaries` and `en/rag-memory-boundaries`.
- Existing canonical sources: `dailydose-foundations-rag-2024` (introductory, partially scanned); `openclassrooms-rag-course` (partially scanned); `ragas-official-evaluation-metrics-docs` (limited official metric-documentation review); `saad-falcon-etal-ares-rag-evaluation-2024` (ARES paper, partially scanned).
- ARES (Saad-Falcon et al., NAACL-HLT 2024): https://aclanthology.org/2024.naacl-long.20/ distinguishes context relevance, answer faithfulness and answer relevance, and uses a human-annotated validation set to address LM-judge errors.
- Ragas metric catalogue: https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/ lists distinct retrieval and generation-oriented measures. These are living docs; metric names and APIs may evolve. Metrics and LLM judges are fallible and must not be treated as ground truth.
- This question evaluates a diagnostic method, not one preferred RAG framework or vendor stack. Accept alternative metric suites when the candidate explains their target, limitations and validation.

---

## Pilot review checklist

- [ ] Confirm every concept anchor still exists and is the right dependency for the prompt.
- [ ] Confirm the relevant French and English learning pages cover the expected answer at sufficient depth.
- [ ] Review technical details and rubric anchors with a subject-matter reviewer.
- [ ] Trial the prompts against at least one weak, one adequate and one strong sample answer.
- [ ] Calibrate duration and scoring thresholds from the trial rather than assuming the first estimates are correct.
- [ ] Decide whether the items are ready to become canonical records in the future question registry.

## Review notes

- These three items intentionally test different things and should not be collapsed into a single generic score.
- A candidate may be strong in architecture but weaker in inference systems or experimental diagnosis; preserve dimension-level feedback.
- Candidate responses, scores, and preparation history must remain in private `career-knowledge`, never in this public repository.
