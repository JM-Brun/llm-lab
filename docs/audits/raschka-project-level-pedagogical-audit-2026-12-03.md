# Raschka project-level pedagogical audit — 2026-12-03

**Status:** project-level synthesis of existing source audits and bounded delta checks. This report does not replace the chapter/appendix audits, certify every upstream notebook, or claim learner mastery.

## Executive conclusion

Raschka's *Build a Large Language Model (From Scratch)* offers a coherent, linear, implementation-led route: understand the system, prepare text, implement attention and a GPT, train it, then adapt it for classification and instruction following. Its repository extends that book with framework examples, exercises, performance work and later model-family implementations.

LLM Lab should not reproduce that table of contents or create a parallel PyTorch implementation. Its distinctive architecture is already different and complementary:

- **Understand** explains the conceptual and mathematical model in a bilingual route.
- **Build** follows implementation dependencies and keeps implementation evidence separate from conceptual coverage.
- **Deepen** holds optional mathematical, architectural and framework-specific detail.
- **Practice & experiment** checks understanding and tests claims without copying source exercises.

The two primary routes are intentionally independent. The main integration decision is therefore **selective reuse and precise gap ownership**, not page-count expansion. The most consequential remaining implementation boundary is still G8 (training through GPT parameters), subject to its prerequisite gate. Pretrained-checkpoint loading and downstream adaptation remain separate A1–A4 capabilities.

## Evidence base and provenance

### Upstream revision

