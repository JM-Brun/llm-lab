# Representation contracts and change propagation

**Status:** instructional architecture specification for issue [#2118](https://github.com/JM-Brun/llm-lab/issues/2118)  
**Scope:** text/tokenizer interface, vocabulary-indexed parameters, tensor dimensions, Transformer interfaces, and the consequences of changing a design choice.  
**Canonical foundations:** [canonical computational spine](canonical-computational-spine.md), [computational graph schema](computational-graph-schema.md), and the existing [tensor lesson](../../site/en/tensors.qmd).

## 1. Purpose

The sentence “token IDs select rows of the embedding matrix” describes one operation, not the system of contracts around it. A learner must be able to trace the complete path, identify the dimensions that each operation consumes or produces, and predict which components must be adapted when an upstream choice changes.

This document is a design and integration specification. It does not replace the canonical computational graph, the concept registry, the guided route, individual lessons, or the tensor reference.

The central idea is:

> Each stage exposes an interface to the next stage. Some interfaces carry data; others impose shape, indexing, positional, or learned-parameter compatibility constraints. A change propagates only along the dependencies it actually affects.

## 2. End-to-end representation path

For a raw-text interface, the conceptual path is:

text → tokenizer → tokens → vocabulary IDs → embedding lookup → positional mechanism → initial hidden states → Transformer blocks → final hidden states → vocabulary projection → logits.

A model API may receive token IDs directly, in which case tokenization is outside the model's forward pass. Training pipelines may also construct token-ID sequences from a corpus before batching and sampling training windows. These operational differences do not change the model's token-ID interface.

### 2.1 Dimensioned dataflow

Use the following notation for a conventional dense decoder-only Transformer:

- B: batch size;
- T: number of token positions in the input sequence;
- V: vocabulary size, including any special tokens;
- d_model: residual-stream / hidden width;
- H_q: number of query heads;
- H_kv: number of key/value heads (equal to H_q in standard MHA, smaller in GQA/MQA);
- d_head: width of one attention head;
- d_ff: MLP intermediate width;
- N_layers: number of repeated Transformer blocks.

V, T, and d_model are different quantities. V indexes possible token identities; T indexes positions in one sequence; d_model indexes features in the representation at each position. N_layers is depth, not an axis of an individual activation tensor. H_q and H_kv count different attention-head groups; neither is generally the same thing as a tensor's final feature width.

| Stage | Typical shape | Contract |
|---|---:|---|
| Token IDs | (B, T) | Each integer is an index in the tokenizer's vocabulary; valid IDs are in [0, V). |
| Input embedding table E | (V, d_model) | One learned vector of width d_model for each vocabulary ID. |
| Embedding lookup E[token_ids] | (B, T, d_model) | Replaces each ID with its corresponding row; the vocabulary axis is no longer an activation axis. |
| Initial hidden states | (B, T, d_model) | Token vectors combined with positional information according to the architecture. |
| Residual stream between blocks | (B, T, d_model) | Standard blocks preserve sequence length and residual width at their external interface. |
| Query heads (MHA/GQA/MQA) | (B, H_q, T, d_head) | One query head per attention head. In common equal-width query projections, H_q × d_head = d_model. |
| Key/value heads (standard MHA) | (B, H_q, T, d_head) | Standard MHA has as many K/V heads as query heads. |
| Key/value heads (GQA/MQA) | (B, H_kv, T, d_head) | Keys and values are shared across fewer heads; H_kv < H_q. |
| MLP intermediate activations | (B, T, d_ff) | A position-wise nonlinear transformation; the output projection returns to d_model. |
| Final hidden states | (B, T, d_model) | One contextualized representation per input position. |
| Vocabulary logits | (B, T, V) | One unnormalized score for every vocabulary item at every position. |

The shapes above are common conventions, not universal implementation specifications. Biases, normalization parameters, attention layouts, tensor parallelism and fused kernels can change internal storage and intermediate shapes. Grouped-query attention (GQA) and multi-query attention (MQA) use fewer key/value heads than query heads, so their K/V shapes must not be inferred from the standard MHA row.

### 2.2 The vocabulary axis disappears and returns

The input embedding table is indexed by token ID:

E ∈ R^(V × d_model), and X[b,t,:] = E[x[b,t]].

For each position, lookup selects one row. The resulting activation has shape (B,T,d_model), not (B,T,V,d_model): the model does not carry a dense one-hot vocabulary axis through the Transformer.

After the final Transformer block, an output projection maps each hidden vector back to vocabulary scores. With an untied output matrix represented as W_out ∈ R^(d_model × V), the logits have shape (B,T,V). Some implementations store the transposed matrix, so always read the actual multiplication convention.

The input and output interfaces are therefore coupled to the same vocabulary identity space:

- input: ID i selects the embedding row associated with token i;
- output: logit column i scores token i.

If input and output weights are tied, the output projection reuses the embedding parameters with the appropriate transpose. If they are untied, the output head has its own vocabulary-indexed parameters. In either case, the mapping between token IDs and token meanings must be consistent at both ends.

### 2.3 Position is not vocabulary

T counts positions in the current sequence. It is not the vocabulary size and it is not the number of learned token vectors.

The positional mechanism depends on the architecture:

- learned absolute position embeddings may introduce a position-indexed parameter table;
- sinusoidal encodings may be fixed rather than learned;
- rotary position embeddings (RoPE) modify queries and keys inside attention;
- other architectures may use relative biases or different positional mechanisms.

Consequently, do not draw “add a position vector to every token embedding” as a universal rule. The invariant is that the architecture provides positional information to the computation, not that every model uses the same insertion point or parameter table.

## 3. Two complementary diagrams

These diagrams have different jobs and should remain separate.

### Diagram A — dataflow with tensor shapes

This is the learner's overview: it traces one batch through the model and labels the shape at each interface.

~~~mermaid
flowchart TD
    A["Raw text (optional model boundary)"] --> B["Tokenizer + vocabulary"]
    B --> C["Token IDs: (B, T)"]
    C --> D["Embedding table E: (V, d_model)"]
    D --> E["Lookup: (B, T, d_model)"]
    P["Positional mechanism"] --> F["Initial hidden states: (B, T, d_model)"]
    E --> F
    F --> G["N_layers repeated Transformer blocks"]
    G --> H["Final hidden states: (B, T, d_model)"]
    H --> I["Output projection: d_model → V"]
    I --> J["Logits: (B, T, V)"]
    J --> K["Softmax over V (when probabilities are needed)"]
    K --> L["Distribution over the same vocabulary"]
~~~

The diagram deliberately shows the tokenizer as optional at the model boundary: text-facing applications tokenize; a model forward method commonly accepts IDs. The positional node is connected to the initial states as a conceptual dependency, not a claim that every architecture adds a learned position vector at that point.

### Diagram B — dependency and change propagation

This diagram answers “if this component changes, what must be checked or adapted?” It is not a second execution pipeline.

~~~mermaid
flowchart TD
    T["Tokenizer rules"] -->|defines segmentation| V["Vocabulary and ID mapping"]
    V -->|indexes rows| E["Input embedding table (V × d_model)"]
    V -->|indexes classes| O["Output projection / logits (… × V)"]
    E -->|produces vectors| X["Hidden stream (… × d_model)"]
    D["d_model"] -->|constrains| E
    D -->|constrains| A["Attention projections and residual width"]
    D -->|constrains| M["MLP input/output interfaces"]
    D -->|constrains| O
    H["Head configuration"] -->|constrains| A
    F["d_ff"] -->|sets intermediate width| M
    P["Positional mechanism"] -->|depends on positions/configuration| S["Sequence/context handling"]
    L["T / context limit"] -->|affects masks, positions and memory| S
    N["N_layers"] -->|sets repeated depth| R["Transformer block stack"]
    X --> R
    R --> O
~~~

A change-impact view must distinguish at least four kinds of dependency:

1. **Dataflow/interface:** the values produced by one stage are consumed by another.
2. **Shape constraint:** dimensions must agree for a matrix operation or residual addition.
3. **Indexing constraint:** an integer index must refer to the same token identity in all vocabulary-indexed structures.
4. **Learned-parameter compatibility:** existing weights and optimizer state may no longer represent the intended mapping or architecture, even when tensor shapes happen to match.

## 4. Change-impact matrix

| Change | Must change or be checked | Can often remain unchanged | Compatibility and learning consequence |
|---|---|---|---|
| Replace tokenizer rules / segmentation | Tokenizer assets, tokenization outputs, special-token handling, ID mapping; verify embedding and output-token correspondence | Transformer block dimensions and weights can remain structurally the same | Existing token sequences and learned token associations may no longer correspond. Reusing the model without a deliberate mapping/adaptation can silently change meaning. |
| Change vocabulary size V | Input embedding row count; output head vocabulary dimension; output bias or other vocabulary-indexed parameters; tokenizer metadata | d_model, block stack, attention and MLP dimensions | New rows/columns need initialization and training/adaptation. Removed tokens need a policy. With tied weights, the shared table must satisfy both input and output interfaces. |
| Reorder IDs only | Apply the same permutation to every ID-indexed structure: embedding rows, output-head columns/rows according to storage convention, output bias, and any other token-indexed parameters | Internal Transformer blocks and non-token-indexed parameters | A consistent permutation preserves the model's function after the tokenizer mapping is permuted identically. Permuting only the tokenizer or only one matrix breaks the mapping. Optimizer states must also be permuted if training resumes. |
| Change d_model | Embedding width; residual stream; Q/K/V and attention output projections; MLP input/output projections; normalization parameters; output projection; configuration and checkpoint | Vocabulary identity and tokenizer may remain the same | Most of the network's parameter shapes change. This is an architectural change, not a simple resize; weights generally require conversion, distillation, partial reuse or retraining. |
| Change T / context window | Runtime sequence handling, causal masks, positional mechanism limits, KV-cache allocation and memory/compute budgets; possibly learned position table or model configuration | V, d_model, and most block weight shapes | A model can often process shorter sequences without changing weights. A longer supported context may require position-method-specific adaptation or continued training. Standard full attention has sequence-quadratic attention-score/memory scaling; implementation optimizations alter practical costs, not the semantic distinction between T and V. |
| Change query/KV head counts (H_q, H_kv) | Q/K/V and output projection shapes/configuration; per-head width and any divisibility constraints; KV-head configuration for GQA/MQA | Vocabulary and tokenizer; residual width may remain fixed | If d_model is fixed, changing H_q usually changes d_head and the query projection layout; changing H_kv changes how K/V projections are grouped or shared. Same-shaped tensors do not imply equivalent head semantics. |
| Change d_ff | MLP intermediate projection dimensions and related parameters | Tokenizer, embeddings, attention and residual width | Usually local to the MLP sublayer's internal width, but requires adapting/reinitializing affected MLP weights. |
| Change N_layers | Number of block instances, parameter inventory, checkpoint/configuration and training/inference cost | Embedding width, vocabulary and per-block interface can remain the same | Adding/removing blocks changes depth and parameterization. Existing blocks may be reused, but the resulting model generally needs adaptation/training; this is not a vocabulary or hidden-width change. |
| Change positional mechanism | Positional parameters or transformations, attention integration, cache positions and model configuration | Token vocabulary and often the residual width | A new positional mechanism is not automatically checkpoint-compatible. RoPE, learned absolute embeddings and relative methods have different parameter and execution contracts. |

“Can remain unchanged” describes structural compatibility, not a guarantee that the old weights retain their quality after a change. A model may have shape-compatible parameters but still be semantically incompatible or poorly calibrated.

## 5. Worked scenarios learners should be able to explain

### Scenario A — replace the tokenizer with a larger vocabulary

Suppose V increases while d_model remains fixed.

1. The tokenizer may segment the same text differently and may assign different IDs.
2. The token-ID sequence can change in both length and values; therefore T may change for the same text.
3. The embedding table must expose a row for every new ID: (V_new, d_model).
4. The output head must score every new ID: (d_model, V_new) under the convention used above.
5. The Transformer blocks can keep their existing residual width and internal dimensions.
6. Existing rows can only be reused safely when token identity and the ID mapping are explicitly preserved. New rows need initialization and learning; changed segmentation generally requires adaptation or retraining.
7. If weights are tied, input and output vocabulary dimensions are one shared parameter contract.

The key distinction: changing V does not mathematically force a change to d_model, but it does change vocabulary-indexed parameters and may change the token sequence length for a given text.

### Scenario B — reorder vocabulary IDs without changing tokenization

A pure permutation changes the integer labels, not the token inventory. If permutation π maps old IDs to new IDs, apply it consistently to all ID-indexed parameters and metadata. The embedding row for a token must move with that token; the corresponding output score must move with it too. If the permutation is complete and consistent, the represented function can be preserved. If one mapping is missed, the model reads or predicts the wrong token.

### Scenario C — increase hidden width

Changing d_model affects the width of every hidden vector. It propagates through the embedding table's columns, residual stream, attention projections, MLP interfaces, normalization parameters and vocabulary head. This is not equivalent to adding more vocabulary entries. It is a broad architectural change, typically requiring a new or converted checkpoint and substantial adaptation.

### Scenario D — increase the context window

Changing the maximum T does not add vocabulary entries and does not inherently change d_model. It changes how many positions are processed and affects positional handling, masks, cache size, and attention compute/memory. Whether the existing checkpoint can use a longer context effectively depends on its positional mechanism and training history.

## 6. Pedagogical integration in the existing route

Use one canonical explanation per concept. The overview should orient; specialist lessons should retain their derivations and examples.

| Learning location | Add or emphasize | Do not duplicate |
|---|---|---|
| Understand — language representation (language-representation.qmd) | A compact map of the four levels: symbolic interface, vector representation, Transformer computation, vocabulary output. Link to the dimensioned overview and change-impact view. | Tokenization algorithms, embedding geometry or attention derivations. |
| Understand — text to tokens (text-data.qmd) | Clarify that tokenizer + vocabulary define the ID contract; link forward to the embedding table and backward from output vocabulary. | The full matrix of architectural change scenarios. |
| Understand — embedding space (embedding-space.qmd) | Show (V, d_model) → (B,T,d_model); distinguish vocabulary size from representation width; connect the same ID space to output logits. | Detailed tensor algebra and parameter-count derivations already owned by Deepen. |
| Understand — Transformer (transformer.qmd) | Reuse the dimensioned interfaces at the block boundary; identify d_model, H, d_head, d_ff and N_layers without turning the overview into a shape reference. | Full Q/K/V and tensor-shape derivations. |
| Understand — logits (logits.qmd) | Close the loop: logits have a vocabulary axis, and logit index i refers to the same token ID as embedding row i. Mention tied versus untied output weights. | Softmax, likelihood and loss derivations owned by their specialist lessons. |
| Deepen — tensors (tensors.qmd) | Remain the authoritative reference for exact shapes, axes, projections, attention layouts and parameter counts; link back to the conceptual map. | A second narrative overview of the entire learning route. |
| Build — configuration/model walkthroughs and paired exercise pages | Connect the conceptual map to the actual `GPTConfig` and `GPT` implementation. The exercise asserts `(V,d)`, `(T,d)`, `(V,d)` output-head storage, `(V,)` bias and `(B,T,V)` logits, then reasons through changes to `V`, `d` and `T`. | Treating a generic diagram as proof of the implementation's exact architecture, or implying that the inference-only reference model trains its random parameters. |

The French and English lessons must have equivalent conceptual coverage and reciprocal links. Existing local examples should be preserved unless an explicit review demonstrates a factual or pedagogical defect.

## 7. Scientific and editorial guardrails

- Keep the original Transformer encoder–decoder diagram distinct from the decoder-only GPT path used by the main route.
- Do not claim that every positional mechanism is added to token embeddings.
- State the conventional query-projection relation H_q × d_head = d_model only when it matches the architecture's projection layout; do not generalize it to every variant.
- Distinguish query-head count H_q from key/value-head count H_kv: GQA/MQA share K/V heads, with H_kv < H_q.
- State the matrix orientation whenever writing a projection equation.
- Distinguish structural shape compatibility from semantic compatibility and learned quality.
- Do not imply that changing V necessarily changes d_model, or that changing T necessarily changes learned weight shapes.
- Keep tokenization outside the neural network's forward pass when the implementation accepts token IDs directly.
- A diagram is an explanatory projection of the canonical computational graph, not a replacement registry.

## 8. Implementation and validation sequence

The implementation is tracked in issue [#2118](https://github.com/JM-Brun/llm-lab/issues/2118). Current status:

1. The contract has been reviewed against the actual reference implementation (`src/llm_lab/foundations/gpt_config.py`, `gpt.py`, and `gpt_ops.py`).
2. The bilingual Understand overview now contains the dataflow and dependency/change-impact Mermaid diagrams.
3. The existing text-data, embedding-space, Transformer, logits and tensor lessons link to the overview at the point where each interface is introduced.
4. The Build configuration/model walkthroughs link the conceptual map to the concrete implementation. Paired exercise pages inspect actual parameter and activation shapes and reason through changes to `V`, `d` and `T`.
5. Remaining validation: Quarto render, internal-link checks, Mermaid rendering, mobile/desktop layout, accessibility/text alternatives, and execution of the shape assertions against the current implementation.

The computational graph remains canonical for computational operations and dataflow. This document supplies a teaching contract for dimensions and change-impact reasoning; it must not become a second graph registry or a manually maintained copy of graph nodes and edges.
