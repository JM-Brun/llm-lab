# Learning path

> **Decision (2026-11-09): LLM Lab has two distinct learning paths.** The **Theory / Understand path** teaches how LLMs work, in a coherent conceptual and scientific progression. The **Build path** teaches how to implement, train, validate and use a small GPT from scratch, in an implementation dependency order. They share canonical concepts, sources and code references, but neither is a required continuation of the other. A theory lesson is not an implementation checkpoint; a Build milestone does not require the learner to complete the corresponding theory route first. Links between them are contextual cross-references, not prerequisite edges.
>
> **Understand** and **Build** are the two primary pathways. **Foundations** is a first-class destination for reusable general mathematics, not a third mandatory path or prerequisite. **Deepen** contains optional advanced theory or technical detail; **Practice & experiment** contains activities that reinforce or test either pathway. These destinations are complementary and do not form one linear curriculum. The page-level roles and evidence crosswalk remain in [content-section-mapping.md](content-section-mapping.md).

This plan defines two paths with different completion evidence, not one sequence of paired theory-and-code modules. A Theory lesson is complete when its explanation, assumptions, examples, sources and conceptual checks are sound; a Build milestone is complete when its implementation, tests, expected outputs and limitations are evidenced. Neither path claims learner mastery merely because its materials exist. See [project status](project-status.md) for the current inventory and the [roadmap](roadmap.md) for priorities and acceptance criteria.

## Reader-facing Understand route: current structure

