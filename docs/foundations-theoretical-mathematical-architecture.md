# Foundations: theoretical and mathematical architecture

**Status:** approved architectural direction; implementation not started  
**Decision date:** 2026-11-26  
**Scope:** a first-class, bilingual learning component for the mathematical and theoretical foundations of language models  
**Owner:** project architecture; detailed scientific content remains owned by its canonical learning pages

## 1. Decision

LLM Lab will introduce **Foundations — theoretical and mathematical foundations** as a first-class learning component.

It is not merely a subsection of Deepen and it is not a prerequisite gate that every reader must complete before using Understand or Build. It has its own entry point, coherent learning paths, explanatory pages and exercises, while remaining connected to the rest of the lab.

Mathematics is its central pillar. The scope may also include theoretical models and results needed to explain LLMs rigorously: probabilistic modelling, learning theory, neural-network theory, information theory, numerical analysis and the mathematical properties of Transformer architectures.

The component should let a learner move in both directions:

- from an LLM mechanism to the mathematical objects, assumptions, derivations and properties that explain it;
- from a mathematical concept to the LLM components and operations in which it is used.

The aim is not to turn LLM Lab into a general mathematics textbook. Selection and depth must remain motivated by understanding, reconstructing, implementing, evaluating and researching LLMs.

## 2. Why a separate component

The existing learning experience has several complementary purposes:

- **Understand:** build a conceptual explanation of what a model does and why.
- **Build:** reconstruct mechanisms through inspectable implementations and tests.
- **Deepen:** study advanced mechanisms, variants, limitations and research.
- **Practice & experiment:** exercise knowledge and test claims.

Mathematical development is transversal to all of them, but it has a distinct pedagogical purpose: define objects precisely, state assumptions, derive equations, prove or explain properties, analyse limitations, and verify results numerically.

Placing all this material under Deepen would make mathematics look like optional advanced commentary. Making it a separate component gives it a visible identity and its own progression without imposing it as a universal prerequisite.

## 3. Learning contract

A Foundations page should help the reader answer some or all of these questions:

1. What problem or LLM mechanism motivates this mathematical idea?
2. Which mathematical objects are involved, and what do the symbols mean?
3. What are the formal definitions, assumptions and conventions?
4. How is the relevant equation or result derived?
5. What does it mean geometrically, probabilistically, statistically or computationally?
6. What small numerical example makes it concrete?
7. Where does it appear in an LLM, and what does it enable?
8. What are its limits, edge cases, alternative formulations or deeper results?

Use this as a flexible editorial contract, not a mandatory eight-section page template. A page should include only the depth justified by its learning objective. Distinguish definitions, derivations, propositions, proofs, examples, numerical demonstrations and empirical observations. Never present an illustration or a passing test as a proof.

## 4. Subject landscape

The following is an initial taxonomy for discovery and audit, not yet a new controlled registry or a commitment to create every listed page.

### 4.1 Mathematical disciplines

**Linear algebra and geometry**
- Scalars, vectors, vector spaces, bases and dimensions
- Matrices, linear maps and matrix multiplication
- Inner products, projections, norms and distances
- Rank, low-rank structure, eigenvalues and decompositions
- Tensor notation and shape-aware operations

**Probability and statistics**
- Probability spaces, random variables and distributions
- Joint, marginal and conditional distributions
- Independence, expectation, variance and covariance
- Conditional modelling and sequential factorization
- Likelihood, estimation and maximum likelihood
- Sampling and statistical evaluation

**Calculus and differential analysis**
- Functions, composition, limits and derivatives
- Partial derivatives, gradients and Jacobians
- Chain rule and matrix calculus
- Taylor approximation and local sensitivity
- Convexity and curvature where relevant

**Information theory**
- Entropy and conditional entropy
- Cross-entropy and negative log-likelihood
- KL divergence and information gain
- Mutual information
- Coding, compression and perplexity

**Optimization**
- Objectives, constraints and regularization
- Gradient descent, SGD and mini-batch optimization
- Momentum, adaptive methods, Adam and AdamW
- Conditioning, stability and convergence
- Optimization geometry and generalization connections

**Numerical mathematics and scientific computing**
- Floating-point representation and rounding
- Numerical error, conditioning and stability
- Precision formats, quantization and approximation
- Matrix computation and computational cost
- Reproducibility and numerical verification

### 4.2 Theory and mathematical models of LLM components

The subject landscape should also be indexed by the model mechanisms to which the mathematics applies:

- Text, token IDs, discrete sequences and embeddings
- Positional representations and vector geometry
- Hidden states, projections and linear transformations
- Q/K/V, dot products, attention scores, masking and softmax
- Multi-head attention, residual transformations, normalization and MLPs
- Logits and conditional next-token distributions
- Autoregressive factorization, decoding and sampling
- Observed-target scoring, likelihood, NLL and cross-entropy
- Teacher forcing and sequence-level objectives
- Differentiation, backpropagation, gradients and parameter updates
- Optimizers, regularization, generalization and learning dynamics
- Numerical precision, quantization, scaling and efficiency

This second index is an application view, not a second copy of the mathematical subject taxonomy. One mathematical concept may support several mechanisms; one mechanism may depend on several mathematical concepts.

## 5. Relationship with the canonical LLM computation model

The mathematical component must align with the canonical computational spine documented in [canonical-computational-spine.md](canonical-computational-spine.md).

The shared prediction mechanism is:

\[
z_t = f_\theta(x_{<t}), \qquad
p_\theta(\cdot \mid x_{<t}) = \operatorname{softmax}(z_t).
\]

This supports distinct operational branches:

- **Generation:** a decoding policy selects a token from the conditional distribution and feeds it into a later context.
- **Observed-target scoring:** the probability of an observed target is selected to compute target and sequence log-probabilities.
- **Evaluation:** observed-target scoring is applied to held-out data and aggregated into metrics, without updating parameters.
- **Training:** target log-probabilities produce an objective; differentiation computes gradients and an optimizer updates parameters.

The Foundations component should explain the mathematics underlying these branches without flattening them into one linear execution path. In particular, likelihood and loss are not steps in ordinary generation; training and evaluation are not interchangeable; teacher forcing is a context policy; prefill/decode and KV cache describe inference execution.

The component should also preserve the Transformer computation boundary: Q/K/V projections occur inside each Transformer block from that block's input hidden states. They do not follow the final contextualized representations.

## 6. Relationship with existing knowledge architecture

Reuse existing canonical sources and relation semantics. Do not create a parallel ontology, graph, curriculum or metadata vocabulary.

