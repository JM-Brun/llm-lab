# Borderline cases and evidence audit for the LLM interview pilot

**Status:** desk-based stress test; not empirical calibration  
**Related material:** [question bank design](interview-question-bank-design.md) · [three-question pilot](interview-pilot-three-questions.md) · [initial calibration](interview-pilot-calibration.md)  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

This document tests the current 0–2 anchors against responses that are neither clearly weak nor clearly strong. The examples are hypothetical calibration cases, not candidate data or validated scoring standards.

## Scoring rules exposed by the borderline test

1. Score each dimension from evidence in the response, not from overall impression.
2. A correct formula or term is not sufficient for a strong score if the candidate cannot explain its role or assumptions.
3. Do not require one exact notation, framework, metric list, or implementation.
4. Distinguish an independently produced answer from one reached only after a probe. Record both; score the demonstrated final understanding and annotate the level of prompting.
5. A neutral probe may clarify an answer; it must not supply the missing reasoning. If the interviewer materially leads the candidate, mark the relevant evidence as prompted.
6. Where a question does not elicit a dimension, mark it not observed rather than zero.

## Q1 — Transformer attention

Dimension order: computation · Q/K/V roles · scaling · heads and limitations.

### Borderline A — correct equation, shallow mechanism

> The operation is softmax of QK transpose divided by square root of d, multiplied by V. This is attention. The three matrices are learned and multiple heads improve the representation.

**Indicative profile:** computation **1–2**; Q/K/V roles **0–1**; scaling **0–1**; heads and limitations **0–1**.

**Why it is borderline:** the equation is correct, but the answer does not establish whether the candidate understands the row-wise normalization, the roles of Q/K versus V, or why the scale is used. Do not award 2 for computation solely because the expression is recognizable: ask the candidate to narrate the tensor flow and state what the weights multiply. If they can do so without being led, a 2 may be justified. The remaining dimensions must be scored independently.

### Borderline B — sound mechanism, overclaim about interpretability

> Queries are matched against keys, the normalized weights aggregate values, and heads use different projections. Attention maps show which input tokens caused a particular output, so they explain the model's decision.

**Indicative profile:** computation **1–2**; Q/K/V roles **2**; scaling **not observed or 0–1**; heads and limitations **0–1**.

**Why it is borderline:** the Q/K/V distinction is clear, but the causal interpretation claim is too strong. A strong answer should recognize that attention weights describe one component of information routing and are not, by themselves, a causal explanation of the model's output. Do not let a technically good mechanism answer conceal a material interpretability misconception.

**Anchor clarification:** a score of 2 for heads and limitations requires both a valid account of multi-head projections and at least one well-qualified limitation; merely naming multiple heads is not enough.

## Q2 — KV cache and inference trade-offs

Dimension order: cache mechanism · memory model · serving behaviour · trade-offs.

### Borderline A — correct scaling, incorrect computation saved

> The cache stores K and V for every layer and token. Memory grows with layers, context length, KV heads, head dimension, precision and batch size. This means we can skip attention over earlier tokens entirely.

**Indicative profile:** cache mechanism **1**; memory model **2**; serving behaviour **0–1**; trade-offs **not observed**.

**Why it is borderline:** the memory drivers are correctly identified, but the final claim overstates the computation avoided. The current token still attends over cached keys and uses cached values; the cache avoids recomputing prior K/V projections, not all attention against the prefix. A candidate who corrects this distinction after a neutral request to trace one decoding step demonstrates useful understanding, but the initial misconception should remain in the interviewer notes.

### Borderline B — correct systems intuition, no formula

> Longer contexts and more concurrent sequences increase cache pressure. I would measure cache occupancy, memory bandwidth, time-to-first-token and inter-token latency. If capacity is limiting, fewer KV heads or cache quantization may help; if allocation is the issue, paging may help.

**Indicative profile:** cache mechanism **1–2** if the stored tensors and reuse are explained elsewhere; memory model **1–2**; serving behaviour **2**; trade-offs **2** if the bottleneck distinction is justified.

**Why it is borderline:** absence of an explicit formula must not cap the memory score at 1. If the candidate correctly explains the variables and their direction of effect, that can be strong evidence. Conversely, simply listing variables without explaining how they affect memory is not enough for 2. A strong trade-off score requires matching an intervention to a measured constraint and acknowledging relevant costs.

**Anchor clarification:** accept a verbal scaling argument as equivalent to a formula when it identifies the same principal factors and assumptions. Do not require framework-specific implementation knowledge.

## Q3 — RAG failure diagnosis

Dimension order: failure decomposition · diagnostic tests · measurement · intervention reasoning.

### Borderline A — oracle context used, but confounded

> I would put the correct passage into the prompt. If the model then answers correctly, retrieval was the problem; otherwise generation was the problem.

**Indicative profile:** failure decomposition **1**; diagnostic tests **1**; measurement **0–1**; intervention reasoning **0–1**.

