# Causal reasoning and causal analysis in LLM Lab

**Status:** architectural and pedagogical guidance  
**Date:** 2026-12-04  
**Scope:** conceptual boundaries, causal reasoning, controlled interventions, mechanistic interpretability, and a possible Deepen progression.

This document defines how causal reasoning can complement LLM Lab's existing knowledge and computation models. It is not a proposal for a second graph registry, a new execution engine, or an immediate curriculum expansion.

## 1. Decision

Causal reasoning is relevant to LLM Lab because it adds a question that the existing representations do not answer by themselves:

> Which changes in a system produce which changes in its behavior, under what assumptions, and according to what evidence?

The project should teach and use causal reasoning in two connected but distinct settings:

1. **Causal inference about data-generating processes:** reason about confounding, interventions, mediation, and counterfactuals in the phenomena represented by training or evaluation data.
2. **Causal analysis of model mechanisms:** intervene on internal computations or activations and measure their effects on model outputs, as studied in mechanistic interpretability.

These settings share formal ideas but do not have identical variables, assumptions, or evidential standards. A causal claim about a real-world phenomenon must not be inferred directly from an intervention on a neural activation; conversely, an observational association in a corpus does not establish a mechanism inside a trained model.

The first implementation should be **documentation, examples, and experiments using the existing computational and knowledge models**. Do not introduce a dedicated causal graph schema or validator until a concrete use case demonstrates that existing representations cannot express the required information without ambiguity.

## 2. Keep the graph families distinct

LLM Lab already maintains distinct canonical representations. Causal analysis complements them; it does not replace or merge them.

| Representation | Canonical purpose | Question it answers | What an edge means |
|---|---|---|---|
| Knowledge graph | Concepts, domains, resources, typed semantic relations | What concepts and ideas are related? | A defined semantic relation, such as prerequisite, application, or generalization |
| Computational graph | Operations, intermediate values, dataflow, and operational branches | What does the model compute, and how do values flow? | A computational relation, such as consumes, produces, combines, or constrains |
| Pedagogical route | Learning modules and their dependencies | In what order should a learner approach the material? | A pedagogical prerequisite or progression |
| Build path | Implementation modules, dependencies, and evidence | What must be implemented or understood to build a working system? | An implementation dependency |
| Causal model / causal analysis | Variables, mechanisms, assumptions, interventions, and outcomes for a specific investigation | What changes an outcome under a stated model and intervention? | A causal hypothesis or relation supported under explicit assumptions and evidence |

The last row is an **analytical model for a question**, not automatically a new repository-wide graph. It may be represented in prose, equations, a small diagram, or experiment-specific code. Its scope and assumptions must travel with it.

In particular:

- A computational edge is not automatically a causal claim about a real-world phenomenon.
- A semantic relation such as `related` or `application` is not a causal edge.
- A pedagogical prerequisite does not express a causal dependency.
- A directed acyclic graph (DAG) is not sufficient by itself to establish that its arrows are true or that a causal effect is identifiable.
- A causal diagram should not be inferred from page order, concept proximity, attention weights, or correlation alone.

The ownership boundaries in [Information architecture](information-architecture.md), [Computational graph schema](computational-graph-schema.md), and [Canonical computational spine](canonical-computational-spine.md) remain authoritative.

## 3. Two meanings of “causal” that must not be confused

### 3.1 Causal masking in autoregressive Transformers

The causal mask is an architectural constraint on information flow: a position cannot attend to future positions. In the computational graph, it constrains attention scores before normalization.

This use of *causal* describes an autoregressive or left-to-right information constraint. It does **not** by itself perform causal inference, identify confounding, or establish cause-and-effect relations in the external world.

### 3.2 Causal inference

Causal inference studies how outcomes would change under interventions on variables. It distinguishes:

- **Observation:** conditioning on or comparing values that occur in the observed data.
- **Intervention:** setting a variable through an explicitly defined operation, conventionally written $do(X=x)$.
- **Counterfactual:** reasoning about an outcome under an alternative condition for a particular unit or situation, relative to what was observed.

A DAG represents assumptions about the direction of causal relationships. A structural causal model (SCM) makes the mechanisms more explicit, typically by specifying variables, structural equations, and exogenous factors.