| Information | Canonical owner | Foundations responsibility |
|---|---|---|
| Stable concepts, bilingual labels/definitions and typed semantic relations | `data/concepts.yml` | Add or refine mathematical concepts only after an inventory and concept-level review |
| Controlled domains and concept-domain membership | `data/domains.yml` | Reuse existing domains initially; propose a domain change only with a demonstrated classification need |
| Published learning content | `site/**/*.qmd` | Own the mathematical explanations and derivations in canonical pages |
| Page identity, language, level, destination and editorial metadata | Page-map metadata, governed by `docs/page-metadata-schema.md` | Classify Foundations pages using existing fields; do not add metadata dimensions casually |
| Curriculum modules and pedagogical prerequisites | `docs/learning-path.md` | Define a Foundations-specific progression only where the curriculum model can represent it without confusing it with computation |
| Reader-facing guided route | `data/guided-route.yml` | Integrate a route only after its scope and ownership are reviewed |
| Computational operations and dataflow | `data/computational-graph.yml` | Link mathematical explanations to the operations they formalize; do not turn mathematical prerequisites into computational edges |
| Implementation artifacts | `data/resources.yml` | Associate concrete notebooks, code and experiments only when they exist and have stable identities |
| Exercises and experiments | Practice & Experiment canonical model and page conventions | Keep substantial exercise collections separate from the main explanatory pages |

The knowledge graph, computational graph, pedagogical curriculum and page-navigation graph remain different models. A mathematical prerequisite is not automatically a computational dependency, semantic generalization or page hierarchy edge.

### Canonical page and concept ownership

A mathematical concept should have one canonical concept identity and one authoritative explanatory home at the appropriate level. Other pages should provide the context-specific derivation or application required by their learning objective and link to the canonical explanation; they should not reproduce the same general exposition.

Do not create a separate concept solely because the same mathematics appears in another LLM component. Conversely, do not overload a broad concept page with every application: keep the general mathematical treatment and the mechanism-specific application distinct but connected.

## 7. Relationship with the other learning components

- **Understand** introduces the mechanism and its intuition. It may link to a mathematical explanation when formal detail is useful, but should not become dependent on completing a Foundations route.
- **Build** uses the mathematical definitions, dimensions, invariants and numerical properties needed to implement and test the mechanism. Build remains implementation-led.
- **Deepen** explores advanced theory, variants, research results and limitations. Foundations supplies the formal tools; Deepen asks what follows from them and what remains unresolved.
- **Practice & experiment** owns growing exercise collections and practical investigations. Main Foundations pages should link to these rather than accumulating unbounded question banks.
- **Editorial collections** may tell independent stories about mathematical ideas, but must reference canonical Foundations concepts and pages rather than creating competing definitions.

## 8. Suggested learning paths

These are candidate paths to validate against the current curriculum and concept registry:

1. **Mathematics essentials for LLMs:** vectors, matrices, products, norms, functions, probability and derivatives needed to follow the core model.
2. **Mathematics of the Transformer:** embeddings, projections, attention, softmax, residual transformations, normalization and MLPs.
3. **Mathematics of probabilistic prediction and learning:** conditional distributions, likelihood, cross-entropy, sequence objectives, gradients, backpropagation and optimization.
4. **Advanced theory of language models:** approximation and expressivity, generalization, overparameterization, learning dynamics, scaling laws, representation geometry, information and compression.

These are not yet approved route definitions. Their prerequisites, overlaps, entry points, optional branches and expected outcomes must be audited before they are added to `docs/learning-path.md` or the guided-route projection. The fourth path is research-oriented and should not be treated as a prerequisite for building or understanding a small GPT.

## 9. Initial pilot

Do not begin with a large page-production effort. First audit current pages, concepts, resources, exercises and code for mathematical coverage, quality and ownership.

A possible small pilot, subject to that audit, is:

- vectors and matrix operations;
- dot products and similarity;
- conditional probability and probability distributions;
- softmax;
- entropy, cross-entropy and negative log-likelihood;
- derivatives, gradients and the chain rule.

The pilot should test the complete learning contract across different kinds of mathematics. It should include at least one worked derivation, one hand-computable numerical example, one implementation or numerical verification, and links to the relevant LLM mechanisms. Avoid creating a new page where an existing page can be upgraded cleanly.

## 10. Page quality and scientific standards

Foundations content must meet the project's scientific and editorial standards:

- Define notation, tensor shapes, index conventions, domains and assumptions.
- Check dimensional consistency and distinguish scalars, vectors, matrices and higher-rank tensors.
- Derive equations step by step where the derivation is pedagogically important.
- State whether a claim is a definition, identity, proposition, theorem, approximation, heuristic or empirical observation.
- Include counterexamples and boundary cases when they prevent common misconceptions.
- Separate mathematical equivalence from numerical equivalence and implementation convention.
- Use small examples that can be checked independently; provide reproducible code only when it adds value.
- Cite primary or authoritative sources for nontrivial claims and preserve provenance and licensing for reused figures, code and explanations.
- Validate rendered LaTeX in both French and English, including mobile layout.
- Keep translations mathematically equivalent: notation, assumptions, caveats and derivation steps must agree.

## 11. Decisions and non-goals

### Adopted

- Foundations is a first-class component, separate from Deepen.
- Its central focus is mathematics; relevant theoretical models and results may be included.
- It has its own entry point and candidate learning paths.
- It is transversal and linked to Understand, Build, Deepen and Practice & Experiment.
- It reuses canonical concepts, resources, computational relations and page metadata rather than creating parallel systems.
- The work begins with an audit and ontology/relationship design, not mass page creation.

### Not decided yet

- The final public-facing label and French/English navigation wording.
- The physical directory and Quarto navigation structure.
- Whether any existing controlled domain needs to be extended or reclassified.
- The exact route definitions, prerequisites and mapping to the existing curriculum.
- The first pages to create or substantially revise.
- Whether dedicated mathematical exercise pages need a separate index or can use existing Practice conventions.

### Explicit non-goals

- A general-purpose mathematics curriculum unrelated to LLM learning.
- A mandatory mathematics gate before Understand or Build.
- A duplicate concept registry, mathematical graph, page taxonomy or computational graph.
- A second optimizer/training explanation copied across several locations.
- A mass migration or page creation before inventory and dependency analysis.
- A heavyweight ontology, database or workflow framework without a demonstrated need.

## 12. Implementation plan and hand-off

Work in the following order. Update this document as decisions become evidence-backed.

### Phase 1 — Audit existing coverage