**Why it is borderline:** oracle context is a useful discriminating intervention, but this conclusion is too binary. Direct injection also changes prompt length, ordering and possibly instruction interactions. It does not isolate retrieval from context assembly unless the actual production prompt and the intervention are compared carefully. It also says nothing about whether the original retrieved passage was truncated or filtered before generation.

### Borderline B — good traces, weak evaluation design

> I would log the query, retrieved chunks, scores and final prompt, then compare the result before and after changing top-k on ten examples. I would inspect retrieval recall and answer accuracy.

**Indicative profile:** failure decomposition **2**; diagnostic tests **1–2**; measurement **1**; intervention reasoning **1**.

**Why it is borderline:** the trace is useful and retrieval recall is separated from answer accuracy. However, ten examples may be inadequate or unrepresentative, and the answer does not describe labels, answer-absent cases, ambiguity, slices, or controls. The number ten is not automatically disqualifying; the missing point is the lack of a rationale for sample composition and uncertainty. A strong response should define a representative evaluation set and relevant negative controls, not merely increase its size.

**Anchor clarification:** a score of 2 for measurement requires stage-specific measures and a credible evaluation design, including relevant answerable/unanswerable or ambiguous cases. Do not require a fixed sample size.

## Prompted self-correction: scoring example

A candidate initially says that the KV cache stores the prompt text. The interviewer asks: “At one decoder layer, what tensors are reused at the next generation step?” The candidate then explains that prior keys and values are retained per layer, the new token's K/V are appended, and the current query still attends over the cached prefix.

Record:
- **Initial evidence:** conflated text context with cached tensors.
- **Probe:** neutral and non-leading; it asks for a concrete decoding-step trace.
- **Final evidence:** correctly describes per-layer K/V reuse and remaining attention.
- **Assessment note:** understanding demonstrated after a probe; independent retrieval of the mechanism was not demonstrated initially.

The rubric score should reflect the demonstrated mechanism, while the interview record separately captures prompting. Do not apply a blanket numerical penalty: the purpose of the probe is to expose the kind of support required, not to manufacture a false precision.

If the interviewer instead says “the cache stores keys and values; explain why,” the answer is substantially prompted and cannot be treated as independent evidence for identifying the cached tensors.

## Evidence and resource coverage audit

A focused inspection distinguishes three different kinds of support: canonical concept links to learning pages, non-page implementation resources in `data/resources.yml`, and external evidence in `data/sources.yml`. The latter two must not be conflated.

| Pilot question | Existing canonical support | Coverage assessment |
|---|---|---|
| Transformer attention | Non-page resource `transformer-block-module`; source `nishanthan-k-qkv-transformers-devto`; related Q/K/V and scaled-dot-product-attention pages | Existing local implementation plus multiple source records. The DEV source is introductory and partially scanned; it should not be the sole technical authority. |
| KV cache | Source `huggingface-transformers-kv-cache-explanation`; concepts `kv-cache`, `key`, `value`; generation and complexity learning pages | Relevant documentation exists, but its recorded integration status is deferred and the scan is partial. It is not yet a sufficient basis for every serving claim in the question. |
| RAG diagnosis | Concept-linked pages `fr/rag-memory-boundaries` / `en/rag-memory-boundaries`; sources `dailydose-foundations-rag-2024`, `ragas-official-evaluation-metrics-docs`, `saad-falcon-etal-ares-rag-evaluation-2024` (plus retrieval-focused papers) | RAG support does exist. ARES and Ragas are directly relevant to evaluation; the OpenClassrooms course is partially scanned and its evaluation lesson was inspected through initial Ragas metric definitions. These records are still only partially scanned, so their scope and limitations must be respected. |

This audit is deliberately conservative. A concept or page reference is not equivalent to a reviewed external source. Nor should a question cite an implementation resource as if it were a general research authority. The RAG source inventory is richer than the first keyword pass suggested; source IDs and scan limitations have now been checked at the record level.

### Consequences

- Keep the three questions as pilot documents; do not yet promote them into a canonical registry.
- For attention, add or confirm a technically authoritative source supporting the variance/scaling argument and the limitations of interpreting attention weights.
- For KV cache, review the existing Hugging Face source at a pinned revision and verify claims about memory, decode behaviour and implementation variants against appropriate primary documentation or code.
- For RAG, use `saad-falcon-etal-ares-rag-evaluation-2024` and `ragas-official-evaluation-metrics-docs` as starting points for evaluation claims, while recording that the ARES paper has only been partially scanned and Ragas metrics were not executed. The OpenClassrooms course is useful pedagogically but is not a substitute for primary evidence.
- Link source IDs only after checking their exact canonical IDs, status and scope. Do not create placeholder IDs or silently treat a learning page as an external source.

## Decision

The stress test exposes three rubric refinements: (1) score equation recognition separately from mechanistic explanation; (2) accept sound verbal memory scaling without requiring a memorized formula; and (3) require RAG diagnosis to account for confounding in oracle-context tests and for evaluation-set composition.

The three questions remain suitable for expert review, but source coverage—especially for RAG—and reviewer agreement on borderline cases remain open. No canonical registry, validator, CI job or hiring threshold should be introduced on the basis of this desk review.
