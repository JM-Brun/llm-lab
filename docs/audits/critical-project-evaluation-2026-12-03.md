# Critical project evaluation — 2026-12-03

**Status:** diagnostic and strategic recommendations; not a new backlog.  
**Scope:** project purpose, learning architecture, computational model, implementation maturity, experimental evidence, pedagogy, bilingual delivery and maintainability.  
**Coordination owner:** [#130 — high-level learning-design audit](https://github.com/JM-Brun/llm-lab/issues/130).  
**Current work and priorities:** GitHub Issues and Pull Requests remain authoritative; this document does not supersede them.

## Executive assessment

LLM Lab has a strong and distinctive objective: provide a bilingual, inspectable learning journey from the first token to understanding, reconstructing, experimenting with and explaining a small language model. Its strongest assets are the scientific orientation, the separation of conceptual and implementation paths, the use of small executable NumPy models, the bilingual content base, and an unusually explicit information architecture.

The principal weakness is not a lack of architecture. It is an **uneven balance between the maturity of the project's knowledge/metadata architecture and the completeness of the learner's end-to-end computational experience**. The project already describes many relationships and learning routes precisely, but the central practical promise—constructing and training a small GPT from randomly initialized parameters, then evaluating and using that checkpoint—still has material implementation and evidence gaps.

The next strategic milestone should therefore be a **reproducible, educational-scale training experience**, once the existing prerequisite gate is cleared. This is a strategic direction, not permission to bypass the current gate or to reprioritize issue #656 unilaterally.

Overall judgement:

- **Scientific and conceptual foundations:** strong.
- **Information architecture:** strong and unusually explicit; the risk is growing coordination cost.
- **Pedagogical coherence:** promising, but the transitions and learner evidence need more attention than further structural modelling.
- **Implementation:** credible foundations and tested inference components; the complete from-scratch training lifecycle is not yet demonstrated.
- **Experimental evidence:** useful bounded examples exist, but evidence about a trained model's behaviour and quality is still limited.
- **Bilingual delivery:** a substantial foundation exists; scientific and pedagogical equivalence still needs deliberate review.
- **Maintainability:** sound separation of responsibilities, with a risk of spending too much effort maintaining maps, inventories and automation relative to the learning value they deliver.

This is a qualitative assessment based on the source files and issue state listed below. It is not a quantitative benchmark or a page-by-page approval.

## 1. What the project is trying to teach

The defining learning outcome is broader than “understand Transformers” or “follow a GPT implementation”. A learner should be able to trace the whole mechanism:

1. Start with text and understand how it becomes tokens and token IDs.
2. Reconstruct how input representations are formed and transformed by a decoder-only model.
3. Explain how a forward pass produces logits and a conditional distribution over the next token.
4. Distinguish generation, observed-target scoring, evaluation and parameter learning.
5. Reconstruct the objective, gradients, optimizer updates and training loop.
6. Run controlled experiments, interpret results and explain limitations.

The project's existing distinction between **Theory / Understand** and **Build** is correct and should be preserved. They are complementary paths with different orders and completion evidence, not one course split into theory chapters and coding exercises. Practice supports either path; Deepen remains optional; Stories provide independent narrative entry points.

The key quality test is not whether every concept has a page. It is whether a learner can move between explanation, mathematics, implementation, tests and experiments without unexplained jumps—and can tell what has actually been implemented or demonstrated.

## 2. Strengths to preserve

### 2.1 A coherent scientific centre

The project is organised around next-token prediction rather than a loose catalogue of fashionable LLM topics. The canonical computational spine correctly treats

\[
p_\theta(x_t\mid x_{<t}) = \operatorname{softmax}(f_\theta(x_{<t}))
\]

as the shared prediction mechanism, with distinct operational branches:

- generation selects a token and feeds it back into the context;
- observed-target scoring measures the probability assigned to a supplied target;
- evaluation applies scoring to held-out data and reports metrics without updating parameters;
- training aggregates a loss, differentiates it and updates parameters.

This avoids the common conceptual error of presenting likelihood, loss or gradients as steps in ordinary generation. It also avoids pretending that inference and training are unrelated prediction mechanisms.

**Status correction:** this architecture is not a new task. Issues [#575](https://github.com/JM-Brun/llm-lab/issues/575) and [#584](https://github.com/JM-Brun/llm-lab/issues/584) are closed; the canonical computational spine, graph, route and core reader-facing integration already exist. The remaining manual accessibility evidence is owned by [#1901](https://github.com/JM-Brun/llm-lab/issues/1901); concept-graph interaction remains with [#416](https://github.com/JM-Brun/llm-lab/issues/416). Do not reopen completed parent work or create a replacement graph.

### 2.2 Separation of information types

The project has explicit owners for concepts, computational operations, curriculum stages, Build dependencies, page navigation, resources and source provenance. This is a sound design choice: a computational dependency is not a pedagogical prerequisite; a page link is not evidence; a concept relation is not an executable operation.

Preserve the established ownership rule:

- workflows define procedures;
- skills distribute and coordinate responsibilities;
- registries define canonical data;
- validators enforce invariants.

Do not collapse these responsibilities into a universal registry, a universal graph, or one automation per concept.

### 2.3 Inspectable implementation and numerical discipline

A small NumPy implementation is appropriate for exposing tensor shapes, operations and causal behaviour. The project also benefits from explicit tests, deterministic configurations, numerical checks and parity work against an independent GPT-2 reference. These are stronger educational assets than opaque demonstrations that merely produce fluent-looking text.

The existing distinction between a randomly initialized model and a language-capable trained model is essential and must remain visible.

## 3. Main weaknesses and risks

### 3.1 The end-to-end Build promise is not yet fulfilled

The current project status distinguishes implemented components from planned capabilities. Inference components and decoding are implemented and tested; the current demonstration uses seeded random weights and demonstrates mechanics, not useful language generation. Data-window helpers and loss/gradient helpers exist, but the complete corpus/tokenizer pipeline, backward propagation through the GPT, optimizer, training loop, checkpoint lifecycle and held-out model evaluation are not yet established as one reproducible end-to-end path.

This is the most consequential capability gap because it interrupts the central learning narrative: **how do parameters learn from examples, and how can we verify that learning changed the model?**

Issue [#656](https://github.com/JM-Brun/llm-lab/issues/656) already owns the G8 training-loop work. It is P2 and explicitly gated by a prerequisite review. Keep that gate. Do not start the implementation, change its priority or create a parallel training issue merely because this audit identifies training as the major strategic gap. The maintained corpus/tokenizer pipeline gap remains with [#78](https://github.com/JM-Brun/llm-lab/issues/78). Issue [#58](https://github.com/JM-Brun/llm-lab/issues/58) is closed and remains a completed lesson reference, not an active owner.

### 3.2 A graph can establish structure, not understanding

The computational graph, concept registry, route and Build crosswalk are useful project models. Their existence does not establish that a novice can understand the transitions they represent. Automated consistency, tests and successful rendering answer different questions from conceptual clarity, visual usability and learner transfer.

The project already states this distinction in its quality gates. The operational risk is allowing another round of metadata reconciliation or visualisation work to displace direct review of difficult explanations and transitions.

Use the graph to locate and cross-check content; do not make the graph itself the learner's objective. Learner-facing diagrams should be smaller projections designed around a specific question, not literal dumps of internal registries.

### 3.3 The pedagogy needs evidence at transitions

The highest-risk transitions are not necessarily individual pages. They are conceptual bridges:

- text and token IDs → input representations;
- initial embeddings → contextualized hidden states;
- Q/K/V and attention → contextual representations;
- final hidden states → logits and a probability distribution;
- a predictive distribution → generation versus observed-target scoring;
- scoring and cross-entropy → gradients;
- gradients → optimizer updates and a trained checkpoint;
- training metrics → held-out evaluation and limitations.

A technically correct page may still leave a learner unable to reconstruct the next step. The existing independent learner pilot [#447](https://github.com/JM-Brun/llm-lab/issues/447) is the appropriate evidence path; it is currently gated by the manual accessibility review in [#1901](https://github.com/JM-Brun/llm-lab/issues/1901). Do not claim learner validation until an actual session and observations are recorded. One participant would provide formative evidence, not proof of general effectiveness.

### 3.4 Source accumulation can become a substitute for synthesis

External resources are valuable when they contribute something identifiable: a better derivation, a missing assumption, an alternative implementation, a counterexample, a reproducible experiment or a documented disagreement. Adding sources without an explicit contribution increases maintenance and citation work while making the learning path harder to navigate.

Prefer synthesis over accumulation. For each new source, state what it changes in the learner's understanding and where that contribution belongs. Reuse canonical pages and existing source/provenance owners.

### 3.5 Bilingual parity is more than translated text

The project has a bilingual foundation and shared data models. That does not automatically guarantee equivalent scientific meaning, examples, assumptions, diagrams, exercises or destinations. Review equivalence at the level of learning outcomes and claims, not only page existence or string coverage.

### 3.6 Architecture and process may become too expensive

The architecture is sophisticated enough that adding more registries, graph projections, dashboards, validators or workflows has a real opportunity cost. A new mechanism should be justified by a concrete failure of an existing owner or contract, not by a desire for a more complete model.

Keep the public repository autonomous and independently buildable. Prefer focused local checks and targeted CI; avoid redundant workflows and broad refactors that do not improve the learner experience.

## 4. Maturity assessment

| Dimension | Assessment | Evidence and limitation |
|---|---|---|
| Scientific framing | Strong | Shared conditional-prediction model and explicit separation of generation, scoring, evaluation and training |
| Conceptual architecture | Strong | Canonical concept and computational models exist; issue #575 is closed |
| Theory / Build separation | Strong design | Distinct paths and completion evidence are documented; actual end-to-end Build remains incomplete |
| Inference implementation | Substantial | NumPy model, decoding and tests; random-weight generation demonstrates mechanics, not language quality |
| Training implementation | Incomplete | G8 backward pass, optimizer, full loop and checkpoint lifecycle remain the major gap |
| Evaluation and experiments | Partial | Bounded synthetic experiment exists; trained-model held-out evaluation is not yet demonstrated |
| Pedagogy and transitions | Promising, insufficiently evidenced | Strong content architecture; independent learner evidence remains pending |
| Bilingual delivery | Established foundation | Shared route and bilingual pages; equivalence still requires content-level review |
| Maintainability | Good foundations, rising cost | Clear ownership boundaries; risk of over-investing in metadata and coordination machinery |

These are qualitative judgements, not scores. “Strong architecture” must not be interpreted as “complete learning experience”.

## 5. Recommended direction and backlog alignment

## 5.1 Backlog integration — verified snapshot (2026-12-03)

This section translates the diagnosis into the existing backlog after a live check of open issues and pull requests. It is a routing and dependency map, not a second checklist. The latest issue state remains authoritative; re-check before execution.

### Current priority reality

The live open-P1 filter returns exactly four issues: **#130, #220, #1211 and #78**. They are not four parallel workstreams and their labels do not imply that every dependency is cleared.

| Existing owner | Current priority/state | Audit recommendation and boundary |
|---|---|---|
| [#130 — learning-design coordination](https://github.com/JM-Brun/llm-lab/issues/130) | P1, open | Sole cross-cutting arbitration point. Owns coherence, sequencing and dependency decisions; must not absorb specialist checklists. |
| [#78 — concept-to-code / Build path](https://github.com/JM-Brun/llm-lab/issues/78) | P1, open; implementation gate remains | Owns G0–G9 sequencing and the unresolved G1/G8/G9 path. Planning and source review may continue; implementation is not authorized until the private prerequisite review is explicitly cleared. |
| [#1211 — source provenance and canonical graph reconciliation](https://github.com/JM-Brun/llm-lab/issues/1211) | P1, open | Owns source provenance, locator semantics and source-graph reconciliation. The audit's warning about source accumulation belongs here and in the existing source-curation owner [#86](https://github.com/JM-Brun/llm-lab/issues/86), not in a new source-audit issue. |
| [#220 — bilingual formative exercise sequence](https://github.com/JM-Brun/llm-lab/issues/220) | P1, open | Owns the formative exercise sequence and its technical/content checks. Owner review remains explicit; do not create another learner-review or answer-key issue. |
| [#1554 — canonical registry/contract reconciliation](https://github.com/JM-Brun/llm-lab/issues/1554) | P2, open | Remains a bounded architecture coordination checkpoint. Use it only for concrete ownership/maturity discrepancies; no new graph, registry or broad refactor. |
| [#656 — G8 pretraining implementation](https://github.com/JM-Brun/llm-lab/issues/656) | P2, open; explicitly gated | Owns backward, optimizer, reproducible loop, validation and checkpoint. Keep the existing prerequisite gate; do not promote to an executable P1 or start implementation prematurely. |
| [#447 — independent text-to-attention pilot](https://github.com/JM-Brun/llm-lab/issues/447) | P2, open; gated by #1901 | Owns the existing formative pilot. It is not a general project-wide learner study and does not block unrelated implementation. |
| [#1901 — manual accessibility evidence](https://github.com/JM-Brun/llm-lab/issues/1901) | P2, open; deferred human task | Owns the remaining manual keyboard/touch/screen-reader evidence for Q/K/V and the computational spine. It is not a request for another automated test suite. |
| [#1902 — learner review of the overview](https://github.com/JM-Brun/llm-lab/issues/1902) | P2, open; deferred human task | Separate scope from #447; do not merge the two learner protocols or claim either has run. |
| [#1925 — separation of executable work and deferred human validation](https://github.com/JM-Brun/llm-lab/issues/1925) | P2, open | Governs the distinction between implementation-ready work and human-only evidence. Reuse its classifications; do not create another validation queue. |
| [#1994 — documentation rationalization](https://github.com/JM-Brun/llm-lab/issues/1994) | P2, open | Owns cross-document rationalization. This audit remains a dated strategic diagnostic linked to #130, not a new document inventory or a task list for #1994. |

### Dependencies that materially affect sequencing

1. **G8 implementation:** #78 → private prerequisite-knowledge review → #656 implementation. The review is a hard gate. The audit does not establish that it has been cleared.
2. **Data path:** #58 is closed and remains the completed tokenized-corpus → training-examples lesson reference. #78 still records the maintained end-to-end tokenizer/corpus pipeline gap (G1). #656 explicitly consumes supplied/synthetic token-ID streams and does not own that pipeline. Keep these scopes separate.
3. **Learner pilot:** #1901 manual accessibility review → #447 text-to-attention pilot. The pilot remains deferred until the manual review is complete. #1902 is a separate overview review. Neither human task blocks unrelated code/content work.
4. **Canonical computational spine:** #575 and #584 are closed. Do not reopen them for work already integrated. Route residual manual accessibility to #1901 and concept-graph touch interaction to #416.
5. **Architecture contracts:** #130 coordinates the learning-design implications; #1554 reconciles canonical owners and maturity; #512/#1233/#416 retain their specialist interoperability, cross-graph and relation semantics. No new universal model is justified.
6. **Sources:** #1211 owns provenance and graph reconciliation; #86 remains the resource-curation ledger. New sources must demonstrate a distinct pedagogical or scientific contribution before being ingested or promoted.

### Duplicate and overlap decisions

- **No new issue for the audit plan:** #130 already explicitly owns the evidence-backed cross-issue learning-design coordination.
- **No new training issue:** #656 already specifies the G8 implementation and acceptance evidence; #78 owns the Build sequence and gate.
- **No new corpus-training issue:** #58 is closed; G1 pipeline work remains visible in #78, while #656 excludes corpus/tokenizer implementation.
- **No new learner-validation umbrella:** #447, #1901, #1902 and #1925 already separate learner comprehension, manual accessibility and coordination.
- **No new architecture or graph issue:** #575/#584 are closed; #1554, #512, #1233 and #416 own the remaining bounded architecture contracts.
- **No new source-ingestion/audit issue:** use #1211 and #86.
- **No new documentation-rationalization issue:** #1994 is the sole cross-document owner.

### Acceptance criteria for integrating the audit

The audit is considered integrated into backlog governance when:

- [x] #130 links this diagnostic and uses it as a decision reference without copying specialist acceptance criteria.
- [x] Every actionable recommendation is routed to one existing owner, or explicitly marked as a strategic direction with a gate and no implementation issue yet.
- [x] Closed issues (#58, #575, #584) are treated as completed references, not active tasks.
- [x] The #78 → prerequisite review → #656 dependency is preserved and visible.
- [x] Human-only validation (#1901, #447, #1902) remains separate from automated/source work and does not block unrelated tasks.
- [x] No duplicate issue, graph, registry, workflow or parallel backlog is created.
- [x] Any future priority change is justified by dependency clearance and evidence, not by the audit's strategic emphasis alone.


The recommendations below deliberately reuse existing issue owners. They do not create a second backlog and do not silently change current GitHub priorities.

### A. Protect and finish the active learning-design coordination

**Owner: [#130](https://github.com/JM-Brun/llm-lab/issues/130) (P1).**

Use #130 to keep the cross-cutting learning design coherent and to route work to specialist issues. It should not absorb their checklists or become an umbrella for implementation. Reconcile recommendations against the current site and issue state; close only the coordination gaps that have evidence and an owner.

### B. Complete the canonical-contract reconciliation without expanding the architecture

**Owner: [#1554](https://github.com/JM-Brun/llm-lab/issues/1554) (P2).**

Finish the bounded inventory of canonical registries, contracts, maturity and projections. Reuse existing specialists such as #78, #512, #1233 and #416, plus the Practice/Review/calendar owners. Issue #584 is closed; do not treat it as an active owner. Do not create a universal graph, duplicate inventories or new registry families. The goal is to make ownership and maturity unambiguous, not to model every possible relationship.

### C. Make the from-scratch training path the next major capability milestone

**Owner: [#656](https://github.com/JM-Brun/llm-lab/issues/656) (G8, P2, gated).**

When—and only when—the documented prerequisite gate is cleared, implement and validate the backward pass, optimizer, reproducible training loop, train/validation reporting and checkpoint reload. Retain the issue's finite-difference gradient checks and explicit scope limits. Link the resulting implementation to existing bilingual lessons; do not duplicate the conceptual explanations.

The acceptance evidence should demonstrate a real parameter update and a reproducible difference between the initialized and trained checkpoint. A falling training loss alone is insufficient: include held-out evaluation and discuss overfitting and the limits of the small corpus/model.

### D. Keep corpus and Build sequencing with their current owners

**Owners: [#78](https://github.com/JM-Brun/llm-lab/issues/78) and its linked specialist issues.** The tokenized-corpus to training-examples lesson issue [#58](https://github.com/JM-Brun/llm-lab/issues/58) is closed and remains a completed content reference, not an active task.

Make the data/tokenizer path executable and explicit, but keep corpus preparation separate from the inference critical path. Ensure the Build route exposes prerequisites, code checkpoints, tests, expected outputs and limitations. Do not infer implementation completion from the presence of a conceptual lesson or a graph node.

### E. Validate the reader experience at high-risk transitions

**Owners: [#1901](https://github.com/JM-Brun/llm-lab/issues/1901), [#447](https://github.com/JM-Brun/llm-lab/issues/447), [#1902](https://github.com/JM-Brun/llm-lab/issues/1902), plus existing page-specific issues.** Issue #584 is closed; the remaining manual accessibility and learner-review work has these explicit owners.

Finish the accessibility gate before the independent learner session where required. Then run the existing pilot rather than inventing a second protocol. Record observations, language, viewport and limitations without identifying the participant. Use the results to repair concrete transitions and link those repairs to their canonical issues.

### F. Treat source and bilingual reviews as quality controls, not expansion targets

**Owners:** [#86](https://github.com/JM-Brun/llm-lab/issues/86) for cross-concept resource curation, [#1211](https://github.com/JM-Brun/llm-lab/issues/1211) for source provenance and source-to-claim/page reconciliation, and [#1732](https://github.com/JM-Brun/llm-lab/issues/1732) when Foundations content is in scope. The page-value audit [#1739](https://github.com/JM-Brun/llm-lab/issues/1739) and source-diversity method audit [#1741](https://github.com/JM-Brun/llm-lab/issues/1741) are closed completed references, not active owners.

Prioritise source complementarity, scientific claims, explicit assumptions and equivalent FR/EN learning outcomes. Do not expand the bibliography or add pages unless the audit demonstrates a concrete missing contribution.

## 6. What not to do next

- Do not reopen #575 or rebuild the canonical computational spine; its core architecture is already integrated.
- Do not create another graph, ontology, universal registry, route or parallel backlog.
- Do not start G8 implementation before the prerequisite gate in #656 is cleared.
- Do not describe random-weight generation as a trained language model.
- Do not claim evaluation quality from synthetic decoding experiments or from a successful software test suite.
- Do not infer learner mastery from CI, page publication, issue closure or automated accessibility checks.
- Do not launch a broad page rewrite or a new source-ingestion campaign before checking existing canonical owners and current work.
- Do not add fine-tuning, quantization, inference optimisation or other advanced branches to the core path before the from-scratch training and evaluation path is demonstrably complete.

## 7. Definition of meaningful progress

The project is materially closer to its goal when a learner can:

1. Explain the shared conditional-prediction computation and distinguish its operational uses.
2. Trace the computation from text input through token IDs, representations, Transformer blocks, logits and probabilities.
3. Reconstruct the objective and explain how gradients and an optimizer change parameters.
4. Run a small, reproducible training experiment from random initialization.
5. Reload the resulting checkpoint, generate text and compare initialized versus trained behaviour.
6. Evaluate on held-out examples, identify limitations and avoid overclaiming from a small experiment.
7. Navigate between the French and English explanations, code, tests and experiments without losing scientific meaning.

This is the project's central educational promise. New architecture and content should be judged by whether they make this experience more understandable, reproducible and explainable.

## 8. Evidence base and limits of this review

This review used the repository's README, [project status](../project-status.md), [project overview](../project-overview.md), [learning path](../learning-path.md), [roadmap](../roadmap.md), [canonical computational spine](../canonical-computational-spine.md), [computational-spine integration hand-off](../computational-spine-integration-plan.md), [architecture implementation hand-off](../llm-lab-architecture-implementation-backlog.md), the computational graph, and live issue checks for #130, #78, #1211, #220, #1554, #656, #58, #575, #584, #86, #416, #447, #512, #1233, #1732, #1739, #1741, #1901, #1902, #1925 and #1994.

It is a strategic and architectural review, not a line-by-line audit of every lesson, Python module, source citation, generated page, accessibility state or experiment. The project owner's explicit page approval remains separate. No claim is made here that every page has been read, every test rerun, every learner transition observed or every upstream Raschka topic fully implemented.

**Review date:** 2026-12-03.
