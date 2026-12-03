# Sebastian Raschka — Understanding and Coding Self-Attention (2024)

- **Source:** [Understanding and Coding Self-Attention, Multi-Head Attention, Causal-Attention, and Cross-Attention in LLMs](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention)
- **Author:** Sebastian Raschka
- **Publication date:** 2024-01-14
- **Publisher:** Ahead of AI
- **Source type:** implementation-oriented tutorial
- **Catalogue ID:** `sebastian-raschka-understanding-coding-self-attention-2024`
- **Related collection:** [Q/K/V and attention](qkv-source-collection.md)
- **Inspection date:** 2026-12-03
- **Status:** partially scanned; reviewed for the accessible body

## 1. Scope and access

The page identifies itself as a modernized and extended version of an earlier self-attention article and says it motivated the author's *Build a Large Language Model (From Scratch)* book. The author explicitly assumes readers already know LLMs and basic attention; the stated purpose is to understand attention through a Python/PyTorch walkthrough.

The retrieved page exposed the main body from the introduction through the causal-attention implementation and conclusion. It is marked for paid subscribers. The final **Bonus Topic: Cross-Attention** section is gated: only its heading and a short introductory fragment are visible. Its actual derivation and code were not inspected. This review therefore does not claim coverage of cross-attention.

The source is not fully scanned: linked papers and surveys, embedded image bytes, comments, and runtime behaviour were not audited. Code was read statically, not executed. No figure, code or prose reuse permission was established; retain link-only handling.

## 2. Reconstructed explanatory sequence

1. **Toy input representation.** The article uses the sentence “Life is short, eat dessert first”, constructs a vocabulary from its words, maps them to integer IDs and uses a tiny three-dimensional embedding.
2. **Learned Q/K/V projections.** Three trainable matrices project each input vector into query, key and value spaces. Query and key dimensions must match for dot products; value width determines context-vector width.
3. **Unnormalized compatibility scores.** A query is dotted with every key. The resulting score vector/matrix is the unnormalized attention score.
4. **Scaled normalization and aggregation.** Scores are divided by √(d_k), passed through softmax, and used as coefficients in a weighted sum of value vectors.
5. **Single-head module.** The preceding operations are assembled into a compact `SelfAttention` PyTorch module.
6. **Multi-head composition.** The article wraps multiple independent heads in `nn.ModuleList` and concatenates their outputs.
7. **Causal self-attention.** A triangular mask prevents a position from attending to future positions. The article first shows post-softmax zeroing and renormalization, then the cleaner alternative: set future scores to `-inf` before softmax.

The order is a teaching sequence, not a prerequisite graph. In particular, multi-head attention and causal masking are distinct extensions of the scaled-dot-product operation.

## 3. Technical assessment

### 3.1 Q/K/V as learned projections

The article clearly exposes the three learned projection matrices and the dimensional compatibility constraint for the query-key dot product. This is a useful implementation bridge from the semantic roles of Q/K/V to parameterized linear algebra.

The code uses `nn.Parameter(torch.rand(...))` and omits biases. These are didactic choices, not a faithful specification of a trained GPT block. The tiny dimensions are chosen for inspectability. A static read also finds a local comment/code mismatch in the first compact-module example: the comment says the value output dimension is reduced from 4 to 1, but the immediately following assignment sets it to 4. A later single-head example does set it to 1. This is a documentation inconsistency, not an executed failure.

### 3.2 Scaled dot-product attention

The computational sequence is correctly decomposed:

\[
Q=XW_Q,\quad K=XW_K,\quad V=XW_V
\]

\[
S=QK^T,\quad A=\operatorname{softmax}(S/\sqrt{d_k}),\quad Z=AV
\]

The article gives a variance argument for √(d_k): under the stated simplifying assumptions, the dot product is a sum of d_k independent terms with variance about one, so the raw-score variance grows with d_k; division by √(d_k) brings that variance back to approximately one. This is the precise rationale to retain. The preceding sentence in the article, which describes the scaling as keeping the Euclidean length of the attention-weight vectors at a similar magnitude, is imprecise: the scale is applied to pre-softmax logits, not to the already-normalized attention-weight vectors. The intended effect is to control logit scale and avoid excessively sharp softmax distributions. The independence/unit-variance assumptions are a motivating approximation, not a guarantee about trained query/key coordinates.

### 3.3 Multi-head attention

The `MultiHeadAttentionWrapper` makes independent heads and concatenation easy to see. It is intentionally not a complete modern implementation: it does not show the usual reshape/merge of head dimensions, packed Q/K/V projections, or the final output projection (W_O). The article's code is a teaching scaffold, not an optimized module or full Transformer block.