- Inventory mathematical explanations, equations, derivations, exercises, code and references in the current bilingual site.
- Inspect `data/concepts.yml`, `data/domains.yml`, `data/resources.yml`, `data/computational-graph.yml`, `docs/learning-path.md` and the guided route.
- Map each relevant concept to its canonical page(s), LLM mechanism(s), implementation/resource(s), and existing exercise(s).
- Identify missing concepts, duplicated explanations, incorrect or underspecified mathematics, broken prerequisites and inconsistent notation.
- Record evidence and confidence; do not infer that a concept is absent merely because its label is missing.

### Phase 2 — Mathematical concept model and relations

- Reuse stable concept IDs where they already exist.
- Propose only missing concepts with clear definitions, scope and bilingual labels.
- Distinguish mathematical prerequisite, generalization, application and implementation relations; use the existing relation vocabulary where semantically valid.
- Keep curriculum prerequisites in the curriculum owner and computation edges in the computational registry.
- Review whether the existing domain model can classify this component without introducing a competing taxonomy.

### Phase 3 — Navigation and curriculum design

- Define the component landing page and its relationship to the site's existing Understand/Build/Deepen/Practice navigation.
- Validate the candidate paths against actual prerequisites and learner goals.
- Decide page destinations, level conventions, FR/EN parity and page-to-page orientation using existing metadata contracts.
- Integrate route projections only after the canonical curriculum decisions are stable.

### Phase 4 — Pilot and validation

- Select a small set of existing pages to improve and only the missing pages needed to test the architecture.
- Validate mathematical correctness independently of code tests.
- Check worked examples, numerical verification, references, rendered equations, bilingual parity, accessibility and mobile behavior.
- Gather evidence that a learner can move between intuition, formalism, implementation and application without unnecessary repetition.

### Phase 5 — Progressive extension

- Extend coverage by demonstrated gaps and dependencies, not by filling a predetermined catalogue.
- Add deeper theoretical material when it supports a clear learning or research objective.
- Keep exercise growth in Practice & Experiment and preserve clear links from each Foundations page.

### Acceptance criteria for the component

The component is ready for public navigation when:

1. It has a clear purpose, entry point and scope in both languages.
2. Its initial inventory and concept relationships have been reviewed.
3. Its learning paths have explicit outcomes and justified prerequisites.
4. Each pilot concept has one canonical identity and a clear content owner.
5. Links to Understand, Build, Deepen and Practice are useful and non-duplicative.
6. Mathematical claims, derivations, examples and notation have been reviewed.
7. FR/EN rendering, navigation, mobile layout and accessibility have been checked.
8. The maintenance workflow identifies where future concepts, pages, exercises and resources belong.

## 13. Session hand-off

**Current state (2026-11-26):** the architectural direction is approved by the project owner. This document records the decision and the proposed model. No Foundations pages, navigation entries, route stages, new mathematical domains or registry migrations are claimed to have been implemented by this decision alone.

**Next action:** perform Phase 1 as a read-only audit. Start with the existing concept registry and current bilingual pages, then inspect the computational graph and curriculum. Return an evidence-backed coverage matrix and a proposed canonical concept/relation delta before changing page content or navigation.

The audit should explicitly reconcile this component with [the information architecture](information-architecture.md), [the learning path](learning-path.md), and [the canonical computational spine](canonical-computational-spine.md). Preserve the project's rule: one canonical owner per kind of information, with reader-facing routes and graphs generated as projections rather than competing sources of truth.


## 14. Phase 1 audit hand-off (2026-11-27)

**Audit status:** source-level inventory and structural checks substantially completed; Phase 1 remains open pending rendered-site inspection and owner review. This section records the current evidence and the remaining work. It does not authorize content, registry, route or navigation changes.

### 14.1 Evidence-backed inventory

The following counts were checked against `main`:

| Item | Verified result |
|---|---:|
| Canonical concepts in `data/concepts.yml` | 125 |
| Concept domains in `data/domains.yml` | 6 |
| Concept-to-resource references | 394 |
| Stable page IDs reconstructed from Quarto sources | 315 |
| Unresolved resource references | 0 |
| Published pages in the learning-map projections | 153 FR + 153 EN |

Resource resolution must follow the actual page identity contract. In particular, `site/<lang>/exercises/<slug>.qmd` maps to the stable ID `<lang>/<slug>-exercises`; treating every resource ID as a direct `site/<id>.qmd` path produces false missing-file reports.

A targeted sample of 42 mathematical/theoretical pages (21 FR/EN pairs) was also inspected:

- all 42 pages exist in the generated learning-map projections;
- the compared `topic`, `type`, `destination`, `level` and `domain` metadata agree across the 21 language pairs;
- local file targets checked in the sample resolve;
- representative anchors were checked against source headings or route-generated fragments;
- the 18 pages not listed directly in `concepts.yml.resources` have editorial relationships or optional-route roles. They are not 18 registry errors and must not be associated mechanically.

The 18 pages are: `attention-score-scaling`, `cosine-similarity`, `embedding-linearity` / `linearite-embeddings`, `entropy-synthesis` / `synthese-entropie`, `experience-information-theory`, `mathematical-foundations`, `queries-keys-values-advanced`, `scaling-laws` and `tensors`.

These results are a targeted audit, not a claim that every mathematical statement on every site page has received a scientific review.

### 14.2 Coverage findings to carry into Phase 2

**Already explained in canonical LLM-oriented pages:** embeddings and contextual representations; Q/K/V and attention operations; categorical next-token distributions; likelihood, log-likelihood, NLL, cross-entropy and entropy; loss, gradients, partial derivatives in the loss calculation, chain rule and backpropagation.

**Still implicit, scattered or lacking a reusable general concept identity in the current inventory:**

- Linear algebra: vector, matrix, vector space, linear transformation, dot product and norm.
- Probability: random variable, general probability distribution, expectation, variance and covariance.
- Differential calculus: function/composition, derivative, partial derivative, Jacobian and chain rule as reusable mathematical concepts.
- Numerical analysis: floating-point representation, rounding, conditioning and general numerical stability.

These are candidate coverage gaps, not yet approved additions to the concept registry. The existing probability and gradient lessons explain LLM applications; they should not be mistaken for complete general introductions to probability theory or differential calculus. The tensors page is a technical reference about shapes and axes, not a general linear-algebra course.

**Specific concept candidate:** `scaling-laws` is the strongest candidate for a canonical concept identity: its page is a `concept-lesson` with an autonomous scientific objective, but the concept registry has no corresponding concept. Its scope and relations to model parameters, data, compute and loss still need a precise definition.

