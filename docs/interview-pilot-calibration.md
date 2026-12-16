# Calibration of the first LLM interview questions

**Status:** desk-based calibration aid; not empirical validation  
**Related material:** [question bank design](interview-question-bank-design.md) · [three-question pilot](interview-pilot-three-questions.md)  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

This document checks whether the three pilot rubrics distinguish levels of technical mastery using observable evidence. The sample answers are deliberately short excerpts, not scripts to memorize. A candidate should not receive extra credit merely for verbosity, confidence, jargon, or reproducing the wording below.

## Scoring protocol

- Score each of the four question-specific dimensions independently: 0 (insufficient), 1 (adequate), or 2 (strong).
- Record one or two pieces of answer evidence for each score. A score without evidence is not auditable.
- Use the question's stated interpretation bands only as provisional guidance; do not compare totals across different questions as if they measured one latent ability.
- If the candidate corrects an initial error after a neutral probe, record both the initial error and the correction. The probe should not silently erase the evidence of independent reasoning difficulty.
- Do not penalize a candidate for using a different but technically valid formulation, implementation, or example.
- If a dimension is not assessable because the interviewer omitted a necessary prompt, mark it not observed rather than assigning zero.

## Q1 — Transformer attention

Dimension order: computation · Q/K/V roles · scaling · heads and limitations.

### Insufficient response

> Attention compares tokens and decides which ones are important. Q, K and V are basically three embeddings. The model divides by the dimension to make the values smaller. Multiple heads let it understand different things, such as grammar and meaning. The attention map shows which words caused the answer.

Indicative scores: **0 / 0 / 0 / 0 = 0/8**.

Evidence:
- No account of projections, score normalization or value aggregation.
- Q, K and V are conflated.
- Scaling is stated incorrectly; division by the dimension is not the standard formula.
- Claims fixed semantic roles for heads and treats attention weights as causal explanations.

An interviewer may probe whether the candidate can recover the mechanism, but should not infer competence from familiarity with terminology.

### Adequate response

> The input is projected into Q, K and V. Q and K are multiplied to obtain compatibility scores, which are scaled by the square root of the key dimension and passed through softmax. The resulting weights combine V. Several heads perform this operation with different projections. The scaling helps prevent large dot products from making softmax too sharp. Attention weights are useful to inspect, but do not by themselves prove why the model produced an answer.

Indicative scores: **1 / 1 / 1 / 1 = 4/8**.

Evidence:
- Correct high-level computation, but no clear account of masking or matrix dimensions.
- Roles are directionally correct but not explained in enough detail to distinguish matching from content aggregation.
- Gives the right scaling intuition without stating assumptions or relating it to gradient behaviour.
- Identifies an interpretability limitation but does not explain head diversity or causal inference limitations in depth.

### Strong response

> For an input representation matrix X, learned projections produce Q, K and V. The logits are QKᵀ divided by √d_k; after applying the relevant mask and row-wise softmax, the weights multiply V. Q supplies the position-specific query, K supplies the features against which queries are matched, and V supplies the content aggregated. Under a simplified variance argument, the dot-product variance grows with d_k, so scaling controls logit magnitude and helps avoid saturated softmax distributions and weak gradients. Multiple heads use separate projections and can learn different interaction subspaces, but their roles are not guaranteed to map cleanly to human concepts. Attention weights describe one routing/aggregation operation; they do not capture all residual, MLP and downstream computation, and are not by themselves causal explanations.

Indicative scores: **2 / 2 / 2 / 2 = 8/8**.

Evidence:
- Gives the computation, masking and aggregation in a coherent order.
- Distinguishes query/key matching from value aggregation.
- States the scaling argument with an explicit qualification.
- Explains multi-head projections and avoids overclaiming interpretability.

### Calibration decision

The rubric separates a correct formula from deeper understanding. A candidate who writes the equation correctly but cannot explain Q/K/V should not receive a strong score for the roles dimension. Conversely, a concise verbal explanation can earn full credit if it contains the same evidence. The score for heads and limitations should not require the candidate to recite a particular interpretability paper.

## Q2 — KV cache and inference trade-offs

Dimension order: cache mechanism · memory model · serving behaviour · trade-offs.

### Insufficient response

> The KV cache stores the prompt so the model does not need to look at it again. It makes inference faster and uses more memory. Quantization makes it smaller without affecting quality. A faster GPU should solve performance problems.

Indicative scores: **0 / 0 / 0 / 0 = 0/8**.

Evidence:
- Describes cached text rather than per-layer keys and values.
- Gives no variables or scaling relation for memory.
- Does not distinguish prefill from decode or latency from throughput.
- Makes unsupported claims about quantization and hardware.

### Adequate response

> During autoregressive decoding, the model keeps the keys and values from previous tokens so it does not recompute those projections for the whole prefix each time. The cache grows with sequence length and batch size. It can reduce repeated work but consumes GPU memory, which can limit concurrent requests. Quantizing the cache or using fewer KV heads can reduce memory, although quantization may affect quality.

Indicative scores: **1 / 1 / 1 / 1 = 4/8**.

Evidence:
- Correctly identifies cached K/V and avoided projection recomputation.
- Identifies relevant memory drivers but provides no quantitative approximation.
- Recognizes concurrency pressure but does not distinguish prefill and decode metrics.
- Names two plausible levers and a quality trade-off, but does not connect them to a measured bottleneck.

### Strong response

