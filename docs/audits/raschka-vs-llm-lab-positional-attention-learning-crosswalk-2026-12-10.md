# Raschka and LLM Lab: comparative learning crosswalk for positional information and attention — 2026-12-10

**Status:** focused pedagogical synthesis; supplements the project-level Raschka audit [#757](https://github.com/JM-Brun/llm-lab/issues/757).  
**Purpose:** compare how Raschka's *Build a Large Language Model (From Scratch)* and LLM Lab teach two connected mechanisms—positional information and Q/K/V attention—without repeating chapter audits or turning the two curricula into a chapter-by-chapter mapping.

## 1. Scope, evidence and method

This report reuses, rather than replaces, the existing evidence:

- Raschka repository snapshot pinned by [#757](https://github.com/JM-Brun/llm-lab/issues/757): `f03d8e8feab1afdd9ac303e3e5c4a9d0dd6397ee` (2026-11-26).
- Chapter 3 source audit: [#97](https://github.com/JM-Brun/llm-lab/issues/97), including the attention implementation scope and its explicit follow-through boundaries.
- Chapter 4 source audit: [#98](https://github.com/JM-Brun/llm-lab/issues/98), including learned absolute position embeddings, GPT assembly, shape contracts and the distinction between conceptual coverage and an end-to-end implementation.
- Project-level synthesis: [Raschka project-level pedagogical audit](raschka-project-level-pedagogical-audit-2026-12-03.md).
- Existing cross-source Q/K/V dossier: [Q/K/V source collection](../source-reviews/qkv-source-collection.md), including the [Q/K/V learning-graph comparison](../source-reviews/qkv-learning-graph-comparison-2026-11.md).
- Existing positional-source synthesis: [Positional encoding: source compilation and editorial model](../source-syntheses/positional-encoding-source-synthesis-2026-11-26.md), which consolidates primary sources and pedagogical/implementation references, including Raschka's separate 2026 positional-embeddings article. This article is distinct from the book and its Chapter 4 baseline.
- Separate Raschka implementation tutorial review: [Understanding and Coding Self-Attention (2024)](../source-reviews/raschka-understanding-coding-self-attention-2024.md). This magazine article is a distinct source, not the book or repository.

LLM Lab evidence is taken from the canonical bilingual lessons and current architecture documents: [positional encoding](../../site/fr/positional-encoding.qmd), [Q/K/V](../../site/fr/queries-keys-values.qmd), [scaled dot-product attention](../../site/fr/scaled-dot-product-attention.qmd), [learning path](../learning-path.md), [canonical computational spine](../canonical-computational-spine.md), and the [Build roadmap #78](https://github.com/JM-Brun/llm-lab/issues/78).

This is a source- and document-level comparison. It is not a learner-outcome study, a fresh execution of Raschka notebooks, a rendered browser audit, or a new mathematical correctness review. The report does not claim that every optional upstream resource was inspected.

## 2. The pedagogical architectures being compared

### Raschka: one implementation-led progression

The book organizes theory and implementation around the progressive construction of a GPT-like model. Concepts are introduced close to the point where they become necessary for the next implementation step. For the two topics in scope:

- Chapter 3 develops attention mechanisms from simple numerical attention to learned projections, causal attention and multi-head attention.
- Chapter 4 assembles the GPT and introduces learned token and absolute positional embeddings as part of the model's input representation.

This sequencing is effective for a reader whose objective is to construct the model while learning the mechanisms. The implementation supplies a recurring concrete object: input vectors, projection matrices, tensor operations, modules and the assembled forward pass.

### LLM Lab: two complementary primary routes

LLM Lab separates two learning objectives:

- **Understand** orders the conceptual and scientific explanations: why a mechanism is needed, what its objects mean, how they relate, what the equations express, and where the assumptions or variants differ.
- **Build** orders implementation dependencies: which tensors, parameters and operations must exist, in what order they are assembled, and what tests or execution evidence establish that the implementation behaves as intended.

The routes share concepts, sources and contextual links, but neither is a mandatory continuation of the other. Understand completion is not an implementation checkpoint; Build does not require the learner to finish the corresponding Understand lesson first. This is the adopted contract in [`docs/learning-path.md`](../learning-path.md) and [#78](https://github.com/JM-Brun/llm-lab/issues/78).

Deepen and Practice support either route. They are not additional mandatory stages.

### What the comparison must keep separate

Four structures are related but not interchangeable:

1. **Conceptual model:** what the objects and ideas mean and how they relate.
2. **Computational model:** which operations consume which values and produce which outputs.
3. **Pedagogical route:** the order chosen to make the material learnable.
4. **Implementation route:** the dependency order required to construct and test the code.

A source's chapter order is evidence about its teaching strategy; it is not automatically a technical prerequisite graph. Likewise, a concept graph is not a substitute for a computational graph or a learner route.

## 3. Positional information: same problem, different explanatory scope

### 3.1 Raschka's treatment

In the baseline GPT assembled in Chapter 4, token IDs are looked up in a learned token-embedding table and positions are looked up in a learned absolute positional-embedding table. The two vectors are added before the first Transformer block:

```text
token IDs ──> token embeddings ──┐
                                ├─> addition ─> first Transformer block
positions ──> position embeddings┘
```

The pedagogical focus is the concrete input contract of the GPT being built: content and position become one initial representation stream. The reader can inspect the embedding tables, their dimensions and the addition in the forward pass.

This is an appropriate choice for a compact GPT-2-style implementation. It should not be read as a claim that all Transformers use learned absolute embeddings or inject position only at the input.

### 3.2 LLM Lab's Understand treatment

The canonical positional-encoding lesson begins one level earlier: token embeddings represent learned content, but content alone does not provide an explicit reference to sequence order. It uses the permutation-equivariance property of content-only self-attention to make the problem precise.

It then compares different ways to make positional information available:

- learned or fixed absolute representations added at the input;
- relative position representations and biases that modify attention relationships or scores;
- rotary position embeddings (RoPE), which rotate projected queries and keys;
- NoPE as a case where no explicit positional mechanism is added, while an order-dependent causal structure can still provide an ordering constraint.

The lesson also separates **positional information** from **causal visibility**. A causal mask restricts which positions can be consulted; it is not interchangeable with a positional encoding.

This broader comparison is supported by the existing positional-source synthesis and its primary-source reviews, not by attributing every listed family to the book. It is not a replacement for the Build choice. It teaches why the mechanism exists, which design families solve related problems, and where each family enters the computation.

### 3.3 Comparative crosswalk

| Dimension | Raschka book/repository | LLM Lab Understand | LLM Lab Build |
|---|---|---|---|
| Entry question | How does the GPT receive token and position representations? | Why does content alone fail to identify sequence order? | Which tensors and parameters form the model input? |
| Main route | Token lookup + learned absolute position lookup → addition | Permutation equivariance → position families → injection points → causal distinction | Learned token and position embeddings → addition → first block |
| Positional families | Baseline implementation centres on learned absolute embeddings | Absolute, relative, bias-based, RoPE and NoPE distinctions | Implements the selected baseline architecture; does not need to implement every family |
| Mathematical emphasis | Embedding-table lookup, dimensions and addition | Symmetry/equivariance, relative offsets, score modifications and geometric rotation | Shape and forward-pass contracts |
| Causality | Used in the decoder attention implementation | Explicitly distinguished from positional information | Enforced by the attention mask in the decoder |
| Intended transfer | Reproduce the baseline GPT input path | Explain and compare architectural alternatives | Reconstruct and verify the selected implementation |

### 3.4 What is complementary—and what is not missing

Raschka makes the baseline implementation tangible. LLM Lab adds a more general explanation of the design space and the distinction between order information and causal visibility.

The extra families in Understand do not imply that Build must implement sinusoidal, relative, ALiBi, RoPE and NoPE variants. A conceptual comparison is useful even when the reference implementation deliberately chooses one mechanism.

**Disposition:** retain the current bilingual lesson and the current Build implementation. No second positional-encoding lesson, new concept identity, or Build implementation branch is justified by this comparison.

## 4. Q/K/V attention: construction sequence versus system-oriented decomposition

### 4.1 Raschka's Chapter 3 progression

Raschka's implementation-led sequence progressively introduces the calculation:

1. Begin with a simple attention calculation without learned projection matrices.
2. Introduce trainable query, key and value projections.
3. Calculate compatibility scores and use them to form weighted context vectors.
4. Add causal masking for autoregressive attention.
5. Extend the calculation to multiple heads.

The important pedagogical move is the contrast between a simple attention calculation and the parameterized mechanism used in a Transformer. The reader sees how the learned matrices turn input representations into Q, K and V, then follows the calculation into code and modules.

The order is a teaching scaffold, not a claim that causal masking is mathematically downstream of value aggregation in every implementation. In causal scaled dot-product attention, the mask constrains scores before softmax.

### 4.2 LLM Lab's Understand progression

LLM Lab places the attention mechanism in the context of the representations and the Transformer block before opening its internal operations:

```text
embeddings and positional information
                 ↓
       contextualized representations
                 ↓
        Transformer block overview
                 ↓
             Q / K / V
                 ↓
       scaled dot-product attention
                 ↓
          causal masking
```

The dedicated Q/K/V lesson owns the functional distinction and the learned projections:

- Q and K determine compatibility scores and therefore the attention weights.
- V supplies the vectors combined by those weights.
- The projections are distinct learned transformations of the block's input representation.
- In self-attention, Q/K/V share the same input stream; cross-attention changes that provenance.

The next lesson owns the score → scale → normalize → aggregate calculation. Causal masking is then treated as a distinct visibility constraint. Multi-head attention is explained at the architectural level and traced concretely in the Transformer-block implementation walkthrough.

This division is intentional: the Q/K/V page is a component lesson, not a compressed duplicate of the entire attention tutorial.

### 4.3 LLM Lab's Build progression

Build follows the implementation dependencies rather than the conceptual reading order. Its GPT reference implementation includes the embedding/position input path and the attention and Transformer-block computations. The roadmap distinguishes G3 (embeddings and position) from the later attention/block/output/generation milestones.

The current reference implementation is NumPy and inference-oriented. Raschka's PyTorch implementation is an alternative implementation reference, not a second Build target. The presence of PyTorch code in an upstream source does not establish that LLM Lab's own Build has training, optimizer or checkpoint capabilities. G8 remains separately gated under [#656](https://github.com/JM-Brun/llm-lab/issues/656); current Build status and proof limits remain with [#78](https://github.com/JM-Brun/llm-lab/issues/78).

### 4.4 Comparative crosswalk

| Dimension | Raschka book, Chapter 3 | LLM Lab Understand | LLM Lab Build |
|---|---|---|---|
| Entry question | How can attention be built from simple calculations? | What are Q/K/V and how do they transform the current representation? | Which projections and tensor operations must be implemented? |
| Starting point | Simple attention without learned projections | Contextualized representations and Transformer block orientation | Existing model input states and tensor contracts |
| Q/K/V | Introduced through trainable projection matrices | Roles, common input, distinct learned projections and self-/cross-attention boundary | Matrix operations and shape-compatible projections |
| Scores and weights | Followed as part of the implementation sequence | Dedicated scaled-dot-product lesson distinguishes scores from normalized weights | Matrix multiplication, scaling, masking and softmax on the intended axes |
| Values | Weighted context-vector construction | Explicitly distinguished as transmitted content, not the source of the weights | Weighted aggregation and output projection |
| Causality | Added as a decoder-specific extension | Separate lesson about permitted visibility | Mask implemented and tested in the attention computation |
| Multi-head | Constructed as a code extension | Located in the Transformer architecture | Split/reshape, head computation, merge and output projection in the block walkthrough |
| Evidence | Notebook/script implementation and exercises | Equations, conceptual distinctions, self-checks and exercises | NumPy implementation, tensor-shape checks and behavioural tests |

### 4.5 Reuse of the existing comparative concept model

The [Q/K/V learning-graph comparison](../source-reviews/qkv-learning-graph-comparison-2026-11.md) already demonstrates how to reconstruct a source's computational subgraph and pedagogical route, compare these with LLM Lab's canonical graph and Understand route, and record only graph changes justified by distinctions already taught.

The [Q/K/V source collection](../source-reviews/qkv-source-collection.md) adds cross-source perspectives, including Raschka's distinct 2024 implementation tutorial. These artifacts must remain distinct:

- the Nishanthan article graph comparison is a source-specific reconstruction;
- the Raschka 2024 article review is a separate implementation-oriented source review;
- #97 audits the book repository's Chapter 3;
- this report compares the book's teaching architecture with LLM Lab's two-route architecture.

The graph comparison's useful conclusion—that raw scores, normalized weights, scaled attention and multi-head attention need distinct representation—has already been integrated into the canonical concept graph. This report does not add duplicate nodes or relations.

## 5. Cross-topic synthesis: the two mechanisms meet inside the attention computation

The topics are separate learning units but are computationally connected.

For the baseline learned-absolute model:

```text
token IDs → token embeddings + position embeddings → block input
```

For each attention sublayer:

```text
block input → Q, K, V projections
           → (position-dependent Q/K transformation, if the architecture uses one)
           → QKᵀ scores
           → causal constraint, where applicable
           → softmax weights
           → weighted aggregation of V
           → attention output
```

For RoPE, the positional transformation is applied to Q and K after their projections and before their compatibility scores are formed. V is not rotated by RoPE. This makes the relationship between positional design and Q/K more precise than saying simply that “position is added to the embeddings.”

The exact computational path depends on the positional mechanism and the Transformer architecture. The conceptual graph should represent these alternatives without implying that all are simultaneously executed in the baseline Build implementation.

## 6. What this audit changes in the project

### Decisions retained

- Keep Understand and Build as independent but cross-referenced primary routes.
- Keep the current Understand sequence: positional information precedes contextualized representations; Transformer orientation precedes Q/K/V; scaled attention and causal masking retain their separate explanatory responsibilities.
- Keep the current Build dependency order and the single NumPy reference implementation.
- Keep Raschka as a source baseline and optional implementation reference, not as a chapter template or a second framework target.
- Keep the existing canonical concept graph, computational spine and guided route as separate models with their established responsibilities.

### No new learner-facing content is warranted

The comparison did not identify a missing core concept or a distinct explanation that justifies a new lesson. The existing resources already expose the useful transfer checks:

- positional permutation and order-related exercises;
- Q/K/V role distinctions;
- interventions that change a key or value and observe their different effects;
- causal future-token invariance;
- tensor and block walkthroughs in Build.

The contribution of this audit is a clearer and traceable explanation of why the two routes differ and how they complement each other—not additional pages, duplicated derivations or an artificial one-to-one pairing of every theory lesson with a Build milestone.

### Bounded follow-through

1. Preserve this report as the focused comparison and link it from the audit and source-review indexes.
2. Reuse #97/#98/#757 and the Q/K/V source collection for future changes; do not repeat their source scans.
3. Revisit only when the upstream revision changes materially, the positional/attention lessons or Build implementation change, or a demonstrated learner gap warrants a specific intervention.
4. If a future architecture is added to Build (for example RoPE), update the relevant crosswalk and tests at that time; do not pre-emptively implement all mechanisms discussed in Understand.

## 7. References and ownership

- [Raschka, *LLMs-from-scratch*, Chapter 3](https://github.com/rasbt/LLMs-from-scratch/tree/f03d8e8feab1afdd9ac303e3e5c4a9d0dd6397ee/ch03) — attention implementation progression.
- [Raschka, *LLMs-from-scratch*, Chapter 4](https://github.com/rasbt/LLMs-from-scratch/tree/f03d8e8feab1afdd9ac303e3e5c4a9d0dd6397ee/ch04) — GPT assembly and learned absolute positional embeddings.
- [#97](https://github.com/JM-Brun/llm-lab/issues/97) — Chapter 3 source audit.
- [#98](https://github.com/JM-Brun/llm-lab/issues/98) — Chapter 4 source audit.
- [#757](https://github.com/JM-Brun/llm-lab/issues/757) — project-level Raschka audit.
- [#575](https://github.com/JM-Brun/llm-lab/issues/575) — canonical computational spine.
- [#78](https://github.com/JM-Brun/llm-lab/issues/78) — Understand/Build boundary and Build roadmap.
- [#656](https://github.com/JM-Brun/llm-lab/issues/656) — G8 training gate.

**Evidence limitation:** this report relies on the stated inspection boundaries of those audits and the current source files. It does not imply a fresh execution of upstream notebooks, a complete scan of all bonus implementations, a manual rendered review, or evidence of learner outcomes.