**Do not create automatically:** `tensor` and `cosine-similarity` require a granularity decision. The remaining unassociated pages are mainly deep dives, summaries, experiments or optional reading resources, not evidence of one missing concept per page.

The six existing domains appear sufficient for the pilot. No seventh domain is justified by the current evidence.

### 14.3 Architecture constraints confirmed

- The current page destination vocabulary is `orient`, `understand`, `build`, `deepen`, `practice` and `reference`; it has no `foundations` destination.
- Adding a new destination would require a coordinated change to the metadata contract, validator, learning-map builder/renderers and Quarto navigation/render configuration. Adding only a validator value would be incomplete.
- The current page-map `domain` field has a specific role for Deepen pages; it must not be silently repurposed as a general Foundations subject classification.
- `data/guided-route.yml` is the Understand route, not a generic route registry. Foundations must not be inserted as mandatory Understand stages.
- The concept relation model, pedagogical prerequisites, page graph and computational graph have distinct semantics. Only the existing `prerequisite` relation is currently suitable for directed pedagogical dependencies; mathematical objects must not be represented as computational operations.
- Existing ownership remains in force: #1554 for cross-registry inventory, #416 for concept-relation semantics, #575 for the canonical computational spine, and #1512 for the exercise-page model.

### 14.4 Confirmed source anomalies — defer changes until review

1. `site/fr/exercises-foundations.qmd` and `site/en/exercises-foundations.qmd` contain literal backslash-n sequences in the continuation-links paragraph before exercises 8 and 9.
2. `site/en/likelihood.qmd` contains doubled backslashes in `2^{\\bar{\\ell}}`, while the French source uses `2^{\bar{\ell}}`.
3. `attention-score-scaling` describes its derivation as relying on Gaussian assumptions, while the displayed variance derivation requires independence, centering and unit variance; Gaussianity is used for the simulation. The proof assumptions and simulation choice should be distinguished.

These are source-level findings. Fixes are intentionally deferred until the audit is reviewed and the implementation scope is approved.

### 14.5 Remaining work, in execution order

#### A. Close Phase 1 — rendered and scientific verification

- [ ] Inspect the published HTML for the 42-page sample when the Pages deployment is reachable. Record the deployment/version inspected.
- [ ] Verify rendered equations, equation numbering/references, diagrams and figures, captions, code blocks and cross-language notation.
- [ ] Test representative internal links and anchors in a browser, including route-generated anchors.
- [ ] Inspect responsive layouts at desktop and mobile widths; check horizontal overflow, equation clipping and diagram readability.
- [ ] Perform keyboard navigation and a focused screen-reader/accessibility pass on representative page structures.
- [ ] Review the scientific claims and derivations on the proposed pilot pages, distinguishing formal assumptions from illustrative or simulation choices.
- [ ] Review the coverage matrix and candidate gaps with the project owner. Mark each item as covered, partially covered, intentionally out of scope or approved gap, with source evidence and confidence.

**Exit condition:** the audit records both source-level and rendered-page evidence, and the project owner accepts the coverage findings. A successful Quarto build or metadata CI is necessary but does not satisfy this exit condition by itself.

#### B. Phase 2 — decide the minimal concept and relation delta

- [ ] For each candidate, write a scope statement, definition, bilingual labels, boundaries and LLM use cases before assigning an ID.
- [ ] Review the linear-algebra, probability and differential-calculus clusters for useful prerequisite order without forcing them into one linear course.
- [ ] Decide whether `scaling-laws` merits a canonical concept and define its scope and relations.
- [ ] Decide whether `tensor` and `cosine-similarity` deserve concept identities or remain applications/references.
- [ ] Reuse existing concepts and relation types wherever their semantics fit; coordinate any relation-model change with #416.
- [ ] Confirm domain membership using the six existing domains; coordinate cross-registry consequences with #1554.
- [ ] Keep all mathematical prerequisites out of `data/computational-graph.yml`.

**Exit condition:** a reviewed, minimal concept/relation proposal with no page-per-concept assumption and no duplicate registry.

#### C. Phase 3 — resolve the component/navigation representation

- [ ] Compare two explicit options: a coordinated `destination:foundations` extension, or a Foundations navigation projection that preserves existing destination semantics.
- [ ] For either option, enumerate every affected contract, validator, generator, renderer, navigation entry and bilingual page.
- [ ] Decide how subject/domain classification works without overloading the current Deepen-only page-map field.
- [ ] Define Foundations entry points and path objectives, prerequisites, optional branches and expected outcomes.
- [ ] Keep Foundations independent from the Understand guided route; do not make it a gate before Understand or Build.
- [ ] Coordinate any exercise links and collections with #1512.

**Exit condition:** a minimal architecture decision and migration plan accepted before implementation.

#### D. Phase 4 — pilot before broad rollout

- [ ] Select a small representative pilot from existing pages; prefer upgrading a canonical page over creating a duplicate.
- [ ] Test the learning contract with definitions, stated assumptions, derivations, hand-computable examples, numerical verification and explicit LLM applications.
- [ ] Have mathematical correctness reviewed independently from code/tests.
- [ ] Validate French/English equivalence, rendered LaTeX, links, accessibility and mobile behavior.
- [ ] Keep growing exercise banks in Practice & Experiment, linked from the explanatory pages.

**Exit condition:** the pilot demonstrates that a learner can move between intuition, formalism, implementation and LLM application without unnecessary duplication.

#### E. Phase 5 — progressive extension and maintenance

- [ ] Extend only from demonstrated gaps, learner needs and justified prerequisites.
- [ ] Add advanced theory when a specific learning or research objective warrants it.
- [ ] Document where future concepts, pages, exercises, code artifacts and references should be added.
- [ ] Re-run bilingual, metadata, link, rendered-equation and accessibility checks as part of normal content maintenance.

### 14.6 Current implementation boundary

No lesson page, source anomaly, concept, relation, domain, route, destination, renderer or navigation entry was changed by the Phase 1 audit. The documentation above records findings and work still to be done; it is not an implementation approval.

**Immediate next action:** complete the rendered-page and scientific review in section 14.5.A, then obtain explicit owner acceptance of the coverage matrix before starting the concept delta in Phase 2.



### 14.7 Complementary source-level review (2026-12-08)

This tranche extends the targeted mathematical/theoretical sample review. It is a read-only scientific and ownership audit; it does not authorize page, concept, relation, domain, route, destination or navigation changes.