The graph is a model of assumptions, not a discovery that validates itself. Identification and estimation require additional assumptions and suitable data or experimental design.

## 4. Where causal reasoning adds value to LLM study

### 4.1 Data, datasets, and evaluation

A model can exploit statistical associations that are predictive in a training distribution without representing the causal mechanism behind the phenomenon. Causal reasoning helps investigate:

- confounding and selection effects in data collection;
- shortcuts and proxy variables that correlate with a target;
- distribution shifts that break previously useful associations;
- whether an intervention or a natural experiment supports a causal interpretation;
- the difference between predictive performance and the ability to answer intervention or counterfactual questions.

This is not a claim that every predictive model must be causal. Prediction and causal effect estimation answer different questions and have different requirements.

### 4.2 Training and optimization

The computational spine already describes the forward computation, observed-target scoring, loss, gradients, and parameter updates. Causal reasoning can help formulate experimental questions about this process:

- What changes when the data mixture, objective, optimizer, or learning-rate schedule is deliberately modified?
- Which changes in training configuration plausibly explain a measured change in held-out behavior?
- Are two observed effects confounded by seed, data order, compute budget, or another configuration difference?

The appropriate method is controlled experimentation, with configurations and outcomes recorded. A diagram of the training pipeline alone does not establish which factor caused an observed performance difference.

### 4.3 Internal mechanisms and mechanistic interpretability

The computational graph exposes operations and intermediate values. Mechanistic interpretability asks which internal components and representations contribute to a behavior, and whether a proposed mechanism survives targeted tests.

Interventions may include:

- ablating a component or activation;
- replacing an activation with one from a contrasting run or input (activation patching);
- changing a specified internal value while holding other experimental conditions fixed;
- comparing the target behavior or output distribution before and after the intervention.

These interventions can provide evidence about causal contribution **within the chosen model, input, intervention, and measurement setup**. They do not automatically prove that a component has one stable semantic meaning, that it is necessary in every context, or that the same mechanism generalizes to other models.

Ablation can create off-manifold states; components can be redundant; effects can be distributed or context-dependent. A null effect does not necessarily establish irrelevance, and a changed output does not by itself explain the full mechanism.

Attention weights are not, on their own, causal explanations. Their interpretation requires interventions and controls that test the proposed role.

## 5. A disciplined experimental pattern

A causal investigation in LLM Lab should be small, explicit, and reproducible. Use the following sequence for a worked example or experiment:

1. **State the question.** Name the behavior or outcome to explain. Avoid vague questions such as “what causes intelligence?”
2. **Define the variables.** Specify the intervention variable, outcome, relevant context, and any controls or candidate confounders.
3. **Draw the proposed mechanism.** Use a small DAG or structural equations when they clarify assumptions. Mark uncertain edges as hypotheses.
4. **Separate observation from intervention.** State whether the evidence is observational, experimental, or a model-internal intervention.
5. **Specify the intervention.** For example, define the exact activation, component, token position, layer, or training setting to alter.
6. **Choose an outcome measure.** Prefer a predeclared metric tied to the behavior under study, such as target-token log-probability, a logit difference, or a task score.
7. **Use controls and replications.** Include a baseline, relevant control interventions, multiple inputs where appropriate, and seeds or repeated runs when stochasticity matters.
8. **Report the scope and limitations.** Record model/checkpoint, input, layer/component, intervention, measurement, controls, configuration, and observed effects. Distinguish the result from its interpretation.
9. **Try to falsify the explanation.** Test contrasting inputs, alternative components, or predicted cases where the effect should disappear.

For model-internal interventions, the computational graph identifies candidate locations and data dependencies. The experiment record supplies the causal question and evidence. Neither representation replaces the other.

## 6. Audit of existing learning content

The current bilingual site already contains several relevant elements. They should be reused rather than duplicated.