The suggestion that heads may learn different relationships is a useful capacity intuition, but it should not be turned into a claim that individual heads have stable, human-interpretable functions without empirical analysis.

### 3.4 Causal masking

The article's most useful implementation distinction is the order of masking and normalization:

- Multiplying already-normalized attention weights by a triangular mask sets future weights to zero, but row sums cease to equal one. The example then renormalizes each row.
- Replacing future **scores** with negative infinity before softmax makes their softmax probabilities zero while preserving normalization over visible positions.

The second formulation is the cleaner standard mathematical construction. This is a good place to explain that causal masking restricts information visibility; it is not itself the attention-scoring rule.

The article's initial unmasked self-attention example can use every token in the toy sequence, including positions to the right. It must not be conflated with the causal version used for autoregressive decoder-only generation. The phrase that GPT-like models are trained to read and generate one token at a time should be read as a description of the causal dependency/order, not literal serial execution during teacher-forced training: the masked positions can be computed in parallel.

### 3.5 Cross-attention

**Not assessed.** The page gates the bonus section. The title alone is not evidence for the section's equations, implementation or pedagogical contribution. Revisit only if the gated section becomes accessible.

## 4. Pedagogical contribution and complementarity

The source's main contribution is not a new attention concept. LLM Lab already has canonical Q/K/V, scaled-dot-product, multi-head and causal-mask concepts and bilingual lessons. Its complementary value is the *implementation trace*: parameter matrices → shapes → scores → scaling → softmax → weighted values, followed by a single-head module, independent-head composition and two causal-mask implementations.

Retain the source as an implementation-oriented reference and use it to support targeted clarifications in existing lessons where a genuine learner gap exists. Do not copy its complete derivation into another page, create duplicate concepts, or reproduce its figures/code.

| Contribution | Project disposition | Reason |
|---|---|---|
| Toy word-level embedding setup | Already covered | Belongs to text-data/tokenization foundations; keep as the source's local setup only |
| Explicit learned Q/K/V matrices and shape constraints | Integrate by reference | Complements the existing conceptual Q/K/V explanation |
| Numerical score → scaling → softmax → value aggregation sequence | Integrate by reference | Useful implementation trail, but a second full derivation would be redundant |
| Independent heads with `ModuleList` and concatenation | Integrate by reference | Makes multi-head composition concrete; retain implementation caveat |
| Post-softmax masking versus pre-softmax `-inf` masking | Integrate by reference | A specific explanatory improvement for causal-mask semantics |
| Cross-attention bonus | Defer | Paywalled content not inspected |

## 5. Relation to other Raschka material

This article is distinct from the *Understanding Large Language Models* reading guide, the book's Chapter 2 tokenizer material, the positional-embedding tutorial and the 2026 full-to-hybrid-attention commentary. It is closely related to the Raschka *Build a Large Language Model (From Scratch)* implementation ecosystem, but the exact magazine URL was not previously represented by a source record or extraction at the time of this audit.

Do not merge this source identity with the book or repository. A shared author and overlapping Q/K/V content do not make them the same source. Conversely, do not duplicate the book's code or concepts merely to mirror this article.

## 6. Integration decisions

- Register one canonical source record and one source-scoped extraction.
- Associate it with the existing `qkv-attention` collection and existing bilingual Q/K/V, scaled-dot-product and Transformer-block pages.
- Keep all canonical concepts and computation edges unchanged unless a separate evidence-backed gap is found.
- Do not add a new cross-attention extraction from the inaccessible bonus section.
- Do not copy the article's figures or code; retain source links and attribution.
- Keep `scan_status: partially-scanned`; this review is not a full-page, asset, link or execution audit.

## 7. Remaining work

- [x] Compare the extraction against the Q/K/V collection synthesis and pedagogical coverage matrix. The implementation sequence is complementary; the core equations remain already covered. The scale wording caveat and the two masking orders are retained as source-review findings.
- [x] Checked the bilingual scaled-dot-product and causal-masking lessons: no learner-facing change is warranted. They already define the additive `-inf` mask before softmax, explain why zeroing normalized weights requires renormalization, and explicitly state that teacher-forced training can compute sequence positions in parallel. Raschka remains a useful implementation reference, not a missing explanation.
- [ ] If the cross-attention section becomes accessible, inspect it directly before updating this review or extraction.
- [ ] No code execution, figure audit or licence verification is claimed by this ingestion.