#### Pages reviewed

| FR / EN page pair | Canonical pedagogical role | Findings | Foundations decision |
|---|---|---|---|
| `synthese-entropie` / `entropy-synthesis` | Practice-facing synthesis sheet | Correctly distinguishes predictive entropy over the full next-token distribution from the surprisal of the observed token; connects likelihood, one-hot cross-entropy, loss, perplexity and ideal coding lengths. It preserves the caveat that ideal code lengths do not by themselves establish practical compression. | Keep as a revision/synthesis projection; no separate concept or duplicate Foundations lesson. |
| `experience-information-theory` (FR/EN) | Practice / reproducible experiment | Covers Shannon entropy, cross-entropy, KL, predictive \(\\mathcal V\\)-information, entropy rate and the distinction between attention-row KL-to-uniform and context–key mutual information. The page explicitly bounds the experiments to synthetic distributions and finite predictor families, not trained-LLM evidence. | Keep as an experiment; do not move its extensions into Understand or create a parallel theory page. |
| `queries-keys-values-advanced` (FR/EN) | Deepen / Transformer formalization | Matrix and per-position Q/K/V projections have compatible shapes. The displayed gradients through \(O=AV\), row-wise softmax, scaled scores and projection matrices are dimensionally consistent for the standard attention case. MQA/GQA sharing is distinguished from parameter tying. | Keep as an applied Transformer deep dive; it is not a general linear-algebra or differential-calculus course. |

#### Scientific checks

- **Entropy synthesis:** \(H(p)=\\mathbb E_{X\\sim p}[-\\log p(X)]\) is used consistently. The sheet does not equate low entropy with truth or the presence of a predictive distribution with an implemented entropy coder.
- **Predictive \(\\mathcal V\\)-information:** the definitions \(H_{\\mathcal V}(Y\\mid X)=\\inf_{f\\in\\mathcal V}\\mathbb E[-\\log f_X(Y)]\) and \(I_{\\mathcal V}(X\\to Y)=H_{\\mathcal V}(Y\\mid\\varnothing)-H_{\\mathcal V}(Y\\mid X)\) are coherent. The optional-ignorance explanation matches Xu et al. (ICLR 2020): the family must permit a predictor to ignore its side information, which ensures non-negativity at population level. The finite-family implementation validates constant versions of every output distribution; its tests cover correlated, independent, constant-only and invalid-family cases. Scripts/tests were inspected statically, not executed.
- **XOR example:** two independent uniform bits determine their XOR, so the Shannon mutual information is one bit. A constant-only predictive family cannot exploit the dependency, whereas a family containing the XOR rule can. This illustrates the difference between statistical dependency and predictability under a restricted model family.
- **Entropy rate:** for the specified symmetric four-state Markov chain, the stationary marginal is uniform and has entropy two bits per symbol; every transition row has the same entropy, so the entropy rate is the conditional transition entropy and is lower. The page correctly distinguishes this asymptotic source benchmark from finite zlib output, including container overhead.
- **Attention-row KL:** the repeated-row example has positive KL to uniform but zero context–key mutual information. The identity for mutual information correctly uses the marginal key distribution as the KL reference. The page appropriately warns that attention weights are not automatically calibrated conditional probabilities.
- **Q/K/V:** with \(Q=XW_Q\), \(K=XW_K\), \(V=XW_V\), \(S=QK^\\top/\\sqrt{d_k}+M\), \(A=\\operatorname{softmax}(S)\), and \(O=AV\), the stated matrix gradient chain is consistent. The page explains that a dot product depends on both vector norms and angle, and is not generally cosine similarity.

#### Boundaries and unresolved items

- The FR/EN versions preserve the same mathematical claims and limitations; differences in examples and wording are localization, not a substantive divergence.
- The information-theory scripts and unit tests were inspected as source. No runtime execution, Quarto build, deployed HTML inspection, keyboard test, responsive test or accessibility-tree inspection is claimed by this tranche.
- The Q/K/V advanced page describes MQA/GQA sharing qualitatively; it does not settle the explicit \(H_q/H_{kv}\) notation and head-dimension convention tracked in #2127.
- The separate audit of the canonical output-probability pages is already recorded in #2145; this tranche does not count it as a new page review.
- No new mathematical concept, relation, domain, page, destination or route is justified by these three page groups.

**Phase 1 remains open.** Published-page inspection of the 42-page sample and explicit owner acceptance of the coverage matrix remain mandatory. The source-level review above is additional evidence, not a substitute for either gate.



### 14.8 Numerical representation and scaling-law pages — supplementary source review (2026-12-08)

This supplementary review checks two additional bilingual source groups. It does not expand the original 42-file published-page sample: the quantization lesson is explicitly marked `status:planned` and is absent from `site/_quarto.yml`'s render list. It is therefore a source/draft audit, not a published-page inspection.

#### Quantization — `quantization` FR/EN (planned deep dive)

**Scientific checks**

- The affine quantization/dequantization pair is coherent: integer code by rounding, zero-point offset and clipping; reconstruction uses the scale and zero-point. The symmetric example fixes the zero-point to zero and deliberately uses the code range `[-7, 7]`, leaving `-8` in the two's-complement representation unused. The page explicitly states that this is a pedagogical convention, not a universal INT4 format.
- The worked values produce codes `[-5, -2, 1, 4, 7]`, reconstructions `[-1.0, -0.4, 0.2, 0.8, 1.4]`, MAE `0.106`, MSE `0.02414`, and maximum absolute error `0.33`. These values were independently recalculated from the source vector and scale.
- The counterfactual scale `1.73 / 7` gives MAE approximately `0.0703`; the page correctly warns that selecting the threshold from the evaluation vector is not an independent calibration protocol.
- The PyTorch snippet is consistent with the displayed calculation. Its use of int8 storage for 4-bit codes is explicitly disclosed; it does not claim to implement packed INT4, a checkpoint format or an optimized kernel.
- The distinctions between weight-only and weight/activation precision, PTQ and QAT, weight checkpoint and KV-cache budgets, and representation format versus runtime kernel are important and correctly separated. The claims about GPTQ, AWQ and SmoothQuant are scoped as distinct methods/configurations.
- The text correctly avoids equating a small local reconstruction error with a small end-to-end model-output change, and does not promise a speedup proportional to bit-width reduction.

**Registry and lifecycle finding**

