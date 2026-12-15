# Source review — Sebastian Raschka's LLM Memory Calculator

**Date:** 2026-12-15  
**Source record:** `sebastian-raschka-llm-memory-calculator-2026`  
**Status:** partially scanned; reviewed for bounded pedagogical use  
**Primary source:** [LLM Memory Calculator](https://sebastianraschka.com/llm-architecture-gallery/memory-calculator/)  
**Announcement:** [LinkedIn post, 15 December 2026](https://www.linkedin.com/posts/sebastianraschka_want-to-know-how-much-memory-an-open-weight-share-7538250591874031616-qv90/)

## 1. What the resource provides

The calculator estimates the logical payload occupied by model weights and the KV cache during inference. It lets the reader select a model, context length, batch size, weight precision and KV-cache precision. The updated presentation also places architecture diagrams alongside memory estimates.

This is an interactive engineering/reference tool, not a standalone explanation of all runtime memory requirements.

## 2. Source methodology

The calculator states:

```text
weight_bytes = parameter_count × weight_bits / 8

kv_cache_bytes =
    bf16_cache_bytes_per_token
    × context_tokens
    × batch_size
    × cache_bits / 16
```

The cache baseline is expressed as BF16 bytes per token; the precision ratio scales it to the selected cache bit width. Weight precision and KV-cache precision are independent.

Memory units:
- GiB = 2^30 bytes;
- GB = 10^9 bytes.

## 3. Accounting assumptions and exclusions

### Resident weights
- One resident copy of the counted model weights is assumed.
- All counted parameters remain resident, including all MoE experts.
- Active parameters per token describe computation, not total resident weight count.
- Weights are shared across batch sequences.

### KV cache
- Each sequence has its own cache; the simple estimate does not model shared prefixes or beam search.
- Cache growth scales with context tokens and batch size.
- Sliding-window and chunked layers may be projected as full retention when per-layer retention limits are unavailable; a runtime that evicts old entries can use less.
- Architecture notes may count persistent sparse-attention index keys and shared keys once.
- Fixed recurrent state, temporary index buffers and optional multi-token-prediction layers may be outside the estimate. A zero growing KV cache does not imply zero inference state.

### Precision and quantization
The raw bit-count estimate does not include quantization scales, zero points, padding or tensors retained at higher precision. Selecting a bit width does not establish that the model and runtime support that format.

### Runtime and hardware
The estimate excludes activations, prefill workspace, allocator reserves and other serving buffers. CPU offloading and multi-GPU distribution are not modeled. Therefore, weights + KV cache is a payload estimate, not a complete GPU-fit test.

## 4. Worked example: Qwen3 8B

For one sequence of 32,768 tokens at BF16:
- Weights: approximately 14.90 GiB (8 billion parameters × 16 bits).
- KV cache: 4.5 GiB.
- Combined logical payload: 19.40 GiB, before runtime overhead.

The per-token cache is derived from 36 Transformer layers, 8 KV heads, head dimension 128, and separate key and value tensors:

```text
36 × 2 × 8 × 128 × 2 = 147,456 bytes/token = 144 KiB/token
```

At 32,768 tokens this is 4.5 GiB. At batch size 8, the cache becomes 36 GiB while weight memory remains one shared copy. At 4-bit weights, the raw weight estimate falls to about 3.73 GiB, so the 4.5 GiB BF16 cache is larger than the weight payload. This comparison excludes quantization metadata and runtime overhead.

These are arithmetic illustrations based on the calculator's model assumptions, not measured runtime peaks.

## 5. Pedagogical contribution

The resource makes a useful distinction that should be explicit in LLM Lab:

```text
inference_payload ≈ weight_memory + kv_cache_memory
```

This is an accounting decomposition, not a complete identity for total runtime memory.

It connects parameter count and numerical precision; attention architecture and cache layout; context length and concurrent batch size; prefill/decode and persistent attention state; weight and cache quantization; and model choice under a memory budget.

Two misconceptions to guard against:
1. Parameter count is not total inference memory: the cache and runtime workspace also consume memory.
2. MoE active parameter count is not resident weight memory: inactive experts still occupy storage unless deployment changes residency/offloading.

Quantizing weights does not necessarily solve long-context memory pressure: the KV cache has an independent precision and scaling behavior.

## 6. Relationship to existing LLM Lab material

This source should support existing explanations rather than create a parallel lesson.

| Existing destination | Relevant contribution |
|---|---|
| `llm-computational-complexity` FR/EN | Separate model-weight payload, KV cache and runtime overhead; clarify units and scaling variables. |
| `generation` FR/EN | Connect prefill/decode, context length, batch size and cache growth. |
| `compression-revision` FR/EN | Distinguish weight quantization from KV-cache precision and total runtime memory. |
| GQA / MLA / hybrid-attention lessons | Explain why bytes per token depend on architecture and cache layout. |
| Canonical computational spine (#575) | Place this resource on the inference/context-state branch; it does not alter the shared predictive distribution or training loss. |

No new concept or learner-facing page is justified by the current scan alone. A small clarification or contextual link may be warranted after a page-level comparison.

## 7. Scan boundary and next work

Inspected:
- the LinkedIn announcement;
- the indexed author-controlled calculator description;
- formulas, units, assumptions, exclusions and the Qwen3 8B worked example;
- arithmetic of the 32K/batch-1 and batch-8 example.

Not yet inspected:
- live interactive control behavior and full model catalogue;
- architecture-specific formulas for GQA, MLA, shared caches, sliding-window/chunked attention and recurrent hybrids;
- how model-specific retention limits are represented in the live UI;
- actual runtime memory under a named inference backend and hardware configuration.

No code or figure was copied. No runtime experiment or independent benchmark reproduction was performed. Keep the source `partially-scanned` until the architecture-specific and interactive audit is complete.

## 8. Proposed next action

Compare the existing bilingual complexity, generation and compression pages against sections 2–5 above. Record only concrete omissions or misleading simplifications. Prefer reusing the calculator as an optional external interactive reference, with a precise warning that its payload estimate is not a GPU-fit guarantee.
