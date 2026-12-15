# Q/K/V — learning-impact baseline and assessment plan

**Review date:** 2026-12-15 (content reconciliation only; no learner outcome data added)  
**Status:** editorial audit and formative protocol prepared; no learner outcome data collected  
**Source collection:** [Q/K/V source collection](../source-reviews/qkv-source-collection.md)  
**Related synthesis:** [Complementary perspectives](qkv-complementary-perspectives-2026-11.md)  
**Coverage matrix:** [Pedagogical coverage matrix](qkv-pedagogical-coverage-matrix-2026-11.md)

## 1. Purpose and evidence boundary

The four-source Q/K/V collection has already changed the bilingual lesson through a geometric perspective, a contextual-language contrast and more explicit misconception boundaries. The next question is not whether more source material can be added, but whether the resulting learning experience supports better discrimination, calculation and transfer. The current exercise recommendations below are historical candidates; see section 9 for the post-implementation decisions and the single pilot protocol that supersedes them.

This dossier establishes a **content-based baseline** and proposes a small assessment. It does not claim measured improvement: no learner study, pre/post comparison, item analysis or usability test has been conducted.

The audit is based on the current canonical EN/FR Q/K/V lesson, scaled-dot-product-attention lesson and exercise hub. It does not rescan the external sources.

## 2. Existing project coverage

| Learner outcome | Existing location | Current treatment | Baseline judgement |
|---|---|---|---|
| Distinguish Q/K from V roles | Q/K/V lesson and dedicated exercise page | Q/K determine weights; V supplies aggregated content; asks what changes if V changes alone | Explicitly covered |
| Explain why projections are separate | Q/K/V lesson, projection section | Matching views versus content/payload; learned projections from a shared representation | Explicitly covered |
| Explain how the projections are learned | Advanced Q/K/V deep dive, gradient section | Loss gradients reach Q/K through the score/normalization path and V through weighted aggregation; local linear-layer gradient identities are shown | Conceptual mechanism clarified; full backpropagation remains in the gradients lesson |
| Infer Q/K/V tensor shapes | Q/K/V lesson and exercise hub | Different output dimensions; NumPy projection exercise with Q/K=(3,2), V=(3,3) | Explicitly practiced |
| Distinguish self-attention from cross-attention | Q/K/V lesson and cross-attention link | Query stream versus key/value stream | Covered conceptually; not a focus of current exercises |
| Distinguish coreference from lexical polysemy | Q/K/V optional contextual contrast | Pronoun antecedent versus competing senses of one word | Explicitly illustrated; transfer not assessed |
| Relate Q/K geometry to compatibility | Advanced Q/K/V deep dive, geometry section | Dot-product identity and norm/angle qualification | Explained; no numerical comparison exercise |
| Calculate scores, scaling, softmax and aggregation | Scaled-dot-product-attention lesson | Equations and one-query/two-key worked example | Worked once; exercises are limited |
| Distinguish soft weighting from hard nearest-neighbour lookup | Q/K/V and attention misconception notes | Explicit prose guardrails | Explained; not directly assessed |
| Interpret attention weights cautiously | Attention lesson and Q/K/V page | Relative weighting, not semantic relevance or causal explanation | Strongly qualified; no dedicated exercise |

The existing attention exercise hub contains two relevant activities:
1. a hand calculation of a weighted value aggregation, including swapping values while holding weights fixed;
2. a NumPy projection exercise that checks Q/K/V shapes and explains why changing W_V does not change QK-derived scores.

The exercise hub itself labels further score/weight calculations, cautious interpretation and causal-invariance reasoning as planned work. Therefore, a proposal for more generic projection or weighted-sum exercises would duplicate existing material.

## 3. Actual incremental gaps

The most defensible remaining opportunities are **assessment gaps**, not missing explanations.

### A. Dot product versus cosine similarity

The advanced Q/K/V deep dive already states
\[
q^\top k = \lVert q\rVert\,\lVert k\rVert\cos(\theta).
\]
A short numerical contrast can test whether learners understand that equal angles do not imply equal dot products when vector norms differ.

Target misconception: treating the dot product as cosine similarity or an angle-only measure.

### B. Softmax weighting versus hard retrieval

The lessons already explain that softmax distributes weight across accessible positions. A small numerical item can test whether the learner expects a weighted mixture or an argmax selection.

Target misconception: assuming that attention always selects one best-matching key/value pair.

### C. Functional role discrimination

The Q/K/V self-check tests the central distinction, while Codefinity contributes a useful role-confusion distractor pattern. A diagnostic item can test the distinction under a changed condition (e.g. change W_V while keeping Q and K fixed).

Target misconception: believing that V determines attention weights, or that changing V changes QK scores.

### D. Contextual transfer

The coreference/polysemy contrast is already present in the lesson. A short classification prompt can test whether learners can distinguish the two phenomena without implying that an attention head has been empirically shown to perform either task.