- A canonical concept `quantization` already exists in `data/concepts.yml`, with bilingual definitions and membership in `inference-efficiency`; it is related to `model-compression`. It must not be proposed as a new concept.
- Its current concept resources are the computational-complexity and compression-revision pages, not this quantization deep dive. This is a potential future page-to-concept association decision, not an approved registry edit.
- The lesson's FR/EN page metadata consistently says `status:planned`, and the page is absent from the Quarto render list. Preserve this distinction: it is not part of the published 42-file review and should not be described as a published page.
- The page covers one important application of reduced numerical precision; it does not provide a general treatment of floating-point representation, rounding error, conditioning or numerical stability.

**Decision:** retain the existing `quantization` concept identity. Keep this page as a planned applied deep dive; do not create a second concept or claim it closes the general numerical-analysis gap.

#### Scaling laws — `scaling-laws` FR/EN

- The bilingual pages share the same central scope and power-law illustration `L(N) ≈ L∞ + aN^(-α)`. Both explicitly state that the expression is illustrative, that (N) is one possible scale variable, and that actual studies consider several variables, correction terms and restricted validity domains.
- The pages distinguish parameter count, data and compute; they avoid treating parameter count as a sufficient measure of model quality or a universal definition of an LLM. They also distinguish a scaling law from an empirical correlation between predictive compression and benchmark performance.
- The claims about compute-optimal allocation are appropriately qualified as protocol-dependent. The linked internal review of Porian et al. (NeurIPS 2024) records a bounded inspection of equations 1–4, model grid, corpora, held-out evaluation, IsoFLOP fitting, bootstrap uncertainty and the main methodological comparisons. It explicitly notes that the authors' code was not run and that fitted confidence intervals do not capture all model-specification or transfer uncertainty.
- The Huang et al. compression result is correctly labelled a complementary empirical signal, not a scaling law or causal result. The existing source review records the 31-model/12-benchmark setup and preserves the distinction between predictive/statistical compression and model compression.
- The FR and EN lesson bodies are substantively aligned. No mathematical contradiction was identified in the displayed power-law expression or in the stated limits.

**Registry finding and decision**

- No canonical `scaling-laws` concept identity or equivalent scale-law concept was found in `data/concepts.yml`; the page is a bilingual `concept-lesson` with a distinct objective and the source catalogue already links the Porian record to both language pages.
- This strengthens the earlier finding that `scaling-laws` is the strongest candidate for a concept identity. It is still a Phase 2 candidate, not an approved addition: scope should distinguish empirical scaling relations, compute-optimal allocation and broader scale research, without turning a single power-law equation into the concept.
- The current lesson is an advanced overview, not a derivation of all compute-optimal laws. The detailed Porian fit belongs to its existing research story/source review rather than being duplicated wholesale here.

#### Updated coverage interpretation

| Candidate area | What this tranche establishes | Remaining gap |
|---|---|---|
| Quantization | Applied quantization is covered by an existing canonical concept and a planned bilingual deep dive; the worked example is numerically consistent. | General numerical analysis (floating-point representation, rounding, conditioning, stability) remains distinct and is not closed by quantization. |
| Scaling laws | A bilingual advanced lesson and linked, bounded research evidence exist; the lesson carefully qualifies empirical scope. | A stable concept identity remains a Phase 2 decision; the concept must not collapse into one empirical formula or one compute-allocation recipe. |

No learner-facing source, concept registry, relation, domain, route, destination or navigation file was changed. No browser rendering, Quarto build or runtime execution is claimed.



### 14.9 Provisional coverage matrix — synthesis of reviewed source evidence (2026-12-08)

This matrix consolidates the audited pages and registry evidence. It is deliberately a **source-level provisional matrix**, not the Phase 1 acceptance matrix. At the time of this 2026-12-08 audit, the deployed HTML review and owner acceptance were still missing; the subsequent closure is recorded in §14.11. “Covered” below always names the scope in which coverage holds; it must not be read as proof of a complete general-mathematics course.

