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

## 7. Scan boundary

The initial scan used indexed calculator content and its worked example. The subsequent architecture-specific pass opened the dedicated per-token derivation page and compared it with the existing bilingual complexity, generation and compression pages. See the addendum below for the expanded scope and the resulting page changes.

Still outside the verified scope:
- exercising every live JavaScript control and every model-specific card in the complete gallery;
- measuring runtime memory with a named inference backend and hardware configuration;
- reproducing serving measurements or benchmarks.

No code or figure was copied. No runtime experiment or independent benchmark reproduction was performed. Keep the source `partially-scanned` because the live interactive controls and runtime behavior remain unverified.

## 8. Editorial decision

Reuse the calculator as an optional external interactive reference. The only learner-facing change justified by the comparison is a targeted architecture-aware clarification in the existing bilingual complexity pages; no separate lesson is warranted. State clearly that the calculator compares logical payload estimates and is not a GPU-fit guarantee.


## 9. Architecture-specific audit — 2026-12-15 addendum

The author's dedicated [KV Cache / Token (bf16)](https://sebastianraschka.com/llm-architecture-gallery/kv-cache-calculations/) page was opened and inspected. This resolves the earlier gap about architecture-specific formulas at the documentation level. The calculator's indexed page and its linked per-token derivation now support the following distinctions.

### Per-layer accounting

General logical estimate:

```text
bytes_per_layer_per_token =
    cached_tensor_count × num_kv_heads × head_dim × bytes_per_element
```

- **MHA:** one KV head per query head.
- **GQA:** fewer KV heads than query heads; cache falls with KV-head count, not query-head count.
- **MQA:** one KV head.
- **Sliding-window attention:** same bytes per retained token as its underlying attention type; the window changes the number of retained tokens.
- **Cross-layer KV sharing:** a layer reusing an earlier layer's K/V does not append another pair.
- **Unified K=V:** one tensor rather than two, changing the tensor-count factor.
- **MLA:** compact latent plus rotary-key component; for the author's DeepSeek-style representation, per layer the BF16 cache is `(kv_lora_rank + qk_rope_head_dim) × 2 bytes`. A runtime that expands the latent can use a different footprint.
- **Hybrid stacks:** sum only the layers that append to a growing KV cache, with each layer's own retained-token count. Recurrent/linear-attention layers can add 0 B/token to this growing-cache metric while still retaining fixed inference state.

### Published cross-checks

| Model / architecture | Gallery BF16 cache growth |
|---|---:|
| Qwen3 8B, 36 GQA layers, 8 KV heads, head dim 128 | 147,456 bytes = 144 KiB/token |
| DeepSeek V3, 61 MLA layers, KV latent rank 512, rotary-key dimension 64 | 70,272 bytes ≈ 68.6 KiB/token |
| Qwen3-Next 80B-A3B, 12 full-attention layers among 48 decoder layers | 24,576 bytes = 24 KiB/token |

For Qwen3 8B, 144 KiB/token × 32,768 tokens = 4.5 GiB for one BF16 sequence. Batch 8 yields 36 GiB if all sequences retain 32,768 tokens. The calculator's 14.90 GiB weight figure uses its rounded 8-billion parameter count at 16 bits; it is an estimate, not a byte-exact checkpoint size. The resulting 19.40 GiB remains a logical payload sum before activations, prefill workspace, allocator reserves and serving buffers.

### Consequence for LLM Lab

The original generic formula in the bilingual complexity pages was correct for standard uniform K/V caches but insufficient as a universal formula for MLA, shared caches, unified K=V, and hybrid layer schedules. The source review therefore led to a targeted bilingual clarification in `site/fr/llm-computational-complexity.qmd` and `site/en/llm-computational-complexity.qmd`:

- retain the existing generic GQA-compatible formula;
- add a per-layer architecture-aware accounting model;
- distinguish cache growth from fixed recurrent inference state;
- add representative GQA / MLA / hybrid examples;
- link the calculator as an optional reference and state its payload-vs-runtime boundary.

### Updated scan boundary

Inspected directly:
- calculator's indexed explanatory page and worked Qwen3 8B example;
- dedicated per-token derivation page, including MHA/GQA/MQA, sliding windows, cross-layer sharing, unified K=V, MLA and hybrid stacks;
- published architecture configuration cross-checks on that page;
- existing bilingual complexity, generation and compression revision pages;
- existing Raschka full-to-hybrid-attention source review.

Still not verified:
- live JavaScript controls and every model-specific card/formula in the full gallery;
- runtime-specific memory layouts or measured peak memory;
- independent reproduction on hardware or with an inference backend.

The source remains `partially-scanned`, but the architecture-specific formula audit is complete at the source-documentation level. No new lesson is warranted; the bilingual complexity-page clarification is the only learner-facing change justified by this comparison.