Target misconception: treating all contextual interpretation examples as the same linguistic phenomenon, or as evidence of a specific head's specialization.

## 4. Recommended minimal assessment bundle

Do not create a new page or duplicate the existing worked examples. Add a small optional diagnostic set to the existing Attention section of `site/en/exercises.qmd` and `site/fr/exercises.qmd`, only after review.

| Item | Format | Expected reasoning | Main outcome |
|---|---|---|---|
| 1. Norms matter | Two vector pairs with the same angle but different norms; compare dot products and cosine similarities | Dot products differ in magnitude while cosine similarities agree | Geometric precision |
| 2. Soft mixture | Two scores with non-degenerate softmax weights and two distinct values; compare softmax aggregation with argmax retrieval | Both values contribute to the weighted sum unless a weight is exactly zero | Computational interpretation |
| 3. Projection roles | Change W_V while holding X, W_Q and W_K fixed; predict which intermediate quantities change | Q, K, scores and weights stay fixed; V and generally the output can change | Functional discrimination |
| 4. Context transfer | Classify a pronoun-antecedent example and a polysemous-word example | Coreference relates expressions; polysemy selects a sense of one expression | Transfer and conceptual distinction |

Items 1–3 are the recommended minimum. Item 4 is optional because the current lesson already contains the contrast and it may be better suited to a quick self-check than an extended calculation.

## 5. Evaluation rubric

Use a criterion-based rubric rather than treating a single correct multiple-choice answer as proof of understanding.

| Criterion | 0 — not yet | 1 — partial | 2 — demonstrated |
|---|---|---|---|
| Geometric distinction | Equates dot product with cosine | Mentions norms but cannot use them | Correctly explains and computes the norm effect |
| Soft versus hard attention | Describes attention as selecting one winner | Recognizes multiple weights but miscomputes output | Correctly computes and interprets a weighted mixture |
| Q/K/V roles | Confuses V with matching/score computation | States roles but fails a changed-parameter case | Correctly predicts invariants under W_V-only changes |
| Linguistic transfer | Conflates the two phenomena | Identifies examples but not the distinction | Correctly distinguishes coreference and lexical polysemy |

Suggested interpretation:
- 0–2: revisit the functional intuition and worked example;
- 3–5: core roles are emerging; revisit the specific failed criterion;
- 6–8: the assessed distinctions are demonstrated on these items.

These thresholds are provisional instructional heuristics, not validated psychometric cut-offs. Do not report them as a validated measure of mastery.

## 6. How to evaluate whether the integration helped

If the project later has access to learner feedback or a small pilot:

1. Record the version of the lesson and exercise set.
2. Use the same learning outcomes and equivalent, not identical, diagnostic items before and after the lesson.
3. Score explanations with the rubric above; retain written reasoning, not just correctness.
4. Inspect item-level error patterns and distractor selections.
5. Ask learners which explanation (recommendation-system analogy, geometric treatment, linguistic contrast) helped and what remained confusing.
6. Report sample size, recruitment context, missing responses and limitations. A small convenience sample is formative feedback, not a generalizable efficacy study.

Without learner data, limit claims to content coverage, assessment design and technical validation.

## 7. Integration decision

- **Canonical Q/K/V page:** no new section required; current multi-perspective explanation is appropriately layered.
- **Canonical attention page:** no duplicate derivation required; it already owns scores, scaling, softmax and aggregation.
- **Concept graph and learning route:** no change justified.
- **Exercise hub:** candidate for a bounded optional diagnostic bundle focused on the four gaps above.
- **Visual assets:** no external illustration reuse proposed; existing asset decisions remain unchanged.
- **External source scans:** no further scan required for this assessment design.

## 8. Traceability and next work

- Q/K/V source reviews and extractions are linked from the [living collection](../source-reviews/qkv-source-collection.md).
- The multi-source synthesis records source contributions and their dispositions.
- The coverage matrix distinguishes source coverage from project coverage.
- The current EN/FR pages remain the canonical learning resources.

**Next implementation gate:** inspect exercise conventions and bilingual parity, then add only the three minimal diagnostic items if they remain non-duplicative. Keep the linguistic transfer prompt optional. Validate the arithmetic independently and preserve existing exercises.


## 9. Post-implementation reconciliation — 2026-11-05

This section supersedes the earlier proposed diagnostic bundle in section 4. It records what was implemented and what remains only a candidate.