| Mathematical area / object | Evidence in current lessons and references | General mathematical treatment | LLM-specific treatment | Canonical ownership / registry state | Provisional status | Confidence |
|---|---|---|---|---|---|---|
| Vectors, matrices, vector spaces, linear maps | `embedding-space`, `language-representation`, `tensors`, `queries-keys-values-advanced` | No reusable general definition or concept identity was found for vector, matrix, vector space or linear transformation. | Embedding tables, lookup outputs, residual states and learned projections are explained with shapes and operations. | Applied owners are the relevant embedding and attention lessons; no generic concept IDs. | Partially covered — application strong, general formalization missing. | High for the inspected pages; medium for corpus-wide completeness. |
| Dot product, norm, cosine geometry | `scaled-dot-product-attention`, `attention-score-scaling`, `cosine-similarity`, `embedding-linearity` | No reusable general definition or concept identity was found for dot product or norm. | `cosine-similarity` explicitly treats dot product, vector norms, normalization, zero-vector edge cases and ranking equivalence for normalized vectors; attention uses dot products in score computation. | The cosine lesson remains the applied owner; no generic dot-product/norm identity found. | Partially covered — the operations are explicitly taught in context; broader inner-product-space structure is not. | High for the inspected pages. |
| Tensor shapes and axes | `tensors`, `embedding-space`, `language-representation`, Build references | General tensor algebra is not the page's declared purpose. | Rank, axes, broadcasting, shapes and model-specific tensors are treated as an implementation reference. | `tensors` is a technical reference; no generic tensor concept identity was confirmed. | Covered for implementation orientation; general theory intentionally outside current scope. | High. |
| Categorical and conditional probability | `probabilities`, `language-modeling-math`, `mathematical-foundations`, `likelihood` | Generic random variables and probability theory are not developed as a full standalone course. | Categorical next-token distributions, conditional probabilities, autoregressive factorization, likelihood and scoring are explicitly explained. | Existing LLM-specific probability concepts/pages remain canonical; generic random-variable identity not found. | Covered for the LLM predictive/scoring contract; partially covered in general probability. | High. |
| Expectation, variance, covariance, independence | `attention-score-scaling`, `experience-information-theory` | No reusable general identities for expectation, variance or covariance were found in the inspected concept registry. | `attention-score-scaling` explicitly derives the variance of a query–key dot product under zero-mean, unit-variance and independence assumptions, and identifies covariance terms when dimension-pairs are dependent. | No generic moment concepts; the attention deep dive owns this local derivation. | Partially covered — explicit local derivation, but no coherent general statistics treatment. | High for the inspected derivations. |
| Entropy, cross-entropy, KL, surprisal, perplexity | `entropy`, `cross-entropy`, `likelihood`, `loss`, `entropy-synthesis`, `experience-information-theory` | The information-theory objects have reusable concept identities and substantial formal definitions. | Predictive entropy, observed surprisal, one-hot NLL, cross-entropy, KL, sequence likelihood and perplexity are connected without collapsing their meanings. | Existing concepts and canonical lesson owners; synthesis and experiment remain projections/practice. | Covered in the LLM-relevant scope; avoid duplicate general pages. | High. |
| Derivative, partial derivative, Jacobian, chain rule, gradient | `gradients`, `cross-entropy`, `queries-keys-values-advanced`, `training-loop`, `exercises-foundations` | Generic function/composition, derivative and Jacobian identities were not found as reusable concepts. | The `gradients` lesson explicitly teaches partial derivatives and the chain rule; the Foundations exercises introduce a concrete Jacobian and compute a Jacobian–vector product. Logit derivatives, masking, parameter gradients and attention-matrix gradients are applied. | `gradient` exists but does not substitute for generic derivative/Jacobian identities. | Partially covered — core operations and one Jacobian application are taught; general multivariable calculus remains limited. | High for the inspected pages and exercises. |
| Optimization and optimizer dynamics | `training-loop`, `scaling-laws`, the quadratic-stability exercise and advanced references | A general optimization treatment (conditioning, convergence, stochasticity and optimizer dynamics) is not established by the current Understand material. | The loop separates loss, gradient and parameter update; optimizer comparisons and compute-allocation research are available as optional depth. | Existing `optimizer` and `parameter-update` concepts; no separate Foundations course/route. | Partially covered — enough to understand the training loop, not a general optimization curriculum. | Medium–high. |
| Finite differences and numerical gradient checks | `gradients`, `exercises/gradients`, `exercises-foundations` | No dedicated general numerical-differentiation concept or standalone exercise was identified. | The gradient lesson explains finite-difference verification, epsilon choice, deterministic functions, precision and absolute/relative tolerances; exercises discuss discrepancies with analytical gradients. | The gradient lesson owns the method; Practice & Experiment owns the exercise collection. | Method covered; a dedicated practice exercise remains a bounded practice gap, not a missing explanation. | High for the inspected sources. |
| Floating-point arithmetic, rounding, conditioning, numerical stability | `probabilities`, `exercises-foundations`, `quantization` (planned), implementation references | No general floating-point or numerical-analysis lesson/concept set was identified in the inspected registry. | Stable softmax/log-softmax and log-sum-exp are applied to explain and avoid exponential overflow. The planned quantization page treats reduced-precision representation but is not a general numerical-analysis lesson. | `quantization` concept already exists; its planned deep dive is not rendered and is not associated with that concept yet. | Applied numerical stability is covered; general floating-point formats, rounding-error propagation, conditioning and forward/backward stability remain candidate gaps. | Medium — broader source inventory required before declaring exhaustive absence. |
| Quantization and model compression | `compression-revision`, `llm-computational-complexity`, planned `quantization` deep dive | Not a substitute for floating-point arithmetic or numerical analysis. | PTQ/QAT, weight-only and weight/activation precision, calibration, clipping, granularity and runtime caveats are covered in the planned page. | Existing `quantization` and `model-compression` concepts in `inference-efficiency`. | Concept covered; page is planned, not a published learner destination. | High for concept identity and draft content. |
| Scaling laws and compute-optimal allocation | `scaling-laws`, Day 22 research story, Porian source review | Empirical power-law fitting is explained with scope and transfer caveats; not a general mathematical theory of scaling. | Parameters/data/compute trade-offs, empirical loss trends and limits of universal extrapolation are covered. | No `scaling-laws` concept identity found; Porian source record is linked to both language pages. | Lesson covered; canonical concept identity is a Phase 2 candidate, not approved. | High for page scope; medium for concept boundary. |

#### What this matrix does and does not establish

1. **The main distinction is not “present versus absent”.** Most foundational objects are used and explained in an LLM-specific setting. The recurring gap is a reusable general definition and concept identity, not a complete lack of teaching.
2. **Existing concepts must be reused.** In particular, `quantization`, `entropy`, `cross-entropy`, `kl-divergence`, `gradient`, `optimizer` and `parameter-update` already exist. The remaining generic mathematical identities must not be added by duplicating these applied concepts.
3. **No domain expansion is supported.** The current six domains still suffice for the reviewed content. A future Foundations component can be a pedagogical projection across existing concepts/pages rather than a seventh subject taxonomy.
4. **No page-per-concept rule follows.** The matrix identifies ownership gaps and candidate boundaries; it does not prescribe one new page per row.
5. **Confidence is scoped.** High confidence means the cited sources were inspected and the stated claim is supported. It does not mean every site page or deployed rendering was exhaustively reviewed.

#### Phase 1 decisions at the time of this audit (historical snapshot; superseded by §14.11)

- At the time of this audit, obtain manual published-page evidence for the 42-file sample (HTML version, formulas, figures, links, responsive behavior, keyboard and accessibility).
- At the time of this audit, review and accept this matrix with the project owner, explicitly marking each row as covered, partially covered, intentionally out of scope or approved gap. The later acceptance is recorded in #1732 and summarized in §14.11.
- The intended gate was to begin Phase 2 only after that acceptance, by defining the minimum reusable general concepts and relations. The accepted delta and its delivery status are recorded in §14.11.



### 14.10 Exercise-layer and mathematical-prerequisite audit (2026-12-08)

This tranche rechecks the boundary between the main Understand lessons, worked exercises, bilingual revision material and engineering notes. It corrects overly binary readings of the provisional matrix: a mathematical object may be explicitly taught in one derivation or exercise without having a reusable general definition, a canonical concept identity or a dedicated lesson.

#### Evidence in the current bilingual sources