The bilingual Understand sidebar exposes the twenty-one route destinations (20 canonical lessons plus the `language-representation` bridge) as one flat sequence, with the nine conceptual stages retained as orientation labels rather than nested navigation levels. The peer Review sidebar is also flat and follows the same lesson order (PR [#1549](https://github.com/JM-Brun/llm-lab/pull/1549)). This is a navigation projection, not a change to the curriculum's conceptual dependencies or to the separate Build path.

The structural refactor and Review-route implementation are integrated. The source-level audit now covers all 21 bilingual page pairs; it does not imply that every page needs rewriting or that every rendered/manual check is complete. The active page-by-page follow-through is coordinated by [#2145](https://github.com/JM-Brun/llm-lab/issues/2145), while the four-page text-to-representations continuity check belongs to [#2127](https://github.com/JM-Brun/llm-lab/issues/2127). The route-wide published visual review and MathJax 4 investigation remain open in [#1729](https://github.com/JM-Brun/llm-lab/issues/1729), reopened because its last recorded evidence still showed those checks outstanding. The separate owner-led sign-off, manual accessibility and timing observations are explicitly deferred in [#1905](https://github.com/JM-Brun/llm-lab/issues/1905), [#1901](https://github.com/JM-Brun/llm-lab/issues/1901) and [#1914](https://github.com/JM-Brun/llm-lab/issues/1914); they are not prerequisites for unrelated technical corrections. No external learner-outcome study is planned (#447, #1902 closed as not planned).

Page hierarchy must express genuine containment/decomposition, not computational or reading order; `suggested_route` and the canonical route carry those other meanings. See the [linear route refactor analysis](linear-understand-route-refactor.md) for the migration boundaries, preservation rules and acceptance criteria, and the [current route follow-through entry point](curriculum-main-route-remaining-work.md) for ownership boundaries.

## Reader-facing short overview

For a concise, learner-facing explanation of the Understand route and its navigation, see the [simplified path overview and audit](understand-path-overview.md). This is an orientation layer only; the nine-stage route below remains canonical in `data/guided-route.yml`.

## Theory / Understand guided route — machine-readable map source

The nine-stage **Theory / Understand route** displayed above the exploratory graphs on the bilingual learning-map pages is maintained in [`data/guided-route.yml`](../data/guided-route.yml), a versioned bilingual YAML registry. It is not the Build route. This file is the **single machine-readable source** for stage IDs, titles, objectives, core page links and optional resources. A resource's optional role in a stage is distinct from its destination: it can be an Understand page or a Deepen page. The YAML `stages` sequence contains nine pedagogical stage records followed by three explicit transition records (`from` / `to`) linking prediction to generation, prediction to observed-target scoring, and scoring to training. Those three records describe relations between stages; they are **not additional pedagogical stages**. Separately, the `boundaries` section contains 11 cross-stage distinctions linked to existing Practice exercise anchors. The present document remains the narrative curriculum and explains the conceptual order; do not duplicate the stage registry here or in JavaScript.

The generator resolves every core and optional page ID against published page metadata and fails on missing or unpublished destinations. The route is conceptual, not a strict prerequisite DAG: pages within a stage are complementary resources, not mandatory sequential gates. See the [2026-11-06 reconciliation audit](audits/learning-route-reconciliation-2026-11-05.md) for the crosswalk between curriculum, guided route, Quarto navigation, page graph and concept/resource graph.

The reader-facing Review route and the resource-map taxonomy are separate completion tasks. The controlled `review` destination is now integrated: [PR #2195](https://github.com/JM-Brun/llm-lab/pull/2195) migrated the hub and the 25 bilingual revision-resource pairs, updated the schema and validator, and regenerated the projections. The distinction between Review aids and Practice exercises is therefore represented in the current page-level map metadata; do not repeat this migration. The remaining task is to verify the published Review experience, including its labels and destinations, under [#2188](https://github.com/JM-Brun/llm-lab/issues/2188). The ordered closure path and evidence boundaries are maintained in [curriculum-main-route-remaining-work.md](curriculum-main-route-remaining-work.md).

The bilingual Review route ([FR](../site/fr/review-path.qmd), [EN](../site/en/review-path.qmd)) has its stage-grouped projection and structural contract implemented: it preserves the canonical stage and lesson order and links each core lesson to its primary synthesis destination. This is a **peer revision route**, not a separate curriculum and not a mandatory prerequisite. Its implementation scope is closed in [#1541](https://github.com/JM-Brun/llm-lab/issues/1541), but that closure does not certify the reader-facing Review experience as complete. The visual-recall inventory and lesson-support assessments are already complete in the canonical contracts; the remaining published FR/EN Review-route rendering and keyboard-interaction checks are tracked in [#2188](https://github.com/JM-Brun/llm-lab/issues/2188). Reuse the three-card inventory, 62 authored `integrated_sufficient` assessments and 50 typed page-aid links across 40 pages; do not rebuild them or present them as learner-outcome evidence. The stage’s `overview` in `guided-route.yml` pairs each question and result with a shared TeX signature and a localized statement of its main property or assumption.

The 11 `boundaries` entries in the same registry connect distinctions taught across stages to existing Practice exercises. They reference the core explanation pages, concept IDs and shared exercise anchors with localized labels; the Review plan can surface the same exercise from each associated stage. These are transfer links, not extra lessons or Review stops. Practice remains the place for calculations, multi-step application, code and experiments; Review remains the place for concise synthesis and retrieval. Add a boundary only when an existing exercise asks the learner to apply a specific cross-stage distinction to a concrete case.

The practical GPT construction route remains the separate [Build path](../site/fr/build-path.qmd) / [EN](../site/en/build-path.qmd). In particular, G1b corpus preparation and G2 training-example construction form a branch for training, not a prerequisite for understanding or demonstrating inference.

The [Understand route follow-up](understand-path-overview.md#understand-route-follow-up) records the remaining rendered and learner checks and the evidence for deciding which parts to revise.

The [comparative audit](source-reviews/learning-path-comparison-2026-11-05.md#november-21-update-the-nine-stage-understand-route) maps the current stage and lesson contracts to six external resources and records which transitions warrant learner checks.

### Conceptual view of the current route

Each stage's `conceptual_focus` names the concepts a visit mobilizes, the objects it studies and one short bilingual learning outcome. It is keyed by the lesson's bilingual page-map topic. The stage's `pages` lists supply the study order. A `concept:<id>` reference resolves to [the concept registry](../data/concepts.yml). A `node:<id>` reference resolves to an existing object or operation in [the computational graph](../data/computational-graph.yml). The generator checks that studied objects list the lesson as a resource. Mobilized concepts describe what the lesson draws on.

`compact_title` supplies the stage labels in the global skeleton. After the early glimpse of the loop, the four computation stages unpack the shared prediction. The context passes through tokenization, input representation, Transformer blocks and projection to next-token logits. Softmax gives the base distribution. The positional mechanism can act inside the blocks, as with RoPE. Entropy measures uncertainty in the resulting distribution. The panorama previews two steps of the generation loop. The generation lesson returns to the same mechanism to explain the first token and subsequent decode steps.

The last line links four sibling uses of the shared predictor. Each stage's `prediction_use` gives the context, parameter behavior and action in the comparison. Generation feeds a chosen token back into the context. Context design changes what is supplied at inference. Scoring reads a target probability for a given prefix. Training adjusts parameters using losses on observed examples. The map and each core lesson display the same visit details, with an arrow from ideas used to objects studied and a short outcome. Each core lesson links to the primary revision sheet resolved from its `lesson_contracts` entry. The [learning plan](../site/en/review-path.qmd) gives the detailed scope, prerequisites and review objectives.


Inside a head, Q and K produce scores, the causal mask restricts which positions enter normalization, and the resulting weights combine V. The learner studies the whole attention calculation before focusing on the causal constraint. The review sheets check distinct skills: predicting the effect of changing V, computing a head’s output, and comparing a causal mask with zeroing a weight after normalization. The [causal masking review](../site/en/revision-causal-masking.qmd#revision-check) tests this distinction.

Within a generation, a selected token feeds back into the current prefix. The application decides which history and examples enter another call. The [two-call exercise](../site/en/exercises/context-engineering.qmd#ex-context-between-calls), linked from both stages, asks learners to trace the generated token, the supplied example, and the fixed parameters.

The probability lesson supplies the distribution for both entropy and scoring. The scoring lessons work with two different units: likelihood combines probabilities across an observed sequence, while cross-entropy gives a penalty at one position. For a one-hot target, that penalty is the per-token NLL used by the loss lesson to build a scalar from valid positions. Both scoring lessons can start from the probability lesson. The entropy review covers only the predictive distribution and token surprisal; the broader entropy synthesis connects the downstream uses.

## Path A — Theory / Understand: the conceptual order

The learner-facing course and the implementation dependency graph answer different questions. **The conceptual course starts with what a model does; the build route follows the dependencies needed to construct one.** Do not force these into one identical chapter order.

1. **Orient and preview inference:** what the broad term LLM covers, where GPT fits, and how architecture differs from objective and task. Follow the first two generation steps in the panorama at fixed parameters before unpacking their mechanisms.
2. **Unpack the input:** raw text, tokenization, vocabulary, token IDs and the prompt/context supplied at inference. Unicode/UTF-8 representation and normalization are optional technical depth, not a prerequisite in the core route.
3. **Understand representations:** embeddings, positional information and the distinction between initial and contextualized hidden states.
4. **Understand Transformer computation:** Transformer blocks, Q/K/V projections, attention, causal masking, MLP, residual connections and normalization.
5. **Understand prediction:** final hidden states, vocabulary logits and the conditional next-token probability distribution.
6. **Understand inference and generation:** prefill, iterative decoding, token selection, stopping and the autoregressive feedback loop. The generation lesson develops the loop previewed in the panorama.
7. **Understand context use and adaptation:** distinguish information encoded in parameters (pretraining and fine-tuning) from information retrieved or supplied at inference (RAG and context), then explain how a system selects, structures, retrieves, updates and secures the information supplied to the model. The canonical lessons are [in-context learning](../site/en/in-context-learning.qmd) and [context engineering](../site/en/context-engineering.qmd); the optional [RAG, memory and context-transmission deep dive](../site/en/rag-memory-boundaries.qmd) traces external information from storage to possible model use, while the sibling [document-retrieval deep dive](../site/en/document-retrieval.qmd) covers retrieval methods and ranking. Both are optional resources of the same stage, with no order between them. RAG, memory and agent architectures are connected applications, not synonyms.
8. **Score observed targets:** target probabilities, sequence likelihood, log-likelihood, negative log-likelihood and cross-entropy; distinguish scoring/evaluation from generation and parameter updates.
9. **Explain learning:** the next-token objective, loss aggregation, gradients, backpropagation, optimization, pretraining and validation. Explain teacher forcing as the use of the observed prefix. The [training-loop lesson](../site/en/training-loop.qmd) owns the repeated step, the optimizer-versus-gradient distinction, train versus validation loss, overfitting and pretraining as the same loop at scale; AdamW internals, learning-rate schedules and gradient clipping stay in Deepen or Build. Do not turn corpus engineering or batch construction into prerequisites for this conceptual explanation.

### How to read the historical and evolution pages

The three pages have deliberately different jobs and are not three consecutive lessons:

- **LLM overview (Understand):** the first mental model of the model, its computation, and its uses. It introduces the key distinctions without attempting a complete history or a survey of every recent capability.
- **History of Transformers (Reference, optional):** explains the research problems and milestones that led to the Transformer and to reusable pretrained models. It provides historical context, not a prerequisite for the nine-stage route.
- **LLM evolution (Deepen, optional):** compares dimensions that developed in parallel after the Transformer became a foundation for modern LLMs: scale, ICL, post-training, modalities, inference-time compute, efficiency, and tool-using systems.

The conceptual relationship is not a rigid pipeline: pretraining creates reusable parameters; scaling studies how training resources affect outcomes; transfer describes reuse on downstream tasks; post-training changes parameters; ICL uses the current context without parameter updates; RAG retrieves external information and normally supplies it through context. These mechanisms can be combined. The detailed page ownership and non-duplication rule are maintained in [content-section-mapping.md](content-section-mapping.md).

**Optional extension — adaptation and use:** pretrained checkpoints, supervised fine-tuning, instruction tuning, advanced prompting patterns and retrieval-augmented generation. In-context learning and context engineering now belong to the core route; keep them distinct from parameter updates and from the application architectures that may use them. This extension is discoverable from the core route but is not an additional mandatory stage beyond the nine-stage guided route. The [post-training lesson](../site/en/post-training.qmd) is its entry page, attached as an optional page of the `training` stage; pretrained-checkpoint loading, classification fine-tuning and LoRA/quantization as implementation milestones (A1–A4) remain in the Build adaptation branch.

### Reader-facing sequence and operational branches

The generated conceptual view shows the complete current study sequence on the learning-map pages. Technical data flow remains documented in the computational graph. For example, a reader studies contextualized representations before opening the Transformer blocks that produce them.

The panorama introduces the autoregressive loop with fixed parameters before the learner studies each internal component. The generation lesson explains that loop after the probability lesson.

The Theory route explains why training uses observed targets, a loss and parameter updates. Operational corpus preparation and training-example construction belong exclusively to the separate Build path; they are not numbered stages or prerequisites in this conceptual route.

Evaluation is cross-cutting. Validation results may inform model, data, and decoding choices; the test set must remain held out until final assessment. The landing-page diagram links each available stage to its canonical lesson. A missing implementation milestone must remain visibly distinct from an available conceptual explanation.

## Theory-path page ownership: one canonical explanation, deliberate reminders

The sequence above is a **route through concepts**, not permission to explain the same mechanism in every chapter. Each concept has a canonical page; the panorama and system overviews provide orientation, while component lessons carry the substantive explanation. The Understand route contains only the minimum conceptual model needed to follow the system. Mathematical derivations, architectural variants, and implementation edge cases belong in Deepen, even when they could fit inside a collapsed callout. A later page may recall a prerequisite, but should not repeat its worked example or complete explanation unless it adds a distinct learning outcome.

- **LLM panorama:** terminology, model-family orientation, and the distinctions between architecture, weight learning, and use.
- **Generation:** the complete autoregressive inference loop and the basic decoding choices.
- **GPT/Transformer overview:** one forward pass through the network, with emphasis on Transformer blocks and the path to logits.
- **Text/data:** the short inference path from raw text to token IDs and initial embeddings; tokenizer algorithms and comparative examples belong to `tokenization-strategies`, while empirical design/evaluation belongs to its advanced page. Corpus curation is a separate Build-stage concern owned by `corpus-preparation`.
- **Component lessons:** embeddings, positional information, contextualized representations, attention mechanisms, logits, probabilities, likelihood, entropy, cross-entropy, loss, and gradients each have their own explanatory home.
- **Corpus preparation:** provenance, source eligibility, parsing, filtering, deduplication, evaluation splits and tokenizer fitting; this is a Build-stage concern, not a prerequisite for the inference path.
- **Training examples:** context windows, shifted targets, document boundaries, packing, and training masks belong to the training-data branch, not to the first explanation of inference input.

Use [the cross-page content ownership contract](content-section-mapping.md#9-cross-page-content-ownership-contract) to decide whether a repeated passage is a useful reminder, a system-level map, retrieval practice, or avoidable duplication. The contract also records where advanced depth and implementation evidence belong.

Evaluation is cross-cutting: introduce the idea of a held-out test early, then deepen metrics, baselines, uncertainty, leakage and error analysis when the learner has a concrete model or claim to assess.

A randomly initialized GPT can demonstrate the mechanics of inference before it is trained, but its output will generally be incoherent. This separates **how generation works** from **why learned parameters make generation useful**. Never imply that a useful language model can be obtained without training or loading pretrained weights.

## Reader-facing map: understand → guided build → deepen → practice

This crosswalk connects the public conceptual course to the guided build and optional deep dives. It is a **status-aware map**, not a claim that every lifecycle stage already has a complete lesson or implementation. The sidebar separates the conceptual course, the guided build entry point, optional deep dives, and practice. The existing `mathematical-foundations` page remains an optional **LLM-specific synthesis** in Deepen (Approfondir): it connects logits, probabilities, likelihood, loss and gradients, but it is not the general mathematical Foundations curriculum. The new Foundations destination is a separate first-class learning space for reusable mathematical foundations and their transfer to LLM mechanisms. Neither destination is a prerequisite for Understand or Build. The high-level navigation coordination [#130](https://github.com/JM-Brun/llm-lab/issues/130) is closed; current Understand page-audit follow-through is coordinated by [#2145](https://github.com/JM-Brun/llm-lab/issues/2145), with the targeted text-to-representations continuity review under [#2127](https://github.com/JM-Brun/llm-lab/issues/2127). The published curriculum ↔ map/menu destination crosswalk is tracked in reopened [#337](https://github.com/JM-Brun/llm-lab/issues/337); published Review-route checks are tracked separately in [#2188](https://github.com/JM-Brun/llm-lab/issues/2188). Manual menu/map accessibility remains with [#1928](https://github.com/JM-Brun/llm-lab/issues/1928). The three-depth curriculum map was consolidated by [#87](https://github.com/JM-Brun/llm-lab/issues/87) (closed, PR #336) and is maintained here and in [content-section-mapping.md](content-section-mapping.md).

| Lifecycle question | Panorama / current navigation | Guided-build milestone | Existing canonical pages (FR / EN) | Status and owner |
|---|---|---|---|---|
| **1. What is an LLM?** What problem does it solve, and how do model families and objectives differ? | Start with the bilingual [LLM panorama](../site/fr/llm-overview.qmd) / [EN](../site/en/llm-overview.qmd), then use the GPT/Transformer page for the selected decoder-only example. | G0 — understand what is being built and distinguish decoder-only GPT from other model families. | [Panorama LLM](../site/fr/llm-overview.qmd) / [LLM panorama](../site/en/llm-overview.qmd); [Vue d’ensemble Transformer](../site/fr/transformer.qmd) / [Transformer overview](../site/en/transformer.qmd); [Glossaire](../site/fr/glossary.qmd) / [Glossary](../site/en/glossary.qmd); optional deepening: [Lois d'échelle](../site/fr/scaling-laws.qmd) / [scaling laws](../site/en/scaling-laws.qmd). | **Published on `main`.** The bilingual panorama includes short checks on architecture versus objective and RAG versus fine-tuning. #108 is closed (PR #343). The remaining rendered crosswalk between panorama, resource map, menu and published destinations is tracked in reopened [#337](https://github.com/JM-Brun/llm-lab/issues/337); its route-membership and continuation evidence from #988 and map search/error/retry evidence from merged PR #2141 must be reused. Publication does not establish learner validation. |
| **2. How does text become model input?** How do text, tokens and IDs form the context supplied at inference? | Sidebar: **Understand → Comment le modèle calcule sa prédiction → Du texte aux identifiants** (FR) / **How the model computes a prediction → From text to token IDs** (EN). | G1 — tokenize text, understand vocabulary/token IDs and trace a prompt into the model's input context. Detailed segmentation algorithms are optional; training windows and shifted targets are a separate later branch (G2). | Core: [Texte et données](../site/fr/text-data.qmd) / [Text and data](../site/en/text-data.qmd). Optional detail: [Tokenisation](../site/fr/tokenization-strategies.qmd) / [Tokenization](../site/en/tokenization-strategies.qmd); [Unicode](../site/fr/unicode-text.qmd) / [Unicode](../site/en/unicode-text.qmd). | **Existing concept pages with embedded self-checks** for token-ID semantics and tokenizer-specific ID spaces; implementation/evidence partial. Source reviews [#82](https://github.com/JM-Brun/llm-lab/issues/82) and [#114](https://github.com/JM-Brun/llm-lab/issues/114) are closed; end-to-end corpus/tokenizer implementation remains a gap under [#78](https://github.com/JM-Brun/llm-lab/issues/78). The four-page browser review is complete under [#320](https://github.com/JM-Brun/llm-lab/issues/320): the final evidence includes 16 FR/EN desktop/mobile captures for text-data, embedding-space, positional-encoding and tensors. Reuse that evidence; do not treat #320 as open work. |
| **3. How are token IDs represented?** How do embeddings and positional information become contextualized hidden states? | Sidebar: **Understand → How the model computes a prediction → From IDs to representations** (EN) / **Comprendre → Comment le modèle calcule sa prédiction → Des identifiants aux représentations** (FR). | G3 — trace IDs to initial vectors and positional information; G4–G5 then contextualize them through attention and the assembled Transformer blocks. | [Des identifiants aux vecteurs](../site/fr/embedding-space.qmd) / [From token IDs to vectors](../site/en/embedding-space.qmd); [Position](../site/fr/positional-encoding.qmd) / [Position](../site/en/positional-encoding.qmd); [Représentations contextualisées](../site/fr/contextualized-representations.qmd) / [Contextualized representations](../site/en/contextualized-representations.qmd). Optional technical reference: [Tenseurs](../site/fr/tensors.qmd) / [Tensors](../site/en/tensors.qmd). | **Concept pages include an embedded transfer check** distinguishing identical initial lookup vectors from context-dependent hidden states, plus a caution against over-reading 2D projections. Implementation/evidence partial. Tensor theory is not a gate: Build introduces the required shapes and operations locally. Source-level content review [#82](https://github.com/JM-Brun/llm-lab/issues/82) is closed; the four-page browser review is complete under [#320](https://github.com/JM-Brun/llm-lab/issues/320), with final FR/EN desktop/mobile captures inspected. This does not substitute for the route-wide visual review under [#1729](https://github.com/JM-Brun/llm-lab/issues/1729). Page existence still does not establish browser validation or learner mastery. |
| **4. What computation transforms representations?** How does a Transformer mix information across positions and layers? | Sidebar: **Understand → How the model computes a prediction → Transforming representations** (EN) / **Comprendre → Comment le modèle calcule sa prédiction → Transformer les représentations** (FR). | G4 — understand and verify the attention sublayer; G5 — compose the complete Transformer block and assemble the GPT stack. | [Vue d’ensemble Transformer](../site/fr/transformer.qmd) / [Transformer overview](../site/en/transformer.qmd); [Q/K/V](../site/fr/queries-keys-values.qmd) / [Q/K/V](../site/en/queries-keys-values.qmd); [Attention](../site/fr/scaled-dot-product-attention.qmd) / [Attention](../site/en/scaled-dot-product-attention.qmd); [Masquage causal](../site/fr/causal-masking.qmd) / [Causal masking](../site/en/causal-masking.qmd). Optional mathematical deep dive: [Pourquoi mettre les scores d'attention à l'échelle ?](../site/fr/attention-score-scaling.qmd) / [Why scale attention scores?](../site/en/attention-score-scaling.qmd). | **Concept pages now include hand-checks** for Q/K/V aggregation and scaled attention, with the causal-masking hand-check on the masking page. Conceptual coverage remains partial; implementation gap. Concept-to-code sequencing: [#78](https://github.com/JM-Brun/llm-lab/issues/78); attention/masking work follows its own implementation dependencies under #78–#81; the source-content gate #82 is closed. |
| **5. How does the model produce and select a next token?** How do logits, probabilities and decoding fit together? | Sidebar: **Understand → How the model computes a prediction → From scores to probabilities** (EN) / **Comprendre → Comment le modèle calcule sa prédiction → Des scores aux probabilités** (FR). | G6 — obtain vocabulary logits, interpret the conditional distribution, and understand deterministic or sampled token selection. | [Logits](../site/fr/logits.qmd) / [Logits](../site/en/logits.qmd); [Probabilités](../site/fr/probabilites.qmd) / [Probabilities](../site/en/probabilities.qmd); [Vraisemblance](../site/fr/vraisemblance.qmd) / [Likelihood](../site/en/likelihood.qmd); [Vue d’ensemble Transformer](../site/fr/transformer.qmd) / [Transformer overview](../site/en/transformer.qmd). | **Concept pages exist; end-to-end integration partial.** Distinguish logits, probabilities and the decoding rule; decoding does not update model parameters. |
| **6. How does a model generate text?** How do autoregressive decoding, sampling and stopping work? | Published core lesson in Understand; the from-scratch checkpoint demonstration remains a Build milestone. | G7 — run the generation loop with fixed parameters; the first from-scratch demonstration may use a randomly initialized model and will not produce useful language. | The bilingual [generation lesson](../site/fr/generation.qmd) explains the forward-pass / decoding / generation boundary, greedy selection, sampling, temperature and stopping. The reference inference loop is implemented and tested; checkpoint-based generation still depends on training. | **Conceptual lesson published; implementation loop available; trained-checkpoint demonstration pending.** Advanced strategies remain optional under #84. |
| **7. How are training examples formed, and how does the model learn?** How do corpora become shifted targets, and how do loss, gradients and optimization update parameters? | Planned guided-build stage; this follows the inference explanation and demonstration. | G2 — prepare context windows and shifted targets; then G8 — calculate cross-entropy, backpropagate, update parameters, validate and checkpoint. | [Exemples d’entraînement](../site/fr/training-examples.qmd) / [Training examples](../site/en/training-examples.qmd); [Entropie croisée](../site/fr/cross-entropy.qmd) / [Cross-entropy](../site/en/cross-entropy.qmd); [Loss](../site/fr/loss.qmd) / [Loss](../site/en/loss.qmd); [Gradients](../site/fr/gradients.qmd) / [Gradients](../site/en/gradients.qmd); [Boucle d’entraînement](../site/fr/training-loop.qmd) / [Training loop](../site/en/training-loop.qmd) (conceptual loop, optimizer role, validation and overfitting). No complete public training module or end-to-end run is currently evidenced. | **Planned / major gap.** Data-window ownership: [#58](https://github.com/JM-Brun/llm-lab/issues/58); core pretraining coverage: [full-curriculum-plan.md](full-curriculum-plan.md). |
| **8. How are pretrained models reused and adapted?** How do checkpoint loading, classification, instruction tuning and parameter-efficient adaptation differ? | A separate branch after the from-scratch core, not a continuation of random-initialization training. | A1–A4 — pretrained checkpoint loading, classification, instruction SFT and LoRA/quantization. | No complete bilingual public pathway for these stages is currently evidenced. | **Planned / gaps.** Map against upstream Chapters 6–7 and Appendices A–E in [full-curriculum-plan.md](full-curriculum-plan.md); do not conflate LoRA with quantization or SFT. |
| **9. How do we evaluate claims and investigate failure?** | Sidebar: **S'exercer et expérimenter** (FR) / **Practice and experiment** (EN), plus optional critical deep dives under Approfondir / Deepen. Evaluation is introduced before experiments and applies across training, generation and adaptation. | G9 — compare against a reference only under compatible architecture/tokenizer/weight conditions; E1 — define task-specific metrics, baselines, uncertainty, ablations, leakage checks and error analysis. | [Évaluation expérimentale](../site/fr/evaluation-experimentale.qmd) / [Experimental evaluation](../site/en/experimental-evaluation.qmd); [Similarité cosinus](../site/fr/cosine-similarity.qmd) / [Cosine similarity](../site/en/cosine-similarity.qmd); [Linéarité des embeddings](../site/fr/linearite-embeddings.qmd) / [Embedding linearity](../site/en/embedding-linearity.qmd). | **Conceptual and critical-reading pages exist; reusable evaluation workflow partial.** Owner: [#78](https://github.com/JM-Brun/llm-lab/issues/78) and evaluation follow-ups. |
| **10. Where can I go deeper or look things up?** | Sidebar: **Approfondir** (FR) / **Deepen your understanding** (EN), glossary and references. | Optional detours from any milestone; not a mandatory final stage. | [Glossaire](../site/fr/glossary.qmd) / [Glossary](../site/en/glossary.qmd); [Références](../site/references.qmd); mathematics and critical-reading pages linked above. | **Existing reference structure; traceability still being completed.** The milestone-to-deep-dive/source crosswalk from #87 (closed, PR #336) is maintained in [content-section-mapping.md](content-section-mapping.md). |

### How the three learning depths work together

- **Panorama:** build a short mental model of an LLM and its lifecycle. The bilingual family-level panorama is published on `main` (merged PR #213; completed by PR #343, closing #108). The remaining rendered panorama → resource map/menu → destination crosswalk is tracked in reopened [#337](https://github.com/JM-Brun/llm-lab/issues/337); manual menu/map accessibility remains separate under [#1928](https://github.com/JM-Brun/llm-lab/issues/1928).
- **Guided build:** follow the G0–G9 dependency graph to assemble a small GPT, demonstrate inference with its initially random parameters, prepare training examples, train and validate it, then generate again from the trained checkpoint. Stop at unmet evidence gates; the implementation roadmap and code/test evidence belong to [#78](https://github.com/JM-Brun/llm-lab/issues/78), with G8 implementation exclusively owned by [#656](https://github.com/JM-Brun/llm-lab/issues/656). Understand source-audit follow-through is separate under [#2145](https://github.com/JM-Brun/llm-lab/issues/2145).
- **Deep dives:** enter concept pages, mathematical derivations, critical analyses and experiments when they answer a concrete question. They are optional branches, not a second mandatory syllabus.

The sidebar is intentionally a map of **available canonical pages**, not a complete representation of every future lifecycle stage. The landing page should expose Practice & experiment alongside the other first-visit routes. Planned training and adaptation stages must be described as planned until their destinations and evidence exist; generation is already a published conceptual lesson, while checkpoint-based demonstration remains dependent on the training milestone. Do not create empty links merely to make the menu appear complete.

### How to use this map

- Start from the [French landing page](../site/index.qmd) or [English landing page](../site/en/index.qmd), then choose the panorama, guided build or a deep dive.
- The sidebars and both landing pages also expose an interactive learning map of the published pages ([FR](../site/fr/learning-map.qmd) / [EN](../site/en/learning-map.qmd)). It is a navigation aid over existing pages; it adds no new evidence state.
- Follow the guided milestones in dependency order, but stop at unmet exit criteria. Build implementation follows the dependency and evidence criteria in [#78](https://github.com/JM-Brun/llm-lab/issues/78) and its specialist owners; Understand source-audit follow-through is coordinated in [#2145](https://github.com/JM-Brun/llm-lab/issues/2145), while the four-page representation continuity check belongs to [#2127](https://github.com/JM-Brun/llm-lab/issues/2127). Deferred manual accessibility and timing work remain separately identified in [#1901](https://github.com/JM-Brun/llm-lab/issues/1901) and [#1914](https://github.com/JM-Brun/llm-lab/issues/1914). Do not use archived backlog snapshots as current status.
- Follow contextual links from an overview to a concept page, and from that concept to code/tests or evidence where available. A deep dive should always provide a route back to its parent question.
- Treat “page exists,” “source checked,” “code executes,” “CI passes,” “rendered desktop/mobile reviewed,” and “learner can transfer the idea” as separate evidence states.

## How the guided milestones relate to the concept pages

The **G0–G9 milestone table above is the authoritative milestone inventory** for the from-scratch GPT build; the dependency graph below defines the order. G2 is a parallel training-data branch, not a prerequisite to inference. The topic descriptions below are not a second course sequence: they describe the kinds of knowledge and evidence attached to those milestones.

- **Orientation and input (G0–G1):** LLM families, lifecycle, Unicode, tokenization, vocabulary and token IDs.
- **Inference computation (G3–G7):** embeddings and position; contextual representations; Q/K/V, attention and causal masking; GPT block; logits, probabilities, decoding and generation with fixed parameters.
- **Training-data branch (G2):** corpus partitions, context windows, shifted targets, batching and masks. This branch depends on tokenization but is not a prerequisite for the inference path.
- **Parameter learning (G8):** objective, cross-entropy/loss, gradients, optimization, validation and checkpoints.
- **Verification (G9):** reference comparison only under compatible architecture, tokenizer, weights and preprocessing. This is a verification milestone, not a substitute for task-level evaluation.
- **Separate adaptation branch (A1–A4):** pretrained checkpoint reuse, classification, instruction SFT, and parameter-efficient adaptation. These milestones do not belong inside the randomly initialized training route.
- **Cross-cutting evaluation (E1):** task-specific metrics, baselines, uncertainty, ablations, leakage, contamination, distribution shift and error analysis. Introduce evaluation design before experiments; do not postpone it to a final course chapter.

For detailed coverage against Raschka's chapters and appendices, use the [full curriculum map](full-curriculum-plan.md). Avoid maintaining parallel module lists with different ordering or status: update the milestone table and the coverage map instead.

## Critical reading: test default assumptions

The bilingual notes on [cosine similarity](../site/fr/cosine-similarity.qmd) and the [linearity hypothesis](../site/fr/linearite-embeddings.qmd) are cross-cutting modules, not replacements for the implementation sequence above. Use them to practise stating assumptions, finding counterexamples, designing controls, and distinguishing decodability from causal use. Their proposed experiments should be considered complete only when the protocol and results are committed under `experiments/` and summarized under `reports/`.

## Weekly working rhythm

Plan for **up to five focused hours per week**, in sessions of **no more than 60 minutes**. This is a sustainable planning ceiling, not a deadline or a promise that a milestone will fit into a fixed number of weeks.

At the start of each week, select the smallest unfinished acceptance criterion from the current milestone. Allocate sessions to:
1. inspect and understand the relevant concept/source;
2. work through one concrete example or derivation;
3. review a misconception, boundary case or counterexample;
4. inspect or write tests/code only when the prerequisite gate permits implementation;
5. record what is established, uncertain and still missing.

Do not schedule downstream milestones by calendar date. Move to attention, full-GPT implementation or training only when the specific prerequisite and evidence criteria in #78–#81 are met. Missed sessions do not create a requirement to exceed the weekly or session limit. Adaptation topics (A1–A4) remain a separate later branch, not a fixed week in the core route.

## 2026-10-29 — End-to-end GPT build route and evidence gates

This section makes the guided path operational while preserving the current prerequisite gate. It does not authorize downstream implementation before the active foundational slice and private knowledge review are complete. It is a route specification and status snapshot, not a claim that the build is already executable.

### Two distinct learning routes

- **Core from-scratch route:** implement a small decoder-only GPT from randomly initialized parameters; demonstrate its inference/generation loop before training (and explain why the output is poor); prepare training examples; train and validate the model; save a checkpoint; then generate again and compare. This is the defining end-to-end construction outcome.
- **Pretrained adaptation route:** load a compatible pretrained checkpoint and tokenizer, then adapt/evaluate the model for classification or instruction following; later explore LoRA and quantization. This route starts from learned parameters and is not a substitute for the from-scratch route.

The routes share foundations (text, tokenization, tensors, architecture, prediction and evaluation) but diverge at initialization and training objective.

### Guided build milestones

The implementation-evidence status for these milestones is audited in [Build milestone implementation-evidence audit — 2026-11-06](audits/build-milestones-evidence-audit-2026-11-06.md). The table below remains the curriculum authority; the audit records the source/test basis and explicit limits.

| ID | Learner question and milestone | Prerequisites | Expected learner artifact / evidence | Current public evidence and status | Owner |
|---|---|---|---|---|---|
| G0 | **What are we building?** Understand an autoregressive decoder-only GPT, next-token prediction, and the boundary between model, tokenizer, data and inference. | Basic programming and elementary linear algebra/probability. | Correct component/data-flow explanation; distinguish GPT-style decoder-only models from all LLMs and encoder–decoder Transformers. | Conceptual evidence: bilingual LLM panorama, Transformer overview, scaling-laws pages, glossary and history. No implementation or learner-assessment evidence is claimed at this milestone. The route/navigation reconciliation crosswalk is reopened under #337 after the remaining map/menu destination check was found outstanding; the current source audit is coordinated by #2145. | #108, #2145, #337 |
| G1 | **How does raw text become model input?** Text handling, tokenizer, vocabulary, token IDs and special tokens. Unicode/UTF-8 encoding and normalization are optional Deepen material, not a linear prerequisite. | Strings and basic data handling. | Trace one text example through a tokenizer; state tokenizer identity/version and special-token behavior. | **Reference adapter integrated and tested:** optional `TiktokenTokenizer` (`gpt2`) connects text → IDs → the existing generation API → decoded text; it exposes encoding/version/vocabulary size, validates IDs and special-token handling, and checks vocabulary-size compatibility. It does not load a pretrained checkpoint, and equal vocabulary sizes do not prove token-ID mapping identity. The broader corpus/tokenizer preparation pipeline (G1b: provenance, deduplication, splits and tokenizer fitting/freezing) remains a separate gap under #78; rendered review remains #320. [PR #2120](https://github.com/JM-Brun/llm-lab/pull/2120) and its merge workflows (CI, Quarto site, Secret Scanning) succeeded. | #78, #320 |
| G2 | **How are training examples formed?** Context windows, shifted input/target sequences, batching, padding/truncation and data splits. This is a training-data branch, not a prerequisite for inference. | Token IDs and tensor indexing; a full corpus/tokenizer pipeline is not needed to test the windowing primitive. | Deterministic input/target windows; tests for one-token shift, stride, boundaries and invalid inputs. A complete batch pipeline additionally needs split hygiene and masking. | Partial implementation: `sliding_input_target_pairs` in `training_examples.py`, tested in `test_training_examples.py`. Corpus ingestion, batching/packing, padding, masks and train/validation split management are not implemented by this module. #58 owns the wider training-example work; do not duplicate it. | #58, #78 |
| G3 | **How do tokens become vectors?** Tensor shapes, embedding-table lookup, positional information and the difference between input embeddings and contextualized states. | G1; vector/matrix and indexing basics. G2 is not required to understand or run inference. | Trace shapes from token IDs [B,L] to vectors [B,L,d]; explain learned absolute positions in the reference implementation and contrast them with RoPE. | Implemented inside `GPT` (`gpt.py`): token embedding lookup plus learned absolute position embeddings. `test_gpt.py` checks output shape, finite logits and seeded reproducibility. No standalone embedding module or RoPE implementation is claimed. **Formative practice (distinct from code evidence):** TR-A reconstructs the representation pipeline, TR-B calculates lookup and traces tensor shapes, and TR-C diagnoses identity/position/context in the bilingual [exercise collection (EN)](../site/en/exercises-text-data.qmd) / [collection d’exercices (FR)](../site/fr/exercises-text-data.qmd). | #78, #220, #320 |
| G4 | **How does the model mix context?** Q/K/V projections, scaled dot-product attention, causal masking and multi-head attention as the attention sublayer. | G3; matrix multiplication, softmax and tensor dimensions. | Explain the Q/K/V roles; verify score scaling, normalization over permitted keys, value aggregation and exclusion of future positions; trace the head split/merge. | Implemented across `attention.py` (causal mask and single-head scaled dot-product primitive) and the attention sublayer of `transformer_block.py` (Q/K/V projections, head slicing and output projection). Tests cover mask structure, attention behavior and the attention path's integration into the block. The full block composition belongs to G5. No dropout or train/eval mode switch exists in this NumPy reference. | #79–#81, #78 |
| G5 | **What is one Transformer block, and how is it assembled into GPT?** Compose the attention sublayer with the residual/normalization paths and position-wise MLP; then stack blocks between GPT's input embeddings and output head. | G3–G4; module composition and initialization concepts. | Trace `(B,T,d)` through one block and verify shape preservation; then trace the assembled model to `(B,T,V)` logits and check configuration/parameter count. Backward tests belong to the future training implementation, not this inference-only reference. | Implemented: `TransformerBlock.forward` composes pre-LN causal multi-head attention and the GELU MLP with residual paths; `GPT.forward` adds token/position embeddings, stacks blocks, applies final normalization and vocabulary projection. `test_transformer_block.py`, `test_gpt.py` and `test_gpt_config.py` cover block/model shape and finite outputs, configuration and parameter-count formula. The NumPy reference is inference-only; no backward/autograd path. | #78 |
| G6 | **How does the model predict and select a token?** Produce vocabulary logits, interpret probabilities, and apply a decoding rule. | G5; understand a categorical distribution at an intuitive level. Training loss and gradients are not prerequisites for inference. | Hand-checkable logits/probability example; demonstrate greedy selection and one sampling strategy; state that decoding does not change parameters. | Logits-to-selection is implemented and tested in `generate.py` (`test_generate.py`); greedy, temperature sampling and optional top-k/top-p truncation (sampling path only) are available in the generation loop. The filter functions live in `decoding_filters.py` (`test_decoding_filters.py`), linked from the decoding-strategies deep dive. The generation lesson is the canonical conceptual explanation. | #84, #79 |
| G7 | **How does the model generate?** Run autoregressive generation with fixed parameters and a bounded context window. The first demonstration can use the randomly initialized GPT from G5; its output should be expected to be poor. | G5–G6; token IDs, causal attention and output scores. A trained checkpoint is not required to understand the mechanics. | Run deterministic and sampled generation; verify the `max_new_tokens` bound and sliding context window; record the absence of an EOS/early-stopping rule. Compare untrained and trained output only when a trained checkpoint exists. | Implemented/tested in `generate.py` and `test_generate.py`: autoregressive loop, greedy and seeded sampling, temperature, optional top-k/top-p and context-window sliding. Explicit limitations: no KV cache, no EOS/early stopping, no checkpoint loader; output is token IDs from the synthetic reference vocabulary. | #84 |
| G8 | **How do parameters learn?** Align shifted targets, calculate cross-entropy, backpropagate through model parameters, update parameters, validate and checkpoint. | G2 and G5 (a forward pass producing vocabulary logits); gradient/chain-rule and autograd concepts. G7 is a useful prior demonstration, not a computational prerequisite. | Reproducible small training run with fixed configuration/seed, optimizer updates, separate train/validation curves and checkpoint. | Partial mathematical primitives only: `training_examples.py` builds shifted windows; `losses.py` computes mean cross-entropy and its gradient with respect to logits, both tested. No gradient propagation through GPT weights, optimizer, parameter update, training loop, held-out validation runner or checkpoint exists. Optional loop techniques (warmup, cosine decay, global-norm clipping and monitoring) are source-audited, not implemented or core gates; see [Raschka Appendix D audit](audits/raschka-appendix-d-training-loop-audit-2026-11-09.md). | #78, #79; [G8 specification #656](https://github.com/JM-Brun/llm-lab/issues/656) |
| G9 | **How do we know an implementation matches its reference?** Compare only when architecture, tokenizer, parameter values/weights and preprocessing are compatible. | G5 plus a trusted reference and an explicit compatibility contract; G8 is additionally required only when the object being verified is a trained checkpoint. | Compare configuration and parameter coverage, then intermediate/final numerical outputs with stated tolerances; explain mismatches. | Implemented for random weights: `gpt2_weights.py` maps GPT-2 parameter names and layouts onto the reference model (coverage, shape and tied-head checks); `test_gpt2_reference_parity.py` compares logits, layer-by-layer hidden states and greedy generation with Hugging Face `GPT2LMHeadModel` under identical random parameters (atol 1e-10 in float64, 1e-5 in float32). The tokenizer is outside this comparison (token IDs are supplied directly), and no published or trained checkpoint is compared yet (A1). G9 is verification, not held-out task evaluation (E1), and is not an obligatory successor to G8. | #78; G9 verification specification |
| A1 | **How do we reuse pretrained weights?** Checkpoint formats, parameter-name mapping, tokenizer compatibility and inference. | G5, G9; checkpoint and state-dict concepts. | Load a known compatible checkpoint; verify parameter coverage and selected outputs. | Partial: the parameter-name mapping and coverage checks exist in `gpt2_weights.py` (G9); no published checkpoint, pinned revision or tokenizer has been loaded or compared, and no public bilingual learning module is evidenced. | Full curriculum plan / future issue |
| A2 | **How do we adapt a model for classification?** Add a task head, fine-tune, compare to a baseline and inspect errors. | A1; supervised learning and evaluation design. | Held-out evaluation, baseline, metrics and error analysis. | Gap; no complete public module/validated implementation evidenced. | Full curriculum plan / future issue |
| A3 | **How do we teach instruction following?** Format instruction data, mask prompt tokens appropriately, batch/pack examples, supervised fine-tune and evaluate. | A1; G2/G6; data quality and leakage discipline. | Reproducible SFT run, held-out prompts, baseline and qualitative/quantitative error analysis. | Gap; no complete public bilingual module evidenced. | Full curriculum plan / future issue |
| A4 | **How can adaptation become more efficient?** LoRA, adapter targeting, rank/alpha, quantization and QLoRA trade-offs. | A3; matrix factorization and memory accounting. | Controlled baseline-versus-adapter comparison with quality, memory, runtime and configuration. | Gap/advanced extension; do not conflate LoRA with quantization or QLoRA. | Full curriculum plan / future issue |
| E1 | **How do we evaluate claims and limitations?** Metrics, calibration where appropriate, contamination, leakage, distribution shift, ablations and uncertainty. | Evaluation design; task-specific prerequisites. | Versioned evaluation protocol, baseline, ablations, representative errors and limitations. | Experimental evaluation and critical-reading pages exist; reusable end-to-end evaluation harness is not evidenced. | #78 and evaluation follow-ups |

**Status vocabulary:** *Exists* means a public page or issue exists; *partial* means the learning outcome is only partly explained or evidenced; *gap* means the route/artifact is not yet present. None of these statuses implies passing CI, rendered browser review or learner mastery.

### Dependency order and safe stopping points

The build is a dependency graph, not a single straight line:

- **Inference branch:** G0 → G1 → G3 → G4 → G5 → G6 → G7 (generation with fixed parameters; initially untrained).
- **Training-data branch:** G1 → G2 (corpus windows and shifted targets).
- **Learning branch:** G2 + G5 → G8 (training, once the missing optimizer/autograd loop exists). G7 is a useful before-training demonstration, not a computational prerequisite. **Verification (G9)** is a separate cross-cutting check after G5; add G8 only when verifying a trained checkpoint.

G2 can be prepared in parallel with model construction, but it is needed before training. It is not a prerequisite for understanding or demonstrating inference. G7 helps explain why learning matters, but the G8 computation depends on training examples plus a differentiable model forward pass, not on having run generation.

- Readers may explore G0 and concept deep dives non-linearly.
- G1 and G3–G7 form the inference branch. G2 is a separate training-data branch that depends on G1, not a prerequisite to G3.
- G4–G6 assemble the model and explain its prediction/output path. G7 demonstrates inference with fixed parameters before training; a randomly initialized model is not expected to generate coherent text.
- G8 is pedagogically introduced after the fixed-parameter inference demonstration, but its computational prerequisites are G2 and a differentiable model forward pass. The current NumPy GPT is not differentiable with respect to its weights. G4 and later implementation milestones follow #78–#81 and the prerequisite review. Rendered-page release checks are tracked in the coordination section below.
- A1–A4 are a separate downstream adaptation branch. They must not be inserted into the from-scratch sequence as if pretrained fine-tuning were how a randomly initialized GPT learns.
- E1 is cross-cutting: evaluation design should be introduced before experiments, not postponed until the final module.

### Evidence required before calling the core route complete

A public “build a GPT from scratch” claim is justified only when all of the following are present and linked from the relevant milestones:

1. **Data:** documented corpus provenance/licence, deterministic preprocessing, tokenizer identity, train/validation split, and batch/target tests.
2. **Architecture:** explicit configuration, parameter count, tensor-shape trace, component ordering, initialization and train/eval semantics.
3. **Objective:** correctly aligned next-token targets, numerically stable loss, documented reduction/masking and tests.
4. **Optimization:** optimizer and schedule configuration, gradient handling, reproducible training loop, validation and checkpointing.
5. **Generation:** checkpoint loading, autoregressive loop, decoding configuration, stopping behavior and an inspectable example.
6. **Verification:** tests and a documented run with limitations; reference comparison only under compatible conditions. Keep G9 verification distinct from E1 task-level generalization evaluation.
7. **Publication:** EN/FR conceptual parity, working local links, successful Quarto build, desktop/mobile browser review and a clear distinction between source, execution, visual and learning evidence.

A diagram, pseudocode, isolated loss example or conceptual Transformer page is useful preparation, but none alone satisfies the end-to-end build criterion.

### Coordination with existing work

- #82's source-level foundational slice is closed. The browser review in #320 is complete for the four text-to-representation pages. Reuse its inspected 16-capture evidence; do not retain it as an open release/visual task.
- #58 owns corpus windows and training examples; #83 was closed as a duplicate and must not be reopened alongside it.
- #79–#81 own logits/loss, attention and causal masking. Keep their scope bounded and preserve prerequisite order.
- #84 owns generation and its evaluation limitations.
- #78 owns the concept-to-code inventory and page-level evidence; this table provides the end-to-end learner route, not a replacement for that inventory.
- #87 (closed, PR #336) consolidated the three-depth curriculum relationships, now maintained in [content-section-mapping.md](content-section-mapping.md). High-level coordination #130 is closed; the current Understand page audit and targeted corrections are routed through [#2145](https://github.com/JM-Brun/llm-lab/issues/2145), without a second navigation or curriculum register.
- Appendix/bonus scope and upstream chapter statuses remain in [the full curriculum coverage plan](full-curriculum-plan.md#8-upstream-repository-inventory-refresh-2026-10-29).

Do not open parallel issues for milestones already owned above. Create a new issue only when a real gap has no existing owner, and keep implementation gated by the private acquired/to-review/missing knowledge review.


## Canonical module topology: shared core and operational branches

**Status: canonical curriculum model, 2026-11-06, updated 2026-11-21.** This section defines the conceptual modules and their relations. It is the authority for module scope and pedagogical dependencies. The nine-stage guided route is the reader-facing projection of this module topology. It preserves the preview-first learning order. Context design, inference, observed-target scoring and training are sibling modules with distinct pedagogical dependencies.

### 1. The hierarchy

The course is organised as one system with a shared computational core and four sibling modules around it. Context design determines what enters the shared predictor. Inference, scoring and training use its distribution. Evaluation is cross-cutting.

```text
LLM system
├── Orientation
├── Shared computational core
│   ├── Text and tokenization
│   ├── Representations
│   ├── Transformer computation
│   └── Prediction
├── Inference / generation
├── Context use / context design
├── Observed-target scoring
├── Training
│   └── Training-data branch
└── Evaluation (cross-cutting)
```

The four core submodules together map a token context to a next-token conditional distribution. The context-use module studies application choices before each call at fixed parameters. Inference, scoring and training use the same prediction mechanism with different target and context policies and different state transitions. Training aggregates the costs of observed targets into its loss.

### 2. Module contracts and relations

In the table below:
- **Parent / children** describe conceptual containment and decomposition.
- **Predecessors / successors** describe immediate pedagogical dependencies in the minimum course, not a total ordering of all resources.
- **Core resources** identify the current canonical bilingual pages; they do not claim that the page bodies have already been refactored.
- **Deepen** identifies optional material that must not block the minimum route.

| Module ID | Parent | Scope and boundary | Children | Immediate predecessor(s) | Immediate successor(s) | Core resources (FR / EN) |
|---|---|---|---|---|---|---|
| `llm-system` | — | Whole system: model, context, parameters, inference, learning and evaluation. Root of the curriculum hierarchy, not a duplicate technical lesson. | `orientation`, `shared-core`, `inference`, `context-use`, `scoring`, `training`, `evaluation` | — | — | `llm-overview` |
| `orientation` | `llm-system` | Establish what an LLM does and preview two fixed-parameter generation steps as a black box. | — | — | `shared-core` | `llm-overview` |
| `shared-core` | `llm-system` | Shared context-to-distribution computation, independent of whether the next token is generated or observed. Ends at the conditional distribution. | `text-input`, `representations`, `transformer-computation`, `prediction` | `orientation` | `inference`, `scoring`, `training` | `text-data`, `embedding-space`, `positional-encoding`, `contextualized-representations`, `transformer`, `queries-keys-values`, `scaled-dot-product-attention`, `causal-masking`, `logits`, `probabilites` / `probabilities` |
| `text-input` | `shared-core` | Raw text, tokenization, vocabulary and token IDs; ends at the discrete model input. Does not include embeddings or corpus governance. | Text, token, token ID, tokenizer | Orientation | `representations`, `context-use` | Core: `text-data`; optional companion: `tokenization-strategies` |
| `representations` | `shared-core` | Embedding lookup, positional information, initial hidden states and the distinction between initial and contextualized representations. | Token embedding, positional encoding, initial hidden state, contextualized representation | `text-input` | `transformer-computation` | `embedding-space`, `positional-encoding`, `contextualized-representations` |
| `transformer-computation` | `shared-core` | Repeated decoder-block computation: Q/K/V projections, attention scores/weights, causal constraint, value aggregation, output projection, residual path, normalization and MLP. Ends at final contextualized states. | Self-attention, Q/K/V, scaled attention, causal mask, MLP/FFN, residual stream, normalization, multi-head attention | `representations` | `prediction` | `transformer`, `queries-keys-values`, `scaled-dot-product-attention`, `causal-masking` |
| `prediction` | `shared-core` | Final hidden-state projection to vocabulary logits, conversion to a conditional next-token distribution, and a basic interpretation of its entropy. Ends before selecting a token or comparing with an observed target. | Output projection, logits, softmax, conditional distribution, next-token prediction, predictive entropy | `transformer-computation` | `inference`, `scoring` | `logits`, `probabilites` / `probabilities`, `entropy` |
| `inference` | `llm-system` | Fixed-parameter execution: process prompt/context, select a token from the distribution, append it, and repeat until stopping. Does not compute a training objective or update parameters. | Prefill, decode step, decoding policy, token feedback, stopping, optional KV cache | `prediction` | No mandatory successor; generated output may be inspected or evaluated | `generation` |
| `context-use` | `llm-system` | Input phase at fixed parameters: the application assembles instructions, examples, history or documents for each call. The model conditions its prediction on the tokens actually supplied. | In-context learning, context engineering | `text-input` | No mandatory successor | Core: `in-context-learning`, `context-engineering`; optional: `rag-memory-boundaries`, `document-retrieval` |
| `scoring` | `llm-system` | Use the shared distribution and an observed target to compute target probabilities, sequence likelihood/log-likelihood and token-level negative log-likelihood/cross-entropy. Does not select a token or update parameters. | Observed target, target probability, sequence likelihood, log-likelihood, negative log-likelihood, cross-entropy | `prediction` | `training`, `evaluation` | `vraisemblance` / `likelihood`, `cross-entropy` |
| `training` | `llm-system` | Teacher-forced next-token learning: align inputs and targets, compute token costs, aggregate a differentiable objective, backpropagate gradients and update parameters. Does not redefine the shared predictor. | `training-data`, training examples, shifted targets, teacher forcing, token loss, batch objective, gradient, optimizer, parameter update | `shared-core`, `scoring`, and the training-data branch for a from-scratch run | `evaluation`, optional adaptation/fine-tuning | `training-examples`, `cross-entropy`, `loss`, `gradients` |
| `training-data` | `training` (operational sub-branch) | Corpus provenance/curation, tokenizer fitting/freezing, context windows, shifted targets, batching and masks. These are required for the from-scratch training implementation, not for inference or the conceptual scoring definition. | Corpus preparation (G1b), training examples (G2) | `text-input` plus corpus/source decisions | `training` | `corpus-preparation`, `training-examples` |
| `evaluation` | `llm-system` (cross-cutting) | Apply scoring and task-specific metrics to held-out data; report evidence and limitations without parameter updates. Can also inspect an untrained model as a diagnostic. | Validation/test protocols, metrics, baselines, uncertainty, calibration, leakage and error analysis | `scoring` plus a model state appropriate to the question (random, trained or pretrained) | Feedback to data/model/decoding decisions; no single mandatory next module | Existing applied resource: `evaluation-experimentale`; orientation: `llm-overview` |

### 3. Relation semantics: do not collapse the graph dimensions

| Relation | Meaning | Canonical representation |
|---|---|---|
| Parent / child | A module or page conceptually contains or decomposes another | Curriculum hierarchy in this section; page-level hierarchy in `LLM-LAB-PAGE-MAP`; concept `part-of` edges in `data/concepts.yml` |
| Predecessor / successor | A minimum pedagogical dependency between modules/pages | This curriculum model; page-level recommended navigation may project it through `suggested_route.previous/next` |
| Prerequisite | A specific concept is needed to understand another concept | Typed `prerequisite` relation in `data/concepts.yml`, used sparingly |
| Computational relation | One operation produces, constrains, transforms, or contributes to another quantity | Typed relations in `data/concepts.yml` such as `produces`, `normalized-by`, `constrains`, `contributes-to`, `evaluated-by` |
| Related | A useful connection that is neither containment nor immediate learning dependency | Page `related` or a justified typed concept relation |
| Optional depth | Material that extends a topic but is not needed for the minimum outcome | Existing `optional_pages` in `data/guided-route.yml`, `destination:deepen`, and `level:advanced` page metadata |

Do not create a generic predecessor/successor relation in the concept graph: concepts are not curriculum modules. Do not infer page parenthood from computation order. Do not infer a prerequisite from a link, page order, domain membership or a shared topic tag.

### 4. The three branches after prediction

The shared predictor is described by:

`context → embeddings/positions → Transformer blocks → final hidden states → logits → conditional distribution`

**Context use** acts upstream of this computation. Choosing different supplied tokens can change the predicted distribution at fixed parameters. Within generation, the chosen token is appended to the current prefix. Across calls, the application chooses which history and examples to supply.

The distribution then supports three distinct branches:

- **Inference:** distribution → decoding policy → generated token → append to context → next forward computation. Parameters remain fixed.
- **Scoring:** distribution + observed target → target probability → sequence likelihood/log-likelihood and token cross-entropy. No token is selected.
- **Training:** teacher-forced context + observed targets → scoring/loss aggregation → gradients → optimizer update → new parameter values. The next training forward pass uses those updated parameters.

Scoring is the mathematical bridge into the usual next-token training objective, but it is not a mandatory operation in the inference loop. Inference and scoring are siblings, not a chain. Training reuses scoring and adds the parameter-optimization mechanism.

### 5. Training-data branch and the Build crosswalk

The from-scratch implementation adds a data-preparation branch:

`text/tokenizer (G1) → corpus preparation and tokenizer freeze (G1b) → context windows and shifted targets (G2) → training (G8)`

This branch joins the model implementation path at training. It must not be inserted between prediction and inference, and it is not needed to demonstrate G3–G7 inference with fixed parameters. A pretrained-model fine-tuning path has a different data/checkpoint setup and should not be represented as identical to from-scratch pretraining.

### 6. Core versus Deepen: classification rule

A topic belongs to the **core route** when omitting it prevents the learner from explaining or implementing at least one of these minimum outcomes:

1. Trace token IDs through representations and Transformer computation to logits and a conditional distribution.
2. Distinguish selecting a generated token from scoring an observed target.
3. Explain the fixed-parameter autoregressive inference loop.
4. Compute an observed-target scoring quantity and connect token cross-entropy to the training objective.
5. Explain teacher forcing, shifted targets, gradients and at least one parameter update.
6. Explain how changing the information supplied for a call can affect the prediction with fixed parameters.
7. Interpret the basic entropy of a next-token distribution as its spread across candidates, and distinguish it from the surprisal of one observed token.

A topic belongs to **Deepen** when it refines, optimizes, generalizes or critically analyses a mechanism that the learner can already explain at the minimum level. It remains discoverable and linked to its parent topic; it does not become a hidden gate.

| Module | Core minimum | Deepen / optional |
|---|---|---|
| Text input | Text, tokenization, vocabulary, IDs | Unicode/UTF-8 internals, normalization edge cases, tokenizer training/objectives and comparative design |
| Representations | Embedding lookup, positional information, initial vs contextualized states | Tensor algebra beyond local shapes, embedding geometry, RoPE derivation and alternatives |
| Transformer computation | Q/K/V roles, scaled attention, causal mask, value aggregation, MLP and residual/block composition | Multi-head algebra, cross-attention, alternative normalization/attention, kernel and complexity analysis |
| Prediction | Output projection, logits, softmax and conditional distribution; basic entropy as the spread of the full next-token distribution, distinguished from one observed token’s surprisal | Advanced information-theoretic entropy and calibration analysis, entropy-rate derivations, numerical-stability derivations, distribution geometry |
| Inference | Fixed parameters, autoregressive feedback, basic greedy/sampling distinction, stopping, conceptual prefill/decode | Top-k/top-p details, beam/speculative decoding, KV-cache internals, paged attention, serving and throughput/latency |
| Context use | In-context learning and per-call context assembly with fixed parameters | Document retrieval, RAG and persistent memory boundaries |
| Scoring | Observed target, conditional probability, sequence likelihood/log-likelihood, token NLL/cross-entropy | Perplexity comparability, advanced probabilistic interpretations and uncertainty |
| Training | Shifted targets, teacher forcing, cross-entropy/loss, gradients and one parameter update | AdamW internals, schedulers, clipping, mixed precision, distributed training, regularisation variants |
| Evaluation | Held-out split distinction and the fact that evaluation does not update parameters | Metric selection, calibration, uncertainty, leakage, benchmark design, statistical tests and detailed error analysis |

**Prediction-depth nuance:** the core route includes only the elementary interpretation needed to read a next-token distribution: entropy summarizes its spread, whereas surprisal scores one observed token. Advanced information-theoretic treatments, entropy-rate analysis and calibration methodology remain optional. The bilingual `entropy` lesson is therefore a core stop, while its linked compression and V-information experiments remain supplementary.

**Important nuance:** prefill/decode are core execution vocabulary for understanding practical inference, but KV-cache internals are optional efficiency depth. Teacher forcing is core to explaining the standard parallel next-token training setup; it is not a synonym for prefill and must not be placed on the inference branch.

### 7. Current resource coverage and explicit gaps

The canonical resources above are existing bilingual pages, but the model does not assume that every concept has a dedicated page:

- Teacher forcing is owned initially by the training-examples lesson; a standalone page is not required unless the explanation becomes too large or has a distinct learning outcome.
- Prefill and incremental decode are owned initially by the generation lesson; dedicated pages are not required for the minimum route.
- KV cache is a concept associated with generation and belongs in Deepen until implementation or learner evidence justifies a separate page.
- The current experimental-evaluation page is a general applied protocol exercise, not a complete LLM evaluation chapter. Keep it in Practice; do not make it the canonical explanation of perplexity, held-out language-model evaluation, or benchmark design.
- Likelihood and cross-entropy are shared by scoring and training. They have one canonical explanation each; multiple route contexts must link to the same page rather than duplicate the content.
- The overview demonstrates the first two turns at orientation. The inference branch uses the same example to teach the complete generation loop after the shared prediction calculation.

### 8. Migration boundary

This is a **modelling completion**, not the page/site refactor. Until the subsequent migration is approved:
- keep the existing Quarto page bodies, sidebars, page-map hierarchy and generated route fragments unchanged;
- use this module topology as the reference when auditing those structures;
- do not mechanically rewrite page-level `hierarchy` to mirror module containment;
- do not promote every advanced concept into a new page;
- reconcile the guided-route projection, page ownership and bilingual navigation only in a later, separately validated change set.

## Path B — Build: an independent implementation progression

The Build path is a separate course with its own entry point, milestones, implementation prerequisites and completion criteria. Its order is determined by what must exist in code before the next component can be implemented and tested; it is not a reordering of the Theory path.

The current Build milestones are G0–G9 and retain their established branches:

- **Model/inference branch:** define the small GPT scope; prepare prompt tokenization; implement embeddings and positional information; implement attention and Transformer blocks; assemble the model; produce logits and select tokens; demonstrate autoregressive generation with fixed parameters.
- **Training-data branch:** prepare a traceable corpus and tokenizer (G1b), then construct windows, shifted targets and batches (G2). This branch joins the model path at training; it is not a prerequisite for implementing or understanding inference.
- **Parameter-learning branch:** combine the implemented model and training examples to compute the objective, gradients, optimizer updates, validation and checkpoints (G8), then verify/evaluate (G9/E1).
- **Adaptation branch:** pretrained checkpoint loading, fine-tuning, LoRA and quantization remain separate from training a GPT from random initialization.

A learner may enter Build directly and use concise local explanations, notation and references as needed. A link to an Understand lesson is a reference to the canonical conceptual explanation, not a gate. Conversely, the Theory path may link to a Build result or experiment as an illustration, without importing Build milestones into its route. The detailed implementation status and code/test evidence remain owned by the Build path and its existing issue #78.

## Relationship contract

- Shared concepts have one canonical explanation; do not duplicate full theory inside Build walkthroughs.
- Build pages explain implementation decisions, interfaces, tensor contracts, expected outputs and tests; they may include only the local theory needed to understand that implementation.
- Theory pages explain mechanisms, assumptions, equations, interpretation and limitations; they may use small illustrative pseudocode but do not become code walkthroughs.
- Deepen pages are optional and may serve either path; each must state which question it deepens and whether it is useful to Theory, Build or both.
- Practice activities identify their target path(s), prerequisites and evidence. They are not automatically prerequisites for either route.
- The concept graph and computational graph describe knowledge and computation respectively; neither determines the order of both paths.

## Path C — Foundations: general mathematics for understanding LLMs

Foundations is a **first-class learning destination**, distinct from Understand, Build and Deepen. Its purpose is to teach reusable mathematical ideas, then make explicit where and how an LLM uses them. It is not a prerequisite gate: a learner may enter Understand or Build directly, and Foundations modules remain independently accessible.

The curriculum has two parallel mathematical pilot modules, two cross-cutting LLM application tracks, and an optional advanced branch. The two pilot modules are independent: neither is a strict prerequisite for the other. It is not one linear sequence. The curriculum is maintained here in Markdown; `data/guided-route.yml` remains exclusively the Understand route. No second route registry or graph is introduced.

### C1. Pilot module — Linear algebra and geometry

**Purpose.** Give learners a reusable language for vectors, matrices and transformations, sufficient to reason about representations and Transformer computation without turning the module into a complete university linear-algebra course.

**Strict prerequisites.** Arithmetic with real numbers, fractions and elementary algebraic expressions. Coordinate systems and the geometric interpretation of vectors are introduced in the module; no prior calculus is required.

**Sequence.** Vectors and operations → linear combinations, span and subspaces → linear independence, bases and dimension → linear maps and their properties → matrix representations in chosen bases and matrix products as compositions → affine maps → Euclidean dot product, norms, angles, orthogonality and projections.

**Observable outcomes.** A learner can:
- distinguish a vector from its coordinate representation and check whether two vectors can be combined;
- calculate linear combinations and matrix–vector products, and identify span or linear independence in small finite-dimensional examples, checking dimensions at each step;
- explain that a matrix represents a linear map in chosen bases, rather than being the map independently of those bases, and interpret matrix multiplication as composition of represented maps;
- distinguish a linear transformation from an affine transformation, including a layer \(xW+b\) when \(b\ne0\);
- interpret the Euclidean dot product geometrically and distinguish it from the more general notion of an inner product;
- explain what normalization changes and why a zero vector cannot be normalized;
- distinguish the number of axes of a software array from the algebraic rank of a matrix.

**LLM transfer.** The module supplies the general mathematical language used by the existing [embedding-space lesson](../site/en/embedding-space.qmd) ([FR](../site/fr/embedding-space.qmd)), [tensor-shape reference](../site/en/tensors.qmd) ([FR](../site/fr/tensors.qmd)), [cosine-similarity lesson](../site/en/cosine-similarity.qmd) ([FR](../site/fr/cosine-similarity.qmd)), [embedding-linearity lesson](../site/en/embedding-linearity.qmd) ([FR](../site/fr/linearite-embeddings.qmd)), [scaled-dot-product attention](../site/en/scaled-dot-product-attention.qmd) ([FR](../site/fr/scaled-dot-product-attention.qmd)) and [attention-score scaling derivation](../site/en/attention-score-scaling.qmd) ([FR](../site/fr/attention-score-scaling.qmd)). These remain the canonical owners of their LLM-specific mechanisms; Foundations adds transferable mathematics rather than copying their explanations.

**Resource status.** General module: to create. LLM application pages: existing and to be linked. No new concept identity is authorized merely by listing a topic in this curriculum.

### C2. Pilot module — Probability and statistics

**Purpose.** Establish the general probabilistic language needed to reason about distributions, uncertainty and the assumptions used in Transformer derivations.

**Strict prerequisites.** Fractions, finite sums and products, and elementary algebra. No calculus or measure theory is required for the pilot.

**Sequence.** Random experiment → random variable and realization → probability law → expectation and variance → pairs of random variables and their joint, marginal and conditional distributions → covariance → independence and its relation to covariance → variance of sums.

**Observable outcomes.** A learner can:
- distinguish an experiment, a random variable, one realization and the variable's probability law;
- calculate probabilities, expectation and variance in a finite discrete example;
- explain the difference between a marginal and a conditional distribution;
- explain that independence is a property of the joint law whereas zero covariance constrains only a second-moment relationship; demonstrate that zero covariance need not imply independence with a finite discrete counterexample: let \(X\) be uniform on \(\{-1,0,1\}\) and \(Y=X^2\). Then \(E[X]=0\), \(E[Y]=2/3\), and \(E[XY]=0\), so \(\operatorname{Cov}(X,Y)=0\), although \(Y\) is a nonconstant deterministic function of \(X\), so the variables are dependent;
- expand the variance of a sum and identify the covariance terms;
- state which assumptions are needed in a derivation and distinguish an illustrative model from an empirical claim about trained activations.

**LLM transfer.** The module connects to the existing [next-token probability lesson](../site/en/probabilities.qmd) ([FR](../site/fr/probabilites.qmd)), [language-modeling mathematics](../site/en/language-modeling-math.qmd) ([FR](../site/fr/language-modeling-math.qmd)) and [attention-score scaling derivation](../site/en/attention-score-scaling.qmd) ([FR](../site/fr/attention-score-scaling.qmd)). In particular, the latter derives a score-variance result under explicit centering, unit-variance and independence assumptions. The curriculum must not imply that these assumptions are automatically satisfied by activations in a trained Transformer.

**Resource status.** General module: to create. LLM application pages: existing and to be linked. The existing categorical next-token distribution remains the canonical LLM-specific explanation; it is not replaced by a generic probability page.

### C3. LLM application track — Mathematics of the Transformer

This is a **many-to-many transfer map**, not a third general-mathematics course. It links the linear-algebra module to:
- token IDs and embedding-table lookup;
- vector representations and contextualized hidden states;
- tensor shapes, axes and matrix products;
- Q/K/V projections and affine transformations;
- dot-product scores, scaling, softmax and value aggregation;
- residual paths and MLP projections.

The canonical explanations remain in the existing Understand, Deepen and Build resources. The application track should state which mathematical object enters each operation, its shape, the transformation applied, and the output passed to the next operation. It must not reproduce full page explanations.

**End-to-end dataflow and shape contract.** This is the dependency chain to reconstruct, not a second explanation of each component:

1. **Text → token sequence → IDs.** The tokenizer segments the text and maps tokens to integer IDs using its vocabulary. The vocabulary and tokenizer determine the ID space; changing that mapping is not independent of the model's learned tables. See [text to tokens](../site/en/text-data.qmd) ([FR](../site/fr/text-data.qmd)).
2. **IDs → initial vectors.** An embedding matrix \(E\in\mathbb{R}^{V\times d}\) maps each ID to a row. A batch of \(B\) sequences of length \(T\) therefore yields initial representations of shape \((B,T,d)\). Repeated IDs select the same row in a fixed table; sequence positions remain distinct. See [embedding lookup](../site/en/embedding-space.qmd) ([FR](../site/fr/embedding-space.qmd)).
3. **Initial vectors + positional information → contextual input.** The architecture injects or represents position, then passes the ordered sequence through the decoder. The exact positional mechanism is architecture-dependent; positional information is not another token ID. See [positional encoding](../site/en/positional-encoding.qmd) ([FR](../site/fr/positional-encoding.qmd)) and [contextualized representations](../site/en/contextualized-representations.qmd) ([FR](../site/fr/contextualized-representations.qmd)).
4. **Repeated Transformer blocks → final hidden states.** In the reference GPT convention, the residual stream has shape \((B,T,D)\), with \(D=d=d_{model}\). A block transforms the sequence while preserving the residual-stream shape. Within multi-head attention, Q, K and V are commonly arranged as \((B,H,T,d_h)\); the score matrix has shape \((B,H,T,T)\). Scaling, causal visibility and row-wise softmax turn scores into weights over accessible key positions; weighted aggregation of V is then recombined and projected back to the residual-stream width. The MLP and residual paths complete the block. These are common reference shapes, not universal constraints on every Transformer. See the [Transformer computation](../site/en/transformer.qmd) ([FR](../site/fr/transformer.qmd)) and [attention derivation](../site/en/scaled-dot-product-attention.qmd) ([FR](../site/fr/scaled-dot-product-attention.qmd)).
5. **Final hidden states → vocabulary logits.** The final normalization and output projection map each \(D\)-dimensional state to \(V\) unnormalized scores, giving logits of shape \((B,T,V)\). The vocabulary dimension is inherited from the tokenizer/model vocabulary contract. See [logits](../site/en/logits.qmd) ([FR](../site/fr/logits.qmd)).
6. **Logits → conditional distribution → selection.** Softmax must normalize over the vocabulary axis \(V\), producing a categorical distribution for each batch-position pair. During generation, the model uses the distribution at the last available position, selects a token, appends it to the context and repeats. Selection and repetition are downstream of the Transformer forward pass. See [output probabilities](../site/en/probabilities.qmd) ([FR](../site/fr/probabilites.qmd)) and [generation](../site/en/generation.qmd) ([FR](../site/fr/generation.qmd)).

The shape checks are necessary but not sufficient: an operation may be dimensionally valid while acting on the wrong axis or representing the wrong quantity. In particular, softmax over \(T\) is not a distribution over vocabulary tokens, and a shape-compatible projection does not prove that the intended mathematical map was applied. The existing [tensor reference](../site/en/tensors.qmd) ([FR](../site/fr/tensors.qmd)) owns these implementation-level invariants.

### C4. LLM application track — Mathematics of prediction and learning

This track connects probability/statistics and the existing differential-calculus treatment to:
- conditional next-token distributions and autoregressive factorization;
- target probabilities, sequence likelihood and log-likelihood;
- entropy, cross-entropy, NLL and loss aggregation;
- gradients, backpropagation, optimizer updates and validation.

Canonical pages remain [probabilities](../site/en/probabilities.qmd) ([FR](../site/fr/probabilites.qmd)), [language-modeling mathematics](../site/en/language-modeling-math.qmd) ([FR](../site/fr/language-modeling-math.qmd)), [likelihood](../site/en/likelihood.qmd) ([FR](../site/fr/vraisemblance.qmd)), [cross-entropy](../site/en/cross-entropy.qmd) ([FR](../site/fr/cross-entropy.qmd)), [entropy](../site/en/entropy.qmd) ([FR](../site/fr/entropy.qmd)), [loss](../site/en/loss.qmd) ([FR](../site/fr/loss.qmd)), [gradients](../site/en/gradients.qmd) ([FR](../site/fr/gradients.qmd)) and the [training loop](../site/en/training-loop.qmd) ([FR](../site/fr/training-loop.qmd)). This track exposes their mathematical dependencies and distinctions; it does not duplicate their derivations.

**Training dataflow and objective contract.** The Transformer forward computation is shared with inference, but the context differs: in teacher-forced training, observed reference tokens provide the prefixes at all scored positions and the corresponding next tokens are targets; generation instead feeds each selected token back into the context. Training adds aligned targets, a scalar objective and a parameter update:

1. **Observed sequence → prefixes and targets.** From a training sequence, construct each context prefix and its next-token target. State the indexing convention explicitly: in target-position indexing, logits associated with \(x_{<t}\) are compared with \(x_t\); input-position implementations may instead compare position \(t\) with \(x_{t+1}\). The two conventions are equivalent only when the shift is aligned correctly.
2. **Logits → target-token penalty.** For each valid target position, use the probability assigned to the observed token. With a one-hot target, the local negative log-likelihood is \(-\log p_\theta(x_t\mid x_{<t})\), the corresponding cross-entropy term.
3. **Token penalties → batch loss.** Aggregate over valid targets according to a documented sum or mean convention. Padding/ignored targets must be excluded consistently from the numerator and denominator. Do not confuse the **causal attention mask**, which controls what a position can see, with the **loss mask**, which controls which target penalties count.
4. **Scalar loss → parameter gradients.** Backpropagation applies the differential chain rule through the output head and the Transformer computation to obtain \(\nabla_\theta\mathcal{L}\). The gradient is sensitivity information; it is not itself a parameter update.
5. **Gradients → updated parameters.** The optimizer maps the gradient (and possibly its internal state) to new parameters \(\theta_{k+1}\). Only this step changes the model. Validation evaluates a held-out batch without producing an update.

The probability chain rule used to factorize a sequence likelihood and the differential chain rule used to backpropagate through composed functions are distinct mathematical results. The first explains why a sequence distribution can be written as a product of next-token conditionals; the second explains how a loss derivative propagates to parameters. The canonical owners are [language-modeling mathematics](../site/en/language-modeling-math.qmd) ([FR](../site/fr/language-modeling-math.qmd)), [likelihood](../site/en/likelihood.qmd) ([FR](../site/fr/vraisemblance.qmd)), [cross-entropy](../site/en/cross-entropy.qmd) ([FR](../site/fr/cross-entropy.qmd)), [loss](../site/en/loss.qmd) ([FR](../site/fr/loss.qmd)), [gradients](../site/en/gradients.qmd) ([FR](../site/fr/gradients.qmd)) and the [training loop](../site/en/training-loop.qmd) ([FR](../site/fr/training-loop.qmd)).

### C5. Conditional and deferred branches

**Differential calculus and optimization are conditional, not part of the initial pilot.** The existing gradient lesson and its exercises already introduce partial derivatives, the chain rule, backpropagation and a Jacobian application. A separate general module should be proposed only if learner evidence identifies a specific transfer gap that these resources do not address. Keep the distinction between the probability chain rule (factorization of a joint distribution) and the differential chain rule (derivative of a composition) explicit.

The following remain outside the pilot:
- general mathematical tensor theory (the existing tensor page is a software-array and shape reference);
- numerical analysis beyond the applied stability examples already taught;
- a comprehensive optimization course;
- advanced theory of approximation, expressivity, generalization, overparameterization, learning dynamics, representation geometry, information/compression and scaling laws.

These subjects may become optional advanced resources when a concrete learner or research need is demonstrated. They are not prerequisites for Understand, Build or a small from-scratch GPT.

### C6. Curriculum maintenance and acceptance

For every new general Foundations resource, the implementation issue must specify:
1. the learner question and observable outcomes;
2. strict prerequisites separately from recommended prior knowledge;
3. definitions, notation, hypotheses and scope limits;
4. a derivation with dimension/shape checks where relevant;
5. a hand-computable example and a numerical/code check where useful;
6. at least one explicit transfer to an LLM mechanism, with links to the canonical owner pages;
7. counterexamples or failure cases for common overgeneralizations;
8. references and licensing/provenance;
9. mathematical and pedagogical equivalence between FR and EN versions;
10. rendered-equation and responsive/accessibility checks.

Exercises belong in Practice and should be linked from the module; they do not become hidden prerequisites. The pilot should be reviewed before adding the conditional or advanced branches.

**Current status (2026-12-10).** The architecture and coverage audit are accepted in [#1732](https://github.com/JM-Brun/llm-lab/issues/1732). The minimal concept-registry delta is integrated by [#2214](https://github.com/JM-Brun/llm-lab/pull/2214), and Phase 2 is closed in [#2178](https://github.com/JM-Brun/llm-lab/issues/2178). The bilingual curriculum and navigation design (Phase 3A) is accepted in [#2183](https://github.com/JM-Brun/llm-lab/issues/2183). The Foundations destination, its navigation and the two general pilot modules are **not yet implemented or published**. The technical implementation of the destination and navigation is tracked in [#2217](https://github.com/JM-Brun/llm-lab/issues/2217); creation and validation of the two pilot modules belongs to the later Phase 4.