| Topic | Current project evidence | Decision |
|---|---|---|
| Dot product versus cosine | The advanced Q/K/V deep dive gives the norm/angle identity. [PR #489](https://github.com/JM-Brun/llm-lab/pull/489) adds a deterministic regression fixture showing that dot-product and cosine rankings can differ. The existing learner-pilot protocol in [#447](https://github.com/JM-Brun/llm-lab/issues/447), extended by [PR #490](https://github.com/JM-Brun/llm-lab/pull/490), includes an optional geometry probe. | Regression coverage is implemented; a formative probe is prepared but unrun. Do not add a separate exercise page unless learner evidence shows a remaining gap. |
| Softmax mixture versus hard retrieval | The canonical attention lesson already works through non-degenerate weights (approximately 0.67/0.33) and the resulting weighted output. The source audit and #473 decision record found no need for another generic exercise. | No duplicate exercise. [#480](https://github.com/JM-Brun/llm-lab/issues/480) was closed as not planned; revisit only if pilot observations show that learners still infer argmax retrieval. |
| Q/K/V role discrimination | The canonical self-check asks which projections determine weights and which vectors are aggregated. The exercise hub includes the W_V-only counterfactual. The #447 protocol now records a pre-reading role baseline and a post-reading V-only counterfactual. | Existing instructional coverage is retained; the protocol adds a way to observe understanding without adding a duplicate quiz. |
| Contextual transfer | The Q/K/V page contrasts pronoun coreference with lexical polysemy and explicitly limits claims about head specialization. | Explanation is present; no extra exercise is justified before learner evidence. |

### Evidence status

- **Implementation regression evidence:** PR #489 is merged; Python CI and Quarto passed. Its tests validate selected numerical and shape invariants, not learner understanding.
- **Pilot protocol:** PR #490 is merged with bilingual prompts and a 0–2 rubric. It is a protocol only; no participant has been observed.
- **Rendered/accessibility review:** still open in [#483](https://github.com/JM-Brun/llm-lab/issues/483). Run the independent pilot only after the published EN/FR pages receive the required browser review.
- **Learning outcomes:** no pre/post learner data or efficacy evidence exists. Keep all claims at the level of content audit, implementation tests and protocol design.

### Update after the bilingual Q/K/V learning note

[PR #506](https://github.com/JM-Brun/llm-lab/pull/506) adds a collapsed EN/FR explanation of position-wise projections and gradient-based learning. It makes the existing statement “learned jointly” operational: Q/K gradients flow through score computation and normalization, while V gradients flow through weighted aggregation. The displayed matrix-gradient identities are local linear-layer derivatives for fixed X and no bias; they are not a full Transformer backpropagation derivation. The change adds no new learner exercise and does not claim measured learning improvement. CI, Quarto rendering and rendered disclosure/equation inspection remain required on the final PR head.

### Current implementation decision

Do not implement the earlier four-item learner-facing diagnostic bundle as a new exercise page. Reuse the existing lesson and exercise coverage, the regression tests in #489, and the single pilot protocol in #447. Add a new learner-facing item only if the pilot identifies a specific residual misconception and the item can be placed in the existing exercise hub without duplicating current tasks.


## 10. Operational Q/K/V competencies and exercise implementation — 2026-11-05

**Decision update:** this section supersedes the conflicting earlier recommendation in §9 not to add learner-facing exercises. The five operations are now an explicit requirement, so the bilingual exercise hub has been expanded in a bounded way rather than adding a separate exercise page or duplicating the attention workbench.

The five operations below are now the explicit learner-outcome contract for the Q/K/V lesson. Each must be elicited by an observable task and assessed from the learner's reasoning.

| Operation | Observable evidence | Exercise location |
|---|---|---|
| Recognize the three roles | Distinguish score/weight formation (Q/K) from transmitted content (V) in a changed situation | Existing role self-check and projection exercise |
| Reconstruct the projections | Write the three matrix products, infer shapes, and execute a small NumPy projection | Existing sequence-projection exercise, retained and linked from the lesson |
| Understand their learning | Explain indirect optimization from the final loss, distinguish gradient paths, and state local linear-layer gradient identities | New conceptual/derivation exercise in the Attention section |
| Predict parameter-change consequences | Predict invariants and potentially changing quantities under separate W_Q/W_K/W_V interventions | New parameter-counterfactual exercise |
| Transfer the reasoning | Reconstruct the provenance of Q/K/V in cross-attention, then distinguish the K/V head-sharing changes in MQA/GQA from the stable Q/K-versus-V functional roles | New cross-attention transfer exercise |

The EN/FR Q/K/V pages now state these five operations explicitly and link them to the exercise hub. The bilingual exercise hub contains corresponding tasks. Existing weighted-sum work remains owned by scaled-dot-product attention; no duplicate score/softmax derivation is introduced here.

### Assessment rule

Score the reasoning, not only the final answer. Require learners to state what is held fixed, distinguish a quantity that *can* change from one that *must* change, justify parameter interventions from functional dependencies, and distinguish shared-input self-attention from two-stream cross-attention.

These additions establish authored content and exercise coverage, not learning effectiveness. The formative pilot in #447 remains necessary to test independent performance and transfer.