| Area | Explicit evidence | Correct interpretation |
|---|---|---|
| Probability | \`probabilities\` / \`probabilites\` defines a categorical distribution over the vocabulary, conditional on the prefix, and distinguishes normalization, calibration and factual truth. Exercises compare conditional probabilities with marginal frequencies. | Strong LLM-specific probability treatment. The inspected material does not develop probability spaces, general random variables or a general distribution theory as a coherent sequence. |
| Expectation and variance | \`attention-score-scaling\` / its FR counterpart derives the variance of a query–key dot product under zero-mean, unit-variance and independence assumptions. It explicitly identifies covariance terms that would appear if dimension-pairs were dependent. | These are genuinely used and derived, not merely named. The treatment remains local to the attention scaling argument; it is not a general statistics lesson. |
| Dot product and norm | \`cosine-similarity\` / \`similarite-cosinus\` discusses dot product, vector norms, normalization, zero-vector edge cases and the equality of dot product and cosine rankings for normalized vectors. The embedding-space pages introduce vectors as objects in vector space. | Applied vector geometry is more explicit than the earlier matrix wording suggested. General vector spaces, bases, linear maps and inner-product-space structure are still not established as a reusable mathematical sequence. |
| Derivatives and chain rule | \`gradients\` / \`gradients\` introduces the parameter gradient as partial derivatives, explains backpropagation through the chain rule, and discusses vector/tensor shapes of derivatives. The bilingual exercise collection introduces a concrete Jacobian \(J=\partial z/\partial\theta\) and computes \(J^\top g\). | Partial derivatives and the chain rule are central lesson content; a Jacobian is explicitly introduced in a worked exercise. This is stronger than “not covered”, but does not amount to a general multivariable-calculus treatment or a canonical Jacobian concept. |
| Finite differences | The gradient lesson derives a numerical verification procedure and discusses the choice of \(\epsilon\), deterministic functions, precision and absolute/relative tolerances. The gradient exercises explain possible disagreement between analytical and numerical gradients. | Numerical differentiation is already taught as a verification technique. The Foundations exercise collection itself notes that a dedicated finite-difference exercise remains to be built; this is a practice gap, not an absence of the method from the lesson. |
| Floating-point stability | The probability lesson mentions stable softmax/log-softmax. The bilingual Foundations exercise collection asks why direct exponentiation can overflow and works through stable log-sum-exp/log-softmax. | A concrete floating-point failure mode and stabilization technique are covered. General floating-point formats, rounding-error propagation, conditioning and backward/forward stability remain outside the inspected treatment. |
| Linear algebra and tensors | \`embedding-space\`, \`tensors\`, Q/K/V lessons and exercises teach embedding-table shapes, batch/sequence/vocabulary axes, head reshaping, projections and matrix products. | Strong operational fluency for LLM tensor algebra. The sources do not constitute a general course on vector spaces, linear maps, rank, bases or matrix decompositions. |

#### Corrections to the provisional coverage matrix

1. **Expectation, variance and independence:** change the evidence description from “implicit mathematical use” to “explicit local derivation under stated assumptions”. Keep the general-statistics gap, but do not describe the concepts as absent from teaching.
2. **Derivative, partial derivative, Jacobian and chain rule:** record partial derivatives and chain rule as explicitly taught in the core gradient lesson; record the Jacobian as explicitly introduced and applied in a worked Foundations exercise. The remaining gap is general formalization and breadth, not first exposure.
3. **Floating-point arithmetic:** record stable softmax/log-softmax and log-sum-exp overflow as an existing applied numerical-stability treatment. Do not equate this with a general numerical-analysis curriculum.
4. **Dot product and norm:** record the cosine-similarity lesson as an applied treatment of both. The generic gap concerns broader linear-algebra structure, not the absence of these operations.
5. **Probability:** retain the distinction between the well-developed categorical/conditional next-token contract and general probability theory. A marginal-frequency exercise is not, by itself, a general random-variable curriculum.
6. **Finite differences:** distinguish the existing method explanation from the still-missing dedicated practice exercise. Do not label the method itself missing.

#### Pedagogical implication

The current curriculum already follows a useful pattern: introduce a mathematical object where it becomes necessary to understand an LLM mechanism, then deepen it through a worked exercise. A future Foundations component should preserve that contextual motivation while adding reusable definitions only where they materially improve transfer between mechanisms.

This does **not** imply a page per primitive. A compact, cross-linked treatment may be sufficient for several related objects. The appropriate unit of addition should be determined after the Phase 1 acceptance matrix, by identifying which general definitions or assumptions repeatedly have to be reconstructed by learners.

No page, concept, relation, domain, route, destination, renderer, navigation entry or learner-facing source was changed in this audit tranche. At that time, the 42-page published HTML review and explicit owner acceptance remained outstanding; Phase 1 was then open. The subsequent Phase 1 closure and its precise scope are recorded in §14.11.

### 14.11 Phase 1 closure and current decision status (2026-12-09)

This update supersedes the provisional status statements in §14.9 ("Phase 1 decisions still required") and the final paragraph of §14.10. Those passages are retained as historical audit snapshots, but they no longer describe the current project state.

**Phase 1 — coverage audit: accepted and closed.** Issue [#1732](https://github.com/JM-Brun/llm-lab/issues/1732) records owner acceptance on 2026-12-09 after the coverage inventory and static inspection of 50 published HTML pages. This acceptance does not claim that every page has passed a visual MathJax review or a complete manual mobile, keyboard and screen-reader audit. Those residual checks remain with their relevant page/accessibility work; they are not a reason to reopen Phase 1.

**Phase 2 — minimal concept delta: approved, implementation pending delivery.** The accepted delta is implemented on [PR #2182](https://github.com/JM-Brun/llm-lab/pull/2182), adding `dot-product`, `cosine-similarity` and `scaling-laws`, plus the two approved `part-of` relations. The PR is still open and unmerged. Its Python/domain checks and Quarto render passed, but the test suite reported 903 passed and two failures: the French and English tracked interactive-map fragments are stale and must be regenerated with the canonical `site/tools/build_learning_map.py` generator. The generated fragments must not be edited by hand. Until that regeneration is committed and CI is green, Phase 2 is not delivered and issue #2178 remains open.

**Phase 3A — curriculum and navigation design: in review.** Issue [#2183](https://github.com/JM-Brun/llm-lab/issues/2183) owns the design. The curriculum proposal is recorded in [PR #2189](https://github.com/JM-Brun/llm-lab/pull/2189), currently a draft. It specifies two independent pilot modules (linear algebra/geometry and probability/statistics), two LLM application tracks, a conditional calculus branch and deferred advanced topics. It does not implement the Foundations destination, navigation or lesson pages.

**Phase 3B and Phase 4 remain gated.** Do not implement the new destination/navigation before Phase 2 is delivered and 3A is accepted. Do not create the pilot lessons before the 3B destination contract and implementation are validated. The existing `mathematical-foundations` page remains an LLM-specific synthesis in Deepen; it is not the general Foundations curriculum.

The architecture decision remains unchanged: Foundations is a first-class destination, distinct from Deepen, and is not a prerequisite for Understand or Build. `docs/learning-path.md` is the canonical narrative curriculum; `data/guided-route.yml` remains exclusively the Understand route. No additional route registry, graph or domain is authorized by this status update.