- Repository: [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- Revision inspected for this synthesis: [f03d8e8feab1afdd9ac303e3e5c4a9d0dd6397ee](https://github.com/rasbt/LLMs-from-scratch/commit/f03d8e8feab1afdd9ac303e3e5c4a9d0dd6397ee), dated 2026-11-26.
- Earlier Chapter 5 audit baseline: fb009538a8875f481a10f3f1f7b93b9ee51a42e3, recorded in #99 / PR #348.

The upstream repository is a living code catalogue, not a frozen copy of the book. Its bonus directories include model families and performance topics added after the main chapter sequence. A folder appearing in the repository is not evidence that every file in it was inspected.

### Canonical audits to reuse

The following dedicated audits are the canonical source-to-LLM-Lab evidence. The bounded inspections recorded in #757 on 2026-12-03 are spot-checks against the newer upstream pin; they are not replacement audits.

| Source scope | Canonical audit | Current disposition |
|---|---|---|
| Chapter 1 — Understanding LLMs | [#95](https://github.com/JM-Brun/llm-lab/issues/95) | Reuse the completed overview/lifecycle audit |
| Chapter 2 — Working with Text Data | [#96](https://github.com/JM-Brun/llm-lab/issues/96), plus tokenizer work [#472](https://github.com/JM-Brun/llm-lab/issues/472) / [#1319](https://github.com/JM-Brun/llm-lab/issues/1319) | Reuse the data-to-token and training-example crosswalk; G2 corpus-to-batch work remains under [#58](https://github.com/JM-Brun/llm-lab/issues/58) and [#78](https://github.com/JM-Brun/llm-lab/issues/78) |
| Chapter 3 — Coding Attention Mechanisms | [#97](https://github.com/JM-Brun/llm-lab/issues/97), supplemented by [PR #2020](https://github.com/JM-Brun/llm-lab/pull/2020) | Reuse the attention audit and the Raschka article ingestion; do not duplicate Q/K/V explanations or existing causal-invariance tests |
| Chapter 4 — Implementing a GPT Model | [#98](https://github.com/JM-Brun/llm-lab/issues/98) | Reuse the architecture/shape/parameterisation audit; keep the NumPy reference as the single Build implementation |
| Chapter 5 — Pretraining on Unlabeled Data | [#99](https://github.com/JM-Brun/llm-lab/issues/99) / [PR #348](https://github.com/JM-Brun/llm-lab/pull/348) | Reuse the training-loop, data-split, checkpoint and pretrained-weight analysis; only the upstream delta since its earlier pin is added here |
| Chapter 6 — Fine-Tuning for Text Classification | [#100](https://github.com/JM-Brun/llm-lab/issues/100) | Reuse the A2 audit, including duplicate-text leakage and the classification readout contract |
| Chapter 7 — Fine-Tuning to Follow Instructions | [#101](https://github.com/JM-Brun/llm-lab/issues/101) | Reuse the A3 audit, including prompt/response serialization, target masks and evaluation limits |
| Appendix A — Introduction to PyTorch | [#102](https://github.com/JM-Brun/llm-lab/issues/102) | Reuse the framework-prerequisite audit; PyTorch remains an optional API reference |
| Appendix B — References and Further Reading | [#103](https://github.com/JM-Brun/llm-lab/issues/103) | **Still partial/open.** The public GitHub directory has a README but no bibliography; only a limited Manning excerpt was accessible in the prior audit |
| Appendix C — Exercise Solutions | [#104](https://github.com/JM-Brun/llm-lab/issues/104) | Reuse the 21-activity learning-objective map; do not reproduce source solutions |
| Appendix D — Training-loop improvements | [#105](https://github.com/JM-Brun/llm-lab/issues/105) | Reuse the training-loop extensions audit; this does not authorize G8 |
| Appendix E — LoRA | [#106](https://github.com/JM-Brun/llm-lab/issues/106) | Reuse the factorisation, scaling, parameter-accounting and evaluation audit; A4 remains a separate optional branch |

Related architecture and source-ownership references: [#78](https://github.com/JM-Brun/llm-lab/issues/78), [#86](https://github.com/JM-Brun/llm-lab/issues/86), [#87](https://github.com/JM-Brun/llm-lab/issues/87), [G8 gate #656](https://github.com/JM-Brun/llm-lab/issues/656).

## Pedagogical architecture: comparison, not chapter mirroring

### Raschka's progression

The repository README describes a book designed to develop, pretrain and fine-tune a GPT-like model from the inside out. The main progression is:

1. establish an LLM mental model;
2. turn text into tokens, IDs, windows and batches;
3. construct attention mechanisms;
4. assemble a decoder-only GPT;
5. connect the next-token objective to a training/evaluation loop and pretrained-weight loading;
6. transfer a pretrained model to classification;
7. prepare instruction data and perform supervised instruction adaptation.

The appendices provide supporting or optional layers: PyTorch foundations (A), references (B), exercise solutions (C), training-loop extensions (D), and LoRA (E). The repository also contains a substantial optional catalogue of later architectures, optimizers and performance experiments.

The main teaching mechanism is a sequence of executable PyTorch notebooks and corresponding scripts, with diagrams, small numerical examples, chapter exercises and solution notebooks. Appendix A is an optional framework primer rather than a prerequisite to the whole book. The README also advertises a 17 h 15 companion video course and a separate 170-page “Test Yourself” PDF; neither resource was inspected for this audit.

### LLM Lab's progression

LLM Lab deliberately separates two questions:

- **Understand:** what the model computes, why the operations work, and what claims the mathematics supports.
- **Build:** which implementation dependencies must be satisfied to construct and verify a small GPT.

Deepen is optional technical or mathematical detail; Practice & experiment supplies retrieval, calculations, counterexamples and executable checks. They are destinations, not additional mandatory linear curricula.

This separation avoids a common pedagogical error: assuming that a learner must complete an implementation before understanding the concept, or that a conceptual page proves an implementation works. It also lets LLM Lab retain framework-independent explanations while using NumPy for its single reference implementation.

### Crosswalk and decisions

| Raschka contribution | LLM Lab destination / owner | Decision |
|---|---|---|
| Text, tokenisation, windows and shifted targets | Understand text/tokenisation; Build G1/G2; #58, #78, #96, #472/#1319 | Existing conceptual and minimal window coverage is reused. Do not duplicate the loader. The optional Tensor.unfold variant saves storage in the reported setup but is harder to read and does not establish a meaningful bottleneck; retain as optional reference only. |
| Stepwise attention construction and multi-head implementation | Q/K/V, scaled dot-product attention, causal masking; Build G4; #97, #78, #2020 | Existing canonical lessons already cover the learner-facing concepts. The source remains an implementation reference; no second QKV derivation or new attention concept is justified. |
| Causal-mask behavioural test | Causal-masking Practice and tests under the existing attention/GPT implementation | Rejected as a new exercise: LLM Lab already tests future-token invariance at attention and full-GPT levels. A second equivalent prompt would be duplication. |
| PyTorch buffers and module lifecycle | Appendix A / Build framework reference; #102 | Optional implementation detail. It is not a new attention concept and should not be made a prerequisite for the NumPy route. |
| Full GPT assembly in PyTorch | Build G3–G7 and GPT walkthrough; #98, #78 | Keep Raschka as an alternative framework reference. Do not create a second GPT implementation that fragments the single NumPy reference. |
| Pretraining objective, train/validation loop, AdamW, sample generation and model-weight save/load | Understand loss/training loop; Build G8; #99, #105, #656 | Concepts are already explained; a real trainable GPT remains a major implementation gap. Preserve the private prerequisite gate. A tiny-corpus demonstration is not evidence of meaningful pretraining or generalisation. |
| GPT-2 checkpoint conversion/loading | Build A1; gpt2_weights.py; G9 tests | A1 is **partial**: state-dict mapping and validation against synthetic tensors/random Hugging Face weights exist; the published checkpoint has not been validated in this repository. Do not claim a downloaded GPT-2 checkpoint was loaded. |
| Classification fine-tuning | A2; #100 | Separate downstream task. Do not add it to the core autoregressive GPT route. |
| Instruction fine-tuning and preference methods | Understand post-training; Practice post-training; A3; #101 | The concepts are already present. Keep SFT, DPO and RLHF distinct; no second overview lesson. A3 implementation remains a separate future branch. |
| LoRA | Understand post-training; Practice post-training; A4; #106 | The core concept is already covered. The source notebook is a classification example, not instruction tuning. Keep applied factor-shape, target-module, merge and evaluation checks in optional A4/Deepen work. |
| Exercises and answer keys | Bilingual Practice collections; #104 | Reuse learning-objective mapping only. Do not copy prompts or solutions; retain LLM Lab's original exercises and stable bilingual IDs. |
| Later architecture families and performance work | Optional Deepen catalogue, only when tied to a concrete learning objective | Do not treat every bonus folder as a core requirement. Add an architecture-specific comparison only when it explains a real design trade-off or validates a transferable invariant. |

## Chapter 5 delta since the earlier audit

The Chapter 5 audit #99 pinned fb009538a8875f481a10f3f1f7b93b9ee51a42e3; the current project audit pin is f03d8e8feab1afdd9ac303e3e5c4a9d0dd6397ee. The bounded comparison found these material changes in Chapter 5:

- gpt_download.py now supports explicit OpenAI, Hugging Face and Backblaze sources, with fallback order and temporary-file/atomic replacement. A mocked test checks source order. This improves the optional checkpoint acquisition path; it does not prove that a downloaded checkpoint matches the NumPy reference.
- The Gutenberg training example now defines checkpoint frequency in completed optimizer updates and has a test for checkpoints at steps 20, 40 and 60. This fixes a prior checkpoint-frequency condition in that optional long-corpus example.
- The notebook and generation script correct the softmax probability shape comment to (batch_size, vocab_size); this is documentation-only.
- The core short-story training loop has no material algorithmic change in the compared Chapter 5 files.

No LLM Lab lesson or implementation change follows from these upstream maintenance deltas.

## Technical and evidential guardrails

1. **Educational run versus pretraining evidence.** The Chapter 5 baseline uses one short story, splits raw text 90/10 before windowing, and does not reserve a separate test set. Its purpose is to make the training loop observable, not to establish generalisation or reproduce large-scale GPT-2 pretraining.
2. **Classification leakage.** Chapter 6's SMS split contains exact-text overlap across train and test under the audit's stated normalization. A2 must split duplicate/prompt families before evaluating.
3. **SFT target policy.** Chapter 7's main collator supervises the concatenated sequence; response-only supervision is a separate masking choice. Do not silently attribute the response-only objective to the main notebook.
4. **Loss/perplexity limits.** Mean token NLL/perplexity measures likelihood on the evaluated token distribution; it is not a direct measure of factuality, instruction following or user utility.
5. **No benchmark transfer.** Hardware-specific timings, accuracy figures and judge-model scores in upstream materials are not LLM Lab results. They require a pinned environment, data, protocol and independent reproduction before reuse.
6. **Static inspection boundary.** The 2026-12-03 checks of Chapter 3/4 and the appendices were static and bounded. No upstream training notebook, DDP script, LoRA run or benchmark was executed.
7. **Rights.** The pinned repository's LICENSE.txt applies Apache-2.0 to the code repository and carries a 2023–2026 Sebastian Raschka copyright notice. Its definition explicitly excludes books and related images. Code reuse must preserve the licence/attribution notices and mark modified files; do not infer that book text, notebook figures or images are Apache-licensed.
8. **Uninspected companion material.** The video course and “Test Yourself” PDF were identified from the README but not inspected. Appendix B remains partial under #103 because the full edition was not verified.

## Final integration decision

- **No new core Understand lesson or canonical concept is justified** by this project-level comparison.
- **No second PyTorch GPT implementation is justified** while the NumPy reference remains the single Build implementation.
- **G8 remains gated** by #656. The source audit does not waive its prerequisite review.
- **A1 remains partial** until a pinned published checkpoint and compatible tokenizer are actually loaded and checked against the reference.
- **A2/A3/A4 remain separate adaptation branches**, not additions to G8.
- **Appendix B remains the only identified source-audit access limitation** in the baseline chapter/appendix inventory (#103).
- Preserve the source-to-destination evidence in the existing audits; use this report as the project-level synthesis, not a second detailed issue backlog.
- For a focused comparison of the two learning architectures on positional information and Q/K/V, use the [2026-12-10 comparative crosswalk](raschka-vs-llm-lab-positional-attention-learning-crosswalk-2026-12-10.md). It reuses #97/#98 and the existing Q/K/V learning-graph comparison; it does not reopen the source scans or authorize duplicate lessons.

## Revisit triggers

Reopen this synthesis only when one of the following materially changes:

- the upstream main-chapter sequence or the set of core/bonus materials in the pinned repository;
- an existing LLM Lab owner (#58, #78, #656, A1–A4) changes its implementation or acceptance evidence;
- a published checkpoint is actually loaded and verified, or the A1 status changes;
- Appendix B becomes accessible in an identifiable complete edition;
- a new bonus architecture supplies a demonstrably transferable learning contribution not already represented in LLM Lab.

The operational backlog remains in GitHub Issues, principally [#757](https://github.com/JM-Brun/llm-lab/issues/757) for this project-level synthesis and the dedicated audit/implementation issues listed above.
