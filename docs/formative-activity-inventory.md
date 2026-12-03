# Minimal formative activity inventory — text to representations

> **Status: integrated formative design inventory.** The three bundles TR-A/B/C are published in the bilingual exercise hub. This document preserves their design contract and traceability; it does not certify mastery, retention or instructional effectiveness. The wider Text data collection contains additional exercises outside this three-bundle sequence. The project owner reviews content progressively during normal editorial reading; no separate independent reviewer or learner pilot is planned. The inventory stage [#313](https://github.com/JM-Brun/llm-lab/issues/313) is closed; [#220](https://github.com/JM-Brun/llm-lab/issues/220) owns the TR-A/B/C design and answer-key deliverable. The detailed answer-key source remains [formative-sequence-text-to-representations.md](formative-sequence-text-to-representations.md).

## Design decision

The first sequence contains **three substantial activity bundles**, not six independent exercises. The six existing draft sections TR-01–TR-06 are retained as subparts, scaffolds, and optional extensions; no mathematical content or misconception feedback is discarded.

- TR-01 remains the pipeline reconstruction.
- TR-02, TR-05 and TR-03 become one progressive lookup-and-shape activity: calculate first, complete a scaffold, then generalize to a batch.
- TR-04 and TR-06 become one diagnosis-and-prediction activity: classify claims, then predict which representation can change under controlled changes to identity, position or context.

Suggested order: **TR-A → TR-B → TR-C**. This is a first formative sequence, not a delayed transfer test or a mastery assessment.

## Activity inventory

| Stable ID (FR/EN) | Observable outcome | Prerequisites and canonical lesson | Response format | G milestone | Success criterion |
|---|---|---|---|---|---|
| **TR-A — Reconstruct the representation pipeline** / **Reconstruire la chaîne des représentations** | Reconstruct source text → tokenizer units → integer IDs → embedding lookup → initial token vectors → architecture-dependent position handling/network computation → contextualized hidden states; explain what each transition does. | First pass through [Text and data](../site/en/text-data.qmd) / [Texte et données](../site/fr/text-data.qmd) and [Embedding space](../site/en/embedding-space.qmd) / [Espace des embeddings](../site/fr/embedding-space.qmd). | Ordered sequence plus one-sentence explanation per transition; short justification of where positional handling belongs. | **G1–G3** (input representation and transition into G3). | All objects are correctly ordered and distinguished; IDs are discrete indices, lookup does not contextualize, and positional handling is not described as universal. |
| **TR-B — Calculate lookup and trace tensor shapes** / **Calculer un lookup et suivre les formes des tenseurs** | Select the correct rows from a synthetic embedding matrix; compute the resulting vectors; infer single-sequence and batched shapes; explain why the vocabulary axis is not retained after lookup. | [Embedding space](../site/en/embedding-space.qmd) / [Espace des embeddings](../site/fr/embedding-space.qmd); [Tensors](../site/en/tensors.qmd) / [Tenseurs](../site/fr/tensors.qmd) as an optional notation reference, not a prerequisite gate. | Hand calculation of selected rows, matrix result, shape table with named axes, and a short explanation. | **G3 — Represent tokens.** | Exact selected rows and output; correct shapes (L,d), (B,L) and (B,L,d) with axes named; no confusion between vocabulary size and embedding dimension; no claim that lookup mixes positions. |
| **TR-C — Diagnose identity, position and context** / **Distinguer identité, position et contexte** | Evaluate claims about fixed IDs, initial lookup vectors and contextualized states; predict what can change when a token moves, its identity changes, or visible preceding context changes. | [Contextualized representations](../site/en/contextualized-representations.qmd) / [Représentations contextualisées](../site/fr/contextualized-representations.qmd), [Positional encoding](../site/en/positional-encoding.qmd) / [Position et RoPE](../site/fr/positional-encoding.qmd); TR-A and TR-B. | Classification (valid / invalid / architecture-dependent) with justification, followed by a compact prediction table. | **G3 — Represent tokens.** | Distinguishes fixed-table lookup invariants from position/context-dependent computations; qualifies absolute position embeddings versus RoPE; respects causal masking; makes no unsupported claim about the magnitude or propagation of numerical changes. |

## Traceability to the six existing draft sections

| Inventory activity | Existing detailed draft sections | Treatment |
|---|---|---|
| TR-A | TR-01 | Retain as the core reconstruction task. |
| TR-B | TR-02 + TR-05 + TR-03 | Merge into one progressive activity: explicit lookup calculation → scaffolded axis completion → batch-shape generalization. Keep each existing hint, worked value and misconception as a stage or feedback item; remove repeated instructions only during later editorial integration. |
| TR-C | TR-04 + TR-06 | Merge claim classification and controlled prediction into one diagnosis activity. Preserve architecture qualifications, causal-mask condition, and the distinction between qualitative dependency and guaranteed nonzero numerical change. |

The existing six-section draft remains the detailed answer-key source until the consolidated FR/EN artifact is edited and reviewed. This inventory does not silently delete or supersede it.

## Scope and release boundaries

- No question bank, quiz engine, learner tracking, or new concept page.
- No transfer/retention assessment at this stage. TR-C is a within-sequence prediction and misconception-diagnosis task, not evidence of durable learning.
- Toy embedding values remain explicitly synthetic; IDs are not metric coordinates.
- FR/EN versions must preserve mathematical content, difficulty, hints, solutions, and feedback.
- The project owner reviews the TR-A/B/C answer keys progressively during normal editorial reading; no separate independent reviewer is scheduled. Explicit approval is recorded only when the owner states it, in the single author-validation ledger.
- Automated FR/EN desktop/mobile rendering of the exercise hub is documented in #329 (PRs #710/#715); manual screen-reader, real-touch and remaining semantic checks are still open in [#329](https://github.com/JM-Brun/llm-lab/issues/329).
- The four canonical-page browser review in [#320](https://github.com/JM-Brun/llm-lab/issues/320) is closed; it is not an active release gate.
- The activities are integrated and published as formative practice. Do not describe them as a validated instructional intervention or evidence of mastery; no learner-outcome evaluation is planned. Owner approval is recorded only when explicitly stated in the single author-validation ledger.

## Current ownership and evidence

This inventory is the durable design/traceability reference, not a second operational checklist.

| Issue | Responsibility | Current boundary |
|---|---|---|
| [#220](https://github.com/JM-Brun/llm-lab/issues/220) | TR-A/B/C sequence design, answer-key coherence and integration. | Deliverable complete; owner-led review continues through normal editorial reading, with no separate review gate. |
| [#329](https://github.com/JM-Brun/llm-lab/issues/329) | Exercise-hub accessibility and semantic validation. | Automated FR/EN desktop/mobile checks are complete; manual screen-reader, real-touch and remaining semantic checks are open. |
| [#130](https://github.com/JM-Brun/llm-lab/issues/130) | Cross-cutting learning-design coordination. | Keep Practice transversal and the existing G3 mapping; do not create a parallel curriculum. |

[#313](https://github.com/JM-Brun/llm-lab/issues/313), [#320](https://github.com/JM-Brun/llm-lab/issues/320) and [#87](https://github.com/JM-Brun/llm-lab/issues/87) are closed. Their completed inventory, canonical-page review and source-level curriculum-map work are not to be repeated. The separate text-to-attention learner pilot [#447](https://github.com/JM-Brun/llm-lab/issues/447) is not planned; it is not part of TR-A/B/C and no learner-outcome evidence is claimed.

For current execution order and acceptance status, consult the owning issues above. No additional task list is maintained here.

## Notation note

The lookup exercise uses `d` for the embedding width in its small matrix example. The optional tensor reference uses `D` for the model feature width and `d_h` for a per-head width. In this G3 example, `d` and `D` denote the same feature-axis role; they are local notation choices, not different dimensions. Keep the mapping explicit when integrating the exercise into the tensor lesson. Do not infer that `d` and `D` are interchangeable in every formula or architecture.