| Existing page / resource | What it already teaches | Causal-analysis status | Recommended action |
|---|---|---|---|
| `scaled-dot-product-attention` (FR/EN) | Distinguishes scores, normalized weights, value contributions, and final output. Explicitly states that softmax weights do not prove semantic relevance or causality. It warns that attention maps alone do not establish causal or semantic explanations. | Strong conceptual guardrail; not a causal-inference lesson. | Preserve. Link it from the future mechanistic-interpretability material. Do not add a generic second warning about attention weights. |
| Embedded `attention-intervention` lab (FR/EN) | Lets learners change a toy query, key, value, or future-position access and compare scores, weights, contributions, and output. It explicitly says that changing the toy query does not retrain (W_Q). | A useful controlled intervention on a hand-specified attention calculation, not an intervention on a trained model's internal activations. It demonstrates sensitivity of a local computation, not a complete causal explanation of model behavior. | Reuse as the first bridge. Clarify this scope when connecting it to mechanistic interpretability; do not relabel it as activation patching. |
| `causal-masking` (FR/EN) | Defines the autoregressive information constraint, its position in the attention calculation, prefix invariance, and tests for future-token leakage. | Computational/architectural causality, not Pearl-style causal inference. The page already teaches this distinction implicitly through its precise scope. | Preserve. Add a cross-link to the causal-reasoning guide only if a future page needs to contrast the two meanings; avoid expanding this core lesson into causal inference. |
| `llm-limits` (FR/EN) | States that the next-token objective does not guarantee truth, calibration, human-like understanding, generalization, or a causal explanation from an isolated attention pattern. | Clear epistemic boundary, but no causal-model framework or intervention method. | Preserve. A future Deepen page can use it as the motivation for asking what evidence would support a mechanistic claim. |
| `experimental-evaluation` (Practice, FR/EN) | Teaches target estimands, grouping, leakage, selection bias, average precision, uncertainty, and reproducibility for a scientific-passage ranker. | Strong experimental-method foundation, but the exercise is not a causal-inference protocol and does not identify causal effects. | Reuse selected ideas about estimands, dependence, controls, and uncertainty. Do not present its ranking exercise as a causal experiment. |
| `training-loop` (FR/EN) and the canonical computational spine | Explain forward computation, loss, gradients, optimizer updates, validation, and the distinction between training and evaluation. | They describe computation and parameter updates; they do not isolate the causal effect of a training choice on downstream behavior. | Keep their current scope. A future controlled training comparison can reference them without changing the core lesson. |

### Existing interpretability work and backlog ownership

The repository already has a substantial, separate interpretability workstream. Do not recreate it under a generic causal-reasoning initiative:

