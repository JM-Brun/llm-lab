# Full LLM curriculum and coverage plan

**Role:** strategic curriculum topic-coverage specification, not an operational backlog or a second learning-path definition. This document owns coverage against relevant sources, curriculum topic scope, and coverage assessment. The canonical progression and dependencies belong to [learning-path.md](learning-path.md); page-level content ownership belongs to [content-section-mapping.md](content-section-mapping.md); editorial and cross-repository contracts belong to their dedicated documents. GitHub Issues and Pull Requests alone track actionable work, priorities, owners, execution dependencies and completion state. Theory lessons are validated for conceptual/scientific quality; Build milestones are validated for executable implementation and tests. It does not authorize drafting all lessons, adding model implementations, or running new experiments immediately.

**Primary baseline:** Sebastian Raschka, [*Build a Large Language Model (From Scratch)* source repository](https://github.com/rasbt/LLMs-from-scratch). The repository evolves; re-check its README and chapter folders before marking coverage complete. The dated comparison with the [Raschka book path and Hugging Face Course](source-reviews/learning-path-comparison-2026-11-05.md) records transferable principles and explains why LLM Lab does not mirror either curriculum. The focused [Raschka–LLM Lab crosswalk for positional information and Q/K/V](audits/raschka-vs-llm-lab-positional-attention-learning-crosswalk-2026-12-10.md) extends that comparison by reusing the Chapter 3/4 audits and existing comparative concept models; it does not create a second coverage matrix.

**Complementary explanations:** [Jay Alammar, The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/), [The Illustrated Transformer From Scratch](https://idtjo.hosting.acm.org/wordpress/the-illustrated-transformer/), [Jay Alammar, The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/), and [3Blue1Brown's GPT lessons](https://www.3blue1brown.com/lessons/gpt/).

## 1. Editorial contract

The first-pass status of existing pages is tracked in the [public page audit inventory](audits/page-audit-evidence-log.md). It is deliberately partial: source inspection, rendered-page review, scientific validation, and learner mastery are tracked separately.

The shared [reader-experience and editorial method](reader-experience-and-editorial-method.md) defines progressive disclosure, non-linear navigation, page types, and review criteria. This curriculum document defines topic coverage and dependencies; where wording could imply that every reader must follow one fixed sequence, use the shared method as the reader-experience rule.

- Keep the course bilingual (French and English) and the concept pages canonical: explain one concept deeply, then link to it instead of duplicating it.
- Separate overview pages, concept pages, exercises, implementations/tests, experiment reports, and private mastery evidence.
- Treat the curriculum as a navigable concept graph with a suggested route, not a mandatory linear book. Each overview should work without requiring mastery of every linked deep dive; each deep dive should connect back to the system-level question.
- Explain intuition, notation, tensor shapes, assumptions, numerical issues, misconceptions, counterexamples, failure modes, and limits—not just the happy path.
- Cite research papers and official documentation for technical claims. Attribute external diagrams and link to their original pages. Do not copy an illustration merely because it is publicly accessible.
- State clearly what exists, what has been validated, and what is only planned. A passing test, rendered page, low training loss, or completed exercise does not by itself demonstrate mastery.
- Before a new implementation or experiment, validate only the **specific minimum conceptual prerequisites** needed for that next step in the private `career-knowledge` inventory. Learn local tensor, probability, and gradient operations in context; optional general mathematics and advanced derivations are not blanket gates for building a small GPT.
- Use Raschka's book and repository as a **coverage baseline**, not as text, code, or exercise material to reproduce. Write original explanations and exercises; link to the source.
- The ACM-hosted article presents a useful modern-block perspective, but it is not a substitute for explaining the original encoder–decoder Transformer and why decoder-only GPT differs.

## 2. Target information architecture

The curriculum covers two independent primary learning paths: **Theory / Understand**, which explains the scientific and conceptual mechanisms of LLMs, and **Build**, which develops the ability to implement, train, validate and use a small GPT. **Deepen** and **Practice & experiment** support either path; they are not additional mandatory curricula.

This document assesses whether the relevant topics are covered. It does not define a second route, milestone sequence, computational graph, page contract or exercise framework. Use the canonical owners:

- [Learning path](learning-path.md) for the Understand progression, Build milestones, prerequisites, branches and completion evidence.
- [Canonical computational spine](canonical-computational-spine.md) for the shared prediction mechanism and its distinct inference, scoring, evaluation and training uses.
- [Content-section mapping](content-section-mapping.md) for page-level explanation ownership and destination classification.
- [Reader experience and editorial method](reader-experience-and-editorial-method.md) for page types, source synthesis, scientific quality, experiments, navigation and dedicated practice companions.

The two paths share concepts but not a mandatory order. Coverage in one destination does not imply that a topic must be duplicated in another; use contextual links to connect their distinct learning outcomes.

## 3. Coverage map against Raschka

This map follows the chapter and appendix structure advertised in the upstream repository README. It is a scope checklist, not a claim that LLM Lab already covers all details.

| Upstream topic | LLM Lab destination / planned destination | Current coverage status |
|---|---|---|
| Ch. 1 — Understanding LLMs | Orientation, Transformer overview, glossary, history | Partial: high-level GPT flow exists; broaden LLM families, training stages, limits and terminology after prerequisite review. |
| Ch. 2 — Working with text data | Text/data module; tokenization, BPE, special tokens, windows, dataloader | Gap: not yet a dedicated, comprehensive bilingual chapter. |
| Ch. 3 — Coding attention mechanisms | Q/K/V, scaled dot-product attention, causal masking, multi-head attention | Partial: conceptual pages exist; detailed shape contracts and implementation are not yet complete. |
| Ch. 4 — Implementing a GPT model | [EN/FR Transformer overview](../site/en/transformer.qmd); tensor, embedding and positional-encoding concept pairs; audit [#98](https://github.com/JM-Brun/llm-lab/issues/98) | Partial (source audit, 2026-10-29): system data flow and component roles are explained conceptually. Not evidenced as a complete, tested GPT: configuration contract, block-order/shape trace, parameter accounting, weight tying, and train/eval dropout tests remain gaps. See the [dated Chapter 4 audit](audits/raschka-coverage-reconciliation-2026-10-29.md#chapter-4-audit-result-2026-10-29); no implementation is authorized before the private prerequisite gate. |
| Ch. 5 — Pretraining on unlabeled data | Pretraining, optimizer/training loop, validation, generation, checkpointing | Gap/partial: objective concepts exist; full reproducible pretraining account is not present. |
| Ch. 6 — Fine-tuning for text classification | Optional adaptation milestone A2, supported by the existing data and evaluation lessons | Partial conceptual coverage. The [dated chapter 6 audit](audits/raschka-coverage-reconciliation-2026-10-29.md#chapter-6-audit-result-2026-11-22) documents readout, splits, baselines and the remaining A2 exercise. |
| Ch. 7 — Fine-tuning to follow instructions | Post-training, loss, data and evaluation lessons. Optional adaptation milestone A3 | Partial. The [dated chapter 7 audit](audits/raschka-coverage-reconciliation-2026-10-29.md#chapter-7-audit-result-2026-11-22) maps existing material and specifies the missing end-to-end evidence. |
| Appendix A — PyTorch introduction | Tensor and gradient lessons, training examples, and optional GPT-2 reference verification | Partial coverage of framework mechanics. See the [dated Appendix A audit](audits/raschka-coverage-reconciliation-2026-10-29.md#appendix-a-audit-result-2026-11-22) for the prerequisites by milestone. |
| Appendix B — References and further reading | Reference library | Partial: references exist; expand and categorize when the plan is reviewed. |
| Appendix C — Exercise solutions | Bilingual exercise catalogue, Build tasks and worked solutions | Partial coverage of the upstream activities. See the [dated Appendix C audit](audits/raschka-coverage-reconciliation-2026-10-29.md#appendix-c-audit-result-2026-11-22) for verified destinations and gaps. |
| Appendix D — Training-loop improvements | Training-loop diagnostics, scheduling, clipping, logging and checkpointing | Advanced/optional gap. |
| Appendix E — LoRA | Bilingual post-training lesson and exercises, followed by the planned A4 adaptation extension | Partial. See the [dated Appendix E audit](audits/raschka-coverage-reconciliation-2026-10-29.md#appendix-e-audit-result-2026-11-22) for the mathematical, implementation and evaluation gaps. |
| Bonus — tokenizer variants, dataloaders, embedding vs linear layers | Text-data concepts and exercise collection | Gap; cover only after core text-data concepts are validated. |
| Bonus — optimized attention, buffers, KV cache, FLOPs | Attention/inference/efficiency modules | Gap; distinguish conceptual description from measured performance. |
| Bonus — GQA, MLA, sliding-window attention, DeltaNet, MoE, KV sharing | Advanced architecture variants | Not core parity for the first pass; add as optional comparative notes with current primary sources. |
| Bonus — other model families, e.g. Llama/Qwen/Gemma | Architecture comparison and reference loading | Optional extension; avoid claiming one GPT implementation represents all LLMs. |
| Bonus — dataset utilities, evaluation, DPO, UI | Data quality, evaluation and preference optimization | Partial/gap; keep UI building out of the core learning objective. |
| Related Reasoning From Scratch material — verifier-based evaluation, self-consistency/refinement, RLVR/GRPO | Advanced evaluation and inference-time reasoning | Beyond the book baseline; candidate extensions, not initial requirements. |

## 4. Complementary perspectives to incorporate

### Jay Alammar — The Illustrated Transformer / Illustrated GPT-2
Use for visual intuition about embeddings, positional information, encoder–decoder flow, residual paths, attention, decoder blocks and GPT-2 data flow. Explicitly distinguish the original encoder–decoder Transformer from decoder-only GPT. Link to the author's figures rather than copying them. Check the source page's current version before citing a particular detail.

### ACM — The Illustrated Transformer From Scratch
Use as a complementary modern-architecture explanation: self-attention as the operation that mixes information across sequence positions; position-wise MLP as a per-vector operation; residual connections and normalization; and a comparison of modern model families. Explain that this framing is an abstraction: convolutional, recurrent, cross-attention, or other interactions can exist in broader architectures, and details vary across implementations.

### Harvard NLP — The Annotated Transformer

Use [the maintained annotated implementation](https://nlp.seas.harvard.edu/annotated-transformer/) to connect the original paper's equations to code and to see implementation choices made explicit. It is a bridge between paper and executable reference, not a current universal GPT blueprint: it follows the original encoder–decoder Transformer and has version-specific software and training conventions. Prefer the current version over the older 2018 URL when linking, and state which version is being discussed.

### DeepLearning.AI — How Transformer LLMs Work

Use [this course by Jay Alammar and Maarten Grootendorst](https://www.deeplearning.ai/courses/how-transformer-llms-work) as a compact, modern visual/video treatment of tokenization, embeddings, attention, Transformer blocks, and selected efficiency variants. It complements rather than replaces written derivations, primary papers, or runnable code. Course access and terms may change; do not make core learning dependent on enrollment or availability.

### Raschka's source repository
Use its chapter README files, notebooks, bonus folders, and code as a living index of topics, not as text to copy. At review time, distinguish:
- book core chapters and appendices;
- optional bonus implementations and architecture variants;
- newer material added after the book's original scope.
Pin links to the most specific upstream file where useful, and record the date reviewed.

### Visual policy
Prefer original SVG diagrams that clarify tensor flow, shapes, masking, train-vs-inference differences, or competing architecture choices. Each figure needs alt text and a nearby explanation of what it does **not** show. External images should be embedded only when reuse terms allow it; otherwise link to the original source. Keep a provenance entry for every external visual actually embedded.

## 4a. Existing-page audit: high-value additions before new lessons

This is a targeted gap analysis, not an instruction to add all the material now. Review each item against the current page and add only information that resolves a real omission or misconception.

| Existing canonical page(s) | Useful complementary material | Proposed treatment |
|---|---|---|
| `site/fr/transformer.qmd`, `site/en/transformer.qmd` | Raschka Ch. 1 and Ch. 4; Alammar's original encoder–decoder diagram and GPT-2 walk-through; 3Blue1Brown's animated intuition; Harvard NLP's annotated implementation; DeepLearning.AI's modern visual course; ACM's modern-block explanation | Keep the overview concise. Curate resources by role (intuition, original formulation, code, modern overview), explain the scope of each, and avoid implying that one architecture or implementation represents all GPT/LLM families. |
| `queries-keys-values.qmd` (FR/EN) | Raschka Ch. 3; ACM's interpretation of attention as cross-position information mixing | Check notation and tensor shapes end-to-end; distinguish learned projections from human-readable semantic labels; make clear that Q/K/V dimensions need not all match. Add shape tables only if they clarify the existing derivation. |
| `scaled-dot-product-attention.qmd` (FR/EN) | Raschka Ch. 3; ACM's weighted-sum derivation; 3Blue1Brown's animated intuition | Ensure the sequence scores → scale → mask where applicable → softmax → weighted sum is explicit, with the axis of softmax and shapes stated. Explain that weights are relative and do not constitute causal explanations of model output. |
| `causal-masking.qmd` / existing causal-mask illustration | Raschka Ch. 3–5; ACM's separation of position-mixing and position-wise operations | Preserve the distinction between a mask matrix and an end-to-end causal invariant. Make the future-token perturbation test the conceptual acceptance criterion; do not add code before knowledge is validated. |
| `tensors.qmd` (currently FR) | Raschka's notebook shapes and PyTorch appendix; Alammar's visual tensor flow | Plan an English counterpart before declaring bilingual coverage complete. Add shape annotations at key operations and distinguish batch, sequence, feature, head and vocabulary axes. |
| `embedding-space.qmd`, `positional-encoding.qmd` (currently FR) | Raschka Ch. 2/4 and the repository's architecture examples; Alammar's embedding/position visuals | Plan English counterparts. Distinguish token embedding lookup, contextual hidden states, learned absolute positions and rotary position mechanisms; avoid implying RoPE is an additive position embedding. |
| `mathematical-foundations.qmd`, logits, probabilities, likelihood, loss, gradients (FR/EN) | Raschka Ch. 5 objective and training code; official PyTorch loss conventions | Link the mathematical objective to shifted targets, ignored tokens, reduction conventions, and the reported validation loss. Keep notation consistent and do not conflate token loss with aggregate training loss. |
| `cross-entropy.qmd`, `entropy.qmd` (FR/EN) | Raschka's pretraining objective; 3Blue1Brown and Shannon/Cover–Thomas references | Preserve the distinction between entropy, cross-entropy, KL divergence, negative log-likelihood and perplexity. Add a compact relation diagram only if it prevents a specific misconception. |
| Existing glossary and Transformer history | Raschka Ch. 1 and upstream model-family examples; Alammar's original-versus-GPT-2 distinction | Add terms only when they appear in the course; date/version claims and link to primary sources. Avoid treating GPT-2 as representative of every current architecture. |
| Existing public course generally | Raschka chapters 2, 5, 6, 7 and appendices D/E | Main coverage gaps: text data/tokenization; complete training/pretraining flow; classification fine-tuning; instruction fine-tuning; evaluation; training-loop details; LoRA. Do not fill these gaps with broad summaries until prerequisite knowledge and page ownership are clear. |

## 5. Suggested sequencing and gates

This plan is not an execution schedule. Do not use a fixed sequence of documentation tasks or a second checklist here.

- For external-resource comparison and selective integration, follow the [source-to-learning integration workflow](workflows/source-to-learning-system-integration.md).
- For page creation, revision, bilingual parity and scientific/rendered review, follow the [reader experience and editorial method](reader-experience-and-editorial-method.md).
- Improve an existing canonical explanation before proposing a new page; a coverage gap is not automatically a new-page requirement.
- Apply prerequisite gates just in time to the specific implementation or experiment. The [roadmap](roadmap.md) defines the strategic quality gates; the learning path defines pedagogical and implementation dependencies.
- Track actionable work, priority, ownership and execution order only in GitHub Issues and Pull Requests, under the [issue-governance contract](issue-governance.md).

## 6. Definition of coverage

A topic is considered covered only when:
- a canonical explanation exists in French and English with equivalent claims and caveats;
- notation, tensor shapes and assumptions are explicit where relevant;
- at least one common misconception or discriminating counterexample is addressed where pedagogically useful;
- references support the claims and external visual provenance is clear;
- internal links and rendered math work;
- any implementation claim is backed by actual code/tests, not planned work;
- the learner can answer an unfamiliar transfer question and explain failure conditions, with mastery recorded privately in `career-knowledge`.

A topic is **not** covered merely because it appears in a heading, a diagram, a link, a checklist, or a roadmap.

## 7. Upstream references

- Raschka, [LLMs-from-scratch repository and chapter index](https://github.com/rasbt/LLMs-from-scratch).
- Raschka, [How to best read this book](https://github.com/rasbt/LLMs-from-scratch/blob/main/ch01/reading-recommendations.md).
- Alammar, [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/).
- Alammar, [The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/).
- [The Illustrated Transformer From Scratch (ACM-hosted article)](https://idtjo.hosting.acm.org/wordpress/the-illustrated-transformer/).
- [3Blue1Brown — Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt/).


## 8. Canonical ownership and scope boundary

This document is the curriculum **coverage** view. It is not a second table of contents, learning-path registry, page-ownership map, editorial method, or cross-repository procedure. Keep each question in its canonical owner:

| Question | Canonical owner | This curriculum plan does |
|---|---|---|
| What topics and source perspectives should the curriculum cover, and where are the gaps? | `full-curriculum-plan.md` (this document) | Maintain source coverage, topic-level assessment, and evidence-backed gap interpretation |
| In what conceptual order can learners study the material, and which dependencies distinguish Understand from Build? | [Learning path](learning-path.md) and its canonical route data | Refer to the route when interpreting coverage; do not restate its stages or Build milestones |
| What computation does the model perform, and how do prediction, scoring, evaluation and training relate? | [Canonical computational spine](canonical-computational-spine.md) and `data/computational-graph.yml` | Check that the curriculum covers the shared mechanism and its typed branches |
| Which page owns each explanation, and what may companion pages repeat? | [Content-section mapping](content-section-mapping.md) | Identify topic gaps without maintaining a parallel page-by-page ownership table |
| What page roles, learner experience, scientific explanation and source-synthesis criteria apply? | [Reader experience and editorial method](reader-experience-and-editorial-method.md) | Apply its criteria when judging whether coverage is adequate |
| Which general foundations belong in the private knowledge base versus the public LLM application book? | [Editorial boundary audit](editorial-boundary-audit.md) | Preserve the public coverage required for a self-contained LLM-specific explanation |
| How should changes be coordinated safely across Wiki Knowledge and LLM Lab? | [Safe Wiki–LLM Lab coordination plan](safe-wiki-llm-lab-coordination-plan.md) | Link to the procedure; do not reproduce its phases, gates or preservation ledger |

A concept may legitimately appear in several learning destinations when it serves a distinct purpose. Coverage does not imply a new page, and a source-to-topic correspondence does not prescribe chapter order. Before proposing a new lesson, check the canonical page owner and current Issues; do not create a duplicate explanation or a documentation-side task list.

The former editorial-architecture, Wiki-boundary and coordination proposals are preserved in [the superseded proposal archive](archive/retired-designs/full-curriculum-plan-editorial-architecture-2026-10.md). Their durable decisions have been reconciled into the canonical owners above; their historical book outline and execution order are not current instructions.

ncepts; validate scientific correctness; inspect French/English parity and the rendered public site; then decide merge readiness. Green CI is necessary but is not scientific review. Do not start another broad rewrite until the current slice is closed.


## Historical Raschka coverage reconciliation (2026-10-29)

The detailed source-to-site traceability matrix, upstream bonus catalogue, dated chapter/appendix audit results, and historical audit-task crosswalk are preserved in [the archived 2026-10-29 coverage reconciliation](audits/raschka-coverage-reconciliation-2026-10-29.md). Treat its statuses and task references as historical evidence, not current state. The concise chapter-level coverage table above remains the active curriculum summary; GitHub Issues are the sole operational backlog.
## 9. Evidence-informed learning design and exercise delivery

The shared [reader-experience and editorial method, section 9](reader-experience-and-editorial-method.md#9-operationalize-learning-science-without-turning-lessons-into-templates) defines how learning-science evidence should inform lesson and exercise design. This curriculum plan owns the placement and dependency mapping of those activities; it does not duplicate the editorial contract.

### Adopted design principles

- Specify observable outcomes (recognize, explain, predict, calculate, implement/verify, diagnose, transfer/critique) rather than vague intentions such as “understand”.
- For new or demanding procedures, move from a worked example to completion, independent practice and—when justified—transfer.
- Use retrieval, explanatory feedback and delayed revisits where they serve the objective; do not prescribe one universal spacing schedule.
- Make mathematical understanding inspectable through representation, procedure, interpretation, assumptions, boundary cases and verification.
- Distinguish content review, exercise validation, immediate performance, retention, transfer and instructional effectiveness. Do not claim mastery from page completion or an immediate quiz score.
- Keep exercises concise and avoid applying every field mechanically to trivial recall checks.

### Current application: first foundational sequence

The first candidate for a complete formative sequence is the existing representation chain:

**text → tokenizer output → token IDs → embedding lookup → positional information → contextualized hidden states**

Its canonical content remains in the existing bilingual text/data, embedding-space, positional-encoding and tensor pages. Do not create duplicate concept pages or expand this first exercise sequence into attention/GPT implementation.

The exercise deliverable is tracked in [issue #220 — bilingual formative exercise sequence](https://github.com/JM-Brun/llm-lab/issues/220). A first design draft with six bilingual activities (pipeline reconstruction, hand-checkable lookup, batch/axis tracing, misconception diagnosis, scaffolded shape completion, and controlled prediction) is maintained in [formative-sequence-text-to-representations.md](formative-sequence-text-to-representations.md); it is an internal review artifact, not yet a learner-facing release. It is coordinated with:
- [#82 — foundational source/content review (closed)](https://github.com/JM-Brun/llm-lab/issues/82); [#320 — deferred canonical-page browser review](https://github.com/JM-Brun/llm-lab/issues/320);
- [#87 — three-depth curriculum and milestone map](https://github.com/JM-Brun/llm-lab/issues/87);
- [#130 — high-level learning-design architecture](https://github.com/JM-Brun/llm-lab/issues/130).

**Release dependency:** #220 must not be treated as ready for learner-facing release until the deferred canonical-page browser review #320 and the future learner-facing exercise-page review #329 (after integration) are completed, alongside the remaining editorial and independent-review criteria. Transfer assessment remains deferred until the first learning sequence is complete. The exercise-design work may be prepared without claiming learner mastery.

### Traceability requirements

For each substantial activity, keep a stable bilingual ID and map it to:
1. the canonical FR/EN lesson(s);
2. the relevant G0–G9 milestone in [the learning path](learning-path.md);
3. the observable outcome and prerequisite(s);
4. its worked solution, misconception feedback and assessment criteria;
5. the evidence state: authored, mathematically reviewed, executable checks passed (if applicable), rendered/browser reviewed, and—only if actually studied—learner retention/transfer evidence.

Do not collapse these evidence states into a single “complete” flag. A correct solution is not automatically a proof; a passing test is not evidence of durable learning; a rendered page is not evidence of learner mastery.

### Change history

- 2026-11-02: the shared editorial method was extended and merged in [PR #219](https://github.com/JM-Brun/llm-lab/pull/219). This establishes the design criteria; it does not mean the exercise sequence has been authored or evaluated.