> Each layer retains K/V tensors for prior positions. At the next decoding step, the new token's K/V are appended and the current query attends over the cached prefix; the cache avoids recomputing old K/V projections, not reading the prefix or performing all attention work. A first-order memory estimate is two tensors times layers, cached positions, KV heads, head dimension, bytes per element and active sequences. Longer contexts and concurrency therefore compete directly for memory capacity and bandwidth. I would separate prompt prefill and token decode, then measure time-to-first-token, inter-token latency, throughput, cache occupancy and memory pressure. GQA/MQA reduce KV-head count architecturally; cache quantization reduces bytes per element but can introduce error; paging helps allocation and fragmentation. I would choose only after locating whether the constraint is capacity, bandwidth, compute or scheduling.

Indicative scores: **2 / 2 / 2 / 2 = 8/8**.

Evidence:
- Correctly explains what remains in the attention computation.
- Provides a defensible memory scaling relation and identifies assumptions.
- Separates prefill/decode and chooses workload-relevant metrics.
- Matches optimizations to bottlenecks and names their trade-offs.

### Calibration decision

The memory formula is strong evidence, but should not become a memorization gate. A candidate who correctly reasons through all scaling variables without writing a formula may still earn a 2. Similarly, do not require familiarity with a particular serving framework. The decisive distinction is whether the candidate understands the cached tensors, residual computation, and workload-dependent constraints.

## Q3 — RAG failure diagnosis

Dimension order: failure decomposition · diagnostic tests · measurement · intervention reasoning.

### Insufficient response

> I would improve the embeddings, increase top-k and use a better LLM. If the answer is wrong, the model probably hallucinated. I would test it on a few examples and compare the answers.

Indicative scores: **0 / 0 / 0 / 0 = 0/8**.

Evidence:
- Treats the pipeline as one component and assumes generation is at fault.
- No stage-isolating test or trace of the final prompt.
- Uses a small anecdotal sample and answer comparison only.
- Proposes simultaneous changes without causal attribution.

### Adequate response

> I would first check whether the correct document is retrieved. Then I would inspect whether the retrieved text is actually included in the prompt, including truncation. Finally I would give the correct passage directly to the model to see whether it can answer. I would test a set of questions and compare retrieval results and answer accuracy before and after a change.

Indicative scores: **1 / 1 / 1 / 1 = 4/8**.

Evidence:
- Separates the three main stages.
- Proposes relevant checks and an oracle-context test.
- Recognizes the need for a set of cases, but does not define negative controls or stage-specific metrics.
- Uses a sensible sequence but does not discuss confounders introduced by changing the prompt/context.

### Strong response

> I would freeze the query, corpus and index version, retrieval configuration, retrieved chunks, ranking, assembled prompt, model version and decoding settings. First, verify that the answer-bearing passage is indexed and appears in retrieval; separate candidate recall from ranking. Second, compare retrieved chunks with the exact prompt after filtering, ordering and token-budget truncation. Third, inject the known relevant passage as an oracle-context intervention and test the same model with controlled prompting. If that works, inspect the retrieval and assembly stages; if it fails, investigate prompt conflicts, evidence interpretation and generation. I would repeat this across answerable, unanswerable and ambiguous queries, measuring retrieval recall/ranking separately from answer correctness, groundedness and abstention. I would vary one factor at a time and treat oracle-context results cautiously because changing context can also change length and ordering.

Indicative scores: **2 / 2 / 2 / 2 = 8/8**.

Evidence:
- Defines reproducible stage boundaries and captures the actual model input.
- Uses discriminating tests and understands the limitations of oracle context.
- Measures retrieval and answer quality separately, with negative/ambiguous cases.
- Links interventions to evidence and controls confounding factors.

### Calibration decision

The rubric should reward diagnostic isolation, not the number of named tools or retrieval techniques. A candidate need not list every metric or intervention to score strongly. However, a response that never inspects the final prompt delivered to the model cannot receive a strong score for failure decomposition or diagnostic tests.

## Cross-question consistency check

| Question | Weak | Adequate | Strong | What distinguishes levels most clearly |
|---|---:|---:|---:|---|
| Attention | 0/8 | 4/8 | 8/8 | Correct computation, role separation, qualified scaling and interpretability claims |
| KV cache | 0/8 | 4/8 | 8/8 | Cached tensors vs remaining work; memory scaling; serving metrics and trade-offs |
| RAG diagnosis | 0/8 | 4/8 | 8/8 | Stage isolation; exact prompt inspection; controlled interventions and separate metrics |

The examples produce an intentionally clear 0/4/8 separation. This is a face-validity check only: it does not establish inter-rater reliability, predictive validity, fairness, or a calibrated hiring threshold.

## Practical calibration protocol before production use

1. Ask at least two reviewers with relevant LLM expertise to score the same anonymized sample answers independently.
2. Compare dimension-level disagreements, not only total scores.
3. Revise rubric wording where reviewers use different evidence to justify the same score.
4. Test borderline answers, including technically correct but incomplete answers and answers that self-correct after a probe.
5. Record reviewer notes and rubric revisions in the public question-bank development history; keep any identifiable candidate answers and outcomes in private `career-knowledge`.
6. Do not set hiring cut-offs from this pilot. First establish the intended use, reviewer consistency and appropriate evidence base.

## Decision after desk review

- The three rubrics are sufficiently distinct to proceed to expert review and sample-answer trials.
- No scoring dimension should be interpreted as a universal competency score across questions.
- The current 0–2 anchors are a compact pilot instrument, not a validated psychometric scale.
- Do not create the canonical question registry until expert review has resolved technical accuracy, resource coverage, and rubric ambiguity.