- [#1232 — activation patching, attribution, and circuit-validation concepts](https://github.com/JM-Brun/llm-lab/issues/1232) owns the methodological distinctions and source-review follow-up.
- [#1220 — canonical interpretability concepts](https://github.com/JM-Brun/llm-lab/issues/1220) owns the decision about stable model objects/methods and their boundaries.
- [#1240 — integrate validated circuit concepts](https://github.com/JM-Brun/llm-lab/issues/1240) owns their eventual bilingual page and canonical-graph integration, after concept decisions are reviewed.
- [#1241 — minimal attribution-versus-intervention circuit experiment](https://github.com/JM-Brun/llm-lab/issues/1241) already owns the optional bounded reproduction comparing direct activation patching with gradient-based attribution. It is explicitly deferred if compute or protocol costs are not justified.
- [#1233](https://github.com/JM-Brun/llm-lab/issues/1233) owns read-only, evidence-aware cross-domain discovery; [#512](https://github.com/JM-Brun/llm-lab/issues/512) owns the interoperability mapping and claim-level provenance work.
- The typed concept-relation contract and the semantic review of the current assertions are already implemented/reconciled (including [PR #1870](https://github.com/JM-Brun/llm-lab/pull/1870)). [#416](https://github.com/JM-Brun/llm-lab/issues/416) now owns the remaining human validation of the concept graph's tactile interaction, not relation semantics.

These issues have narrower and more mature scopes than the general pedagogical proposal in this document. The present document supplies the conceptual framing and the audit of learner-facing material; it does not supersede their source review, ontology decisions, or experiment ownership. Reuse their evidence and decisions when the corresponding work resumes. Do not create a duplicate issue for activation patching or circuit validation.


### Bilingual Deepen integration

A compact bilingual Deepen page has been drafted at `site/fr/causal-inference.qmd` and `site/en/causal-inference.qmd`, and linked from the existing Deepen maps under “Scale and research questions”. It introduces potential outcomes, causal DAG assumptions, confounding, interventions, identification assumptions, and bounded LLM examples. It deliberately does not expand the existing probability, causal-masking, experimental-evaluation, or attention lessons.

The new terms remain source-local for now. The existing `causal-mask` concept is not repurposed, and no new canonical concepts or relation types are added until cross-page reuse justifies promotion.

### Detailed source review and worked example

The first targeted source review is now recorded in [the causal-inference foundations dossier](source-reviews/causal-inference-foundations-2026-12.md). Two sources are registered with source-scoped extractions:

- Brady Neal, *Introduction to Causal Inference from a Machine Learning Perspective* (course lecture notes snapshot dated 2020-12-17): selected as the primary ML-facing progression from potential outcomes through causal graphs and SCMs.
- Pearl, Glymour and Jewell, *Causal Inference in Statistics: A Primer* (2016): selected as a complementary reference for Simpson's paradox, graph structures, d-separation and interventions. Access is partial; the UCLA site exposes chapter previews and selected materials.

Hernán and Robins, *Causal Inference: What If*, remains a recommended optional reference for study design and longitudinal confounding, but is not part of the first extraction. The latest online version can change without a documented revision history, and a 2024 snapshot was used only for a targeted contents-level review.

The dossier includes a fully specified three-variable SCM where the observational contrast is 3.8 while the interventional contrast is 2. This gives a small, reproducible example of confounding; it is synthetic and its assumptions are explicit. No canonical causal concepts or relations have been added.

### Foundational source-catalogue audit

A targeted audit of the 192 records currently in `data/sources.yml` found no source record whose primary subject is general statistical causal inference. In particular, the catalogue does not yet contain a dedicated source record for causal DAGs and confounding, structural causal models, potential outcomes, intervention/identification, or counterfactual reasoning.

There are already related but non-substitutable records:

- `chan-causal-scrubbing-2022`: a model-internal method for testing mechanistic interpretability hypotheses through resampling. It belongs to the existing circuit-method workstream.
- `marks-sparse-feature-circuits-2025`: a study of sparse feature circuits and model-internal causal graphs. It is not a general introduction to causal inference.
- Sources/pages about causal attention or causal masking concern autoregressive information flow, not statistical causal inference.

This is a catalogue-level gap, not evidence that no relevant material appears incidentally in any other source. The targeted scan searched the canonical records for the foundational topics above; source contents still need to be inspected before any scan-status or integration claim is made.

A focused follow-up now owns this gap: [#2088 — build the foundational causal-inference layer](https://github.com/JM-Brun/llm-lab/issues/2088). Its scope is source review, minimal concept mapping and a compact bilingual Deepen proposal. It explicitly does not reopen the circuit-method audit in #1232/#1239 or concept integration in #1240.

### Initial source candidates

The following sources are complementary candidates, not yet ingested or validated for LLM Lab:

| Source | Potential contribution | Caution / role |
|---|---|---|
| Brady Neal, [Introduction to Causal Inference from a Machine Learning Perspective](https://www.bradyneal.com/causal-inference-course) | A progression explicitly aimed at ML learners: potential outcomes, graphical models, SCMs, adjustment, identification, confounding, counterfactuals and causal discovery. | The online textbook is a draft and the course page dates from 2020; pin the exact version and inspect the relevant chapters rather than treating the entire course as one source snapshot. |
| Pearl, Glymour & Jewell, [Causal Inference in Statistics: A Primer](https://bayes.cs.ucla.edu/PRIMER/) | Compact mathematical treatment of graphs, SCMs, interventions, adjustment and counterfactual reasoning. | The publisher/UCLA pages expose front matter, contents and chapter previews; record precisely what is accessible. Do not imply that a full-text scan was completed if only previews are available. |
| Hernán & Robins, [Causal Inference: What If](https://miguelhernan.org/whatifbook) | Freely available treatment with a complementary potential-outcomes and study-design framing; includes code and data. | The online book is continuously revised and its authors warn that corrections may not be documented. Record the accessed edition/date and exact chapters inspected. |

The initial pedagogical choice should be a small complementary core, not a three-book survey. Neal is a strong candidate for the ML-facing teaching spine; Pearl et al. can support precise graph/SCM terminology; Hernán and Robins can provide the counterfactual and study-design perspective. Final selection belongs to #2088 after inspection.


### Audit conclusion

LLM Lab is not starting from zero:

- The attention lesson already contains a mathematically careful warning against interpreting attention weights as causal importance.
- Its interactive toy lab already uses the language and structure of intervention, making it a natural pedagogical bridge.
- The causal-masking lesson already explains a different, architectural meaning of *causal* and includes a prefix-invariance test.
- The limits and evaluation pages already establish that objectives and scores do not, by themselves, justify broad claims.

The main gap is therefore **not another explanation of causal masking or another attention-weight disclaimer**. It is a method for moving from a hypothesis about a model mechanism to a controlled intervention on a trained model, with a well-defined behavioral outcome, controls, replications, and appropriately bounded conclusions. A second gap is foundational causal inference for data-generating processes (DAGs, confounding, interventions, identification, and counterfactuals).

The audit supports a staged approach: reuse the existing attention lab; introduce causal-inference foundations in an optional Deepen treatment; then add one model-internal intervention experiment only when a small implementation and reproducible evaluation are available. No existing core page needs to be rewritten for this purpose.

## 7. Suggested learning progression

A future Deepen sequence could introduce causal reasoning from general foundations toward LLM-specific investigations. This is a **content proposal**, not an approved new route or a request to add nine pages immediately.

| Step | Topic | Learning outcome |
|---|---|---|
| 1 | Association, prediction, and causation | Explain why predictive association does not establish a causal effect |
| 2 | Causal DAGs | Represent assumptions and identify paths, confounders, mediators, and colliders |
| 3 | Structural causal models | Express mechanisms with structural equations and exogenous variables |
| 4 | Observation and intervention | Distinguish conditional distributions from interventional distributions |
| 5 | Identification and adjustment | Understand when a causal effect can be identified under stated assumptions |
| 6 | Counterfactual reasoning | Distinguish counterfactual questions from ordinary conditional prediction |
| 7 | Causal questions in ML | Apply the framework to dataset bias, shortcuts, robustness, and evaluation |
| 8 | Interventions in neural networks | Understand ablation, activation patching, and their limitations |
| 9 | Causal analysis of LLM behavior | Design a bounded experiment on a model mechanism or behavior |

The sequence should be adapted to existing pages and domains after an audit. Avoid duplicating existing material on probability, statistics, attention, causal masking, training, or interpretability. A short introductory treatment can be linked from existing pages before a full Deepen sequence is justified.

## 8. A first practical LLM Lab experiment

A useful first experiment is a **bounded activation intervention**, not an attempt to infer a complete causal graph for a Transformer.

Possible design:

- Choose one small, inspectable decoder-only model and a fixed set of input examples.
- Define a target behavior with a measurable outcome, such as the logit difference between a correct continuation and a controlled alternative.
- Record a baseline forward pass.
- Select one layer and one activation site, with the choice motivated by a specific hypothesis.
- Apply a clearly specified ablation or activation replacement.
- Compare the outcome with the baseline and with a control intervention.
- Repeat over contrasting inputs and, where relevant, random seeds.
- Report whether the observation supports, weakens, or leaves the hypothesis unresolved.

This experiment should be added only when its implementation can expose the relevant activations cleanly and testably. Do not add hooks or general-purpose intervention infrastructure solely to support a diagram. Keep the first implementation small and inspectable.

A complementary data-level exercise can use a synthetic structural causal model with a known confounder. It can demonstrate how an observational association differs from an interventional effect without claiming that the synthetic example describes a real LLM training corpus.

## 9. Modeling and documentation rules

Until repeated concrete needs justify a canonical representation, apply these rules:

- Keep causal diagrams local to the investigation or teaching page that needs them.
- Label each edge as an assumption, established mechanism within a specified model, or empirically supported finding; do not use an unlabeled arrow as proof.
- Record the population/system, context, variables, intervention, outcome, and assumptions.
- Link concepts to the existing concept registry and pages; do not create duplicate concept identities.
- Link model operations and intermediate values to the existing computational graph where applicable; do not copy its nodes into a causal registry.
- Keep experiment configurations and results in the existing experiment/report conventions.
- Add a new schema, registry, validator, or graph view only after at least two or three concrete use cases reveal stable shared fields and validation invariants.

This is consistent with the project's one-owner-per-information-kind principle and avoids a speculative graph subsystem.

## 10. Terminology

| Term | Working meaning in this document |
|---|---|
| Causal graph / DAG | Directed graph expressing proposed causal relationships and assumptions; acyclic in the DAG case |
| Structural causal model (SCM) | Variables, structural assignments, and exogenous factors defining a causal model |
| Confounder | A variable that is a common cause of variables whose association is being studied |
| Mediator | A variable on a causal pathway through which an effect is transmitted |
| Collider | A variable caused by two or more variables; conditioning on it can induce an association |
| Intervention | An operation that sets a variable, represented with $do(\cdot)$ notation |
| Counterfactual | An outcome under an alternative condition for a specified unit or situation |
| Ablation | Removal or neutralization of a component or signal for an experiment |
| Activation patching | Replacing an internal activation with a reference activation to test a hypothesized mechanism |
| Mechanistic interpretability | Study of internal computational mechanisms that implement model behaviors |

## 11. References and further reading

The following sources provide complementary foundations. They should be consulted directly before detailed claims or teaching material are derived from them.

### Causal inference

- Brady Neal, [*Introduction to Causal Inference from a Machine Learning Perspective*](https://www.bradyneal.com/causal-inference-course). An ML-oriented course and draft text covering potential outcomes, graphical models, structural causal models, adjustment, identification, confounding, counterfactuals and causal discovery.
- Miguel A. Hernán and James M. Robins, [*Causal Inference: What If*](https://miguelhernan.org/whatifbook). A freely available, continuously revised treatment of causal inference with code and data.
- Judea Pearl, Madelyn Glymour, and Nicholas P. Jewell, [*Causal Inference in Statistics: A Primer*](https://www.wiley.com/en-us/Causal+Inference+in+Statistics%3A+A+Primer-p-9781119186847). A concise introduction to causal diagrams, interventions, and identification.
- Jonas Peters, Dominik Janzing, and Bernhard Schölkopf, [*Elements of Causal Inference: Foundations and Learning Algorithms*](https://mitpress.mit.edu/9780262037310/elements-of-causal-inference/). A mathematical treatment of causal models and learning.
- Judea Pearl and Dana Mackenzie, [*The Book of Why*](https://www.basicbooks.com/titles/judea-pearl/the-book-of-why/9780465097616/). A broader conceptual introduction.

### Mechanistic interpretability

- Nelson Elhage et al., [*A Mathematical Framework for Transformer Circuits*](https://transformer-circuits.pub/2021/framework/index.html). A foundational account of circuit-level analysis in Transformers.
- Anthropic, [*Towards Monosemanticity: Decomposing Language Models With Dictionary Learning*](https://transformer-circuits.pub/2023/monosemantic-features/index.html). An example of studying internal representations; interpretability claims should still be evaluated against causal tests and limitations.
- Neel Nanda, [*A Practical Guide to Mechanistic Interpretability*](https://www.neelnanda.io/mechanistic-interpretability). Practical orientation to hypothesis-driven mechanistic investigation.

The references are starting points, not endorsements of every claim or technique. Any future page should cite the specific result or method it uses and preserve its limitations.

## 12. Non-goals

- Do not equate causal masking with causal inference.
- Do not infer causation from attention weights, correlations, feature visualizations, or a computational DAG alone.
- Do not claim that a model has learned the real-world causal structure merely because it answers some causal questions.
- Do not present activation interventions as proof of a universal or context-independent mechanism.
- Do not create a parallel causal graph registry, generic causal visualization framework, or dedicated workflow at this stage.
- Do not make a new causal sequence a mandatory prerequisite for the existing Understand or Build routes.
- Do not duplicate existing concepts, pages, exercises, or experiment infrastructure.
