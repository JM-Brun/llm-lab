# Page-group audit pilot — 2026-11-06

> **Lifecycle (2026-12-02) :** ce pilote a servi à calibrer la skill `.agents/skills/page-group-audit/`. Ses principes méthodologiques — rôles core/optional/branch/context, distinction entre appartenance et séquence, transitions typées, comparaison sémantique FR/EN et traçabilité des preuves — sont désormais intégrés à cette skill. La décision B-01 sur l'approfondissement du scaling a été vérifiée le 2026-11-09. Les tableaux d'actions et observations ci-dessous sont des traces du pilote, pas un backlog courant ; les appartenances actuelles relèvent de `data/guided-route.yml` et des métadonnées PAGE-MAP.

**Repository:** JM-Brun/llm-lab  
**Baseline:** main, inspected 2026-11-06  
**Method:** first application of the page-group-audit skill, followed by calibration recommendations.

> This is a pedagogical and information-architecture audit, not a full scientific peer review. Page bodies, page-map metadata, guided-route data, curriculum documentation and Quarto configuration were inspected. Rendered-browser and learner usability testing were not performed.

## 1. Executive synthesis

The pilot confirms that LLM Lab contains several different kinds of page relationships that must not be collapsed into one generic notion of a group:

- a core learning sequence;
- optional depth branches;
- a conceptual family whose members have different reader-facing destinations;
- a Build dependency branch related to, but distinct from, the conceptual inference sequence.

The strongest conclusion is not that all pages should look alike. It is that their roles and transitions must be legible while preserving the distinct purposes of Understand, Build, Deepen and Practice.

Three follow-ups emerged:

1. Decide whether the attention-score-scaling deep dive should be exposed among the optional resources of the computation stage.
2. Keep the conceptual text/tokenization route distinct from the G1b corpus-preparation Build branch, while making the hand-off discoverable.
3. Model group membership by role (core, optional, branch, context), not as a flat list that accidentally implies a linear sequence.

These are documented recommendations, not changes to canonical page content or route data.

## 2. Group A — Text input and tokenization family

### Scope and membership

**Group model:** concept family plus cross-destination companion.

**Core conceptual pages**
- site/fr/text-data.qmd — overview of the text-to-model-input pipeline.
- site/fr/tokenization-strategies.qmd — core comparison of segmentation strategies.

**Optional depth pages**
- site/fr/unicode-text.qmd — Unicode code points, UTF-8 bytes and normalization.
- site/fr/tokenizer-design-evaluation.qmd — tokenizer design, measurement, evaluation and multilingual effects.

**Build companion, not a core learning step**
- site/fr/corpus-preparation.qmd — provenance, filtering, deduplication, splits, tokenizer fitting/freezing and hand-off to training examples.

**Context/boundary pages:** site/fr/embedding-space.qmd and site/fr/training-examples.qmd.

EN counterparts exist under site/en/ for all five group pages. This establishes counterpart existence, not complete semantic translation parity.

### Intended reader journey

The Understand route is:

text-data → tokenization-strategies → embedding-space

Unicode is optional technical depth below the overview. Tokenizer design/evaluation is optional advanced depth alongside the strategy lesson. Corpus preparation belongs to Build: it uses shared text/tokenization foundations to prepare training data, but it is not the next conceptual step after tokenization.

Evidence:
- data/guided-route.yml, stage text-input: text-data and tokenization-strategies are core; unicode-text and tokenizer-design-evaluation are optional.
- docs/learning-path.md: Unicode/UTF-8 is optional technical depth; corpus preparation and training-example construction form a separate G1b → G2 branch.
- site/fr/text-data.qmd distinguishes prompt encoding from training-corpus preparation and delegates specialist details.
- site/fr/corpus-preparation.qmd is a guided-build page under build-path.

### Assessment

**Verdict: coherent, with a well-designed branch boundary.**

The five pages are not a five-step sequence. They comprise two core pages, two optional deep dives and one Build companion. A flat sequence would create a false prerequisite chain and imply that corpus engineering is required to understand inference.

### Findings

| ID | Priority | Scope | Evidence and impact | Recommendation |
|---|---|---|---|---|
| A-01 | P1 | Group/navigation | The curriculum separates the conceptual route and Build branch, but a flat five-page inventory can imply one sequence. | Mark every member core, optional, branch or context. State separately whether membership implies sequence. |
| A-02 | Verified / no defect | Transition | Both FR and EN text-data pages link to corpus-preparation and distinguish prompt encoding from corpus preparation. | No change required; retain the existing explicit hand-off. |
| A-03 | Observation | Bilingual | FR and EN counterparts exist. File existence does not prove equivalent scope, examples or navigation. | Compare metadata, route membership, headings, examples and key transitions in future bilingual audits. |

### What is working

- The guided route places Unicode and tokenizer evaluation in optional resources, not core pages.
- text-data delegates specialist content rather than teaching Unicode, algorithms, corpus governance and embeddings in full.
- Corpus preparation remains Build and connects to training examples.
- Page scopes support complementary explanations.

### Acceptance checks

- The text-input stage remains two core pages and two optional resources.
- Corpus preparation remains in Build and is not made a mandatory Understand prerequisite.
- The conceptual-to-Build hand-off states the different reader goal.
- FR/EN parity is checked semantically before claiming equivalence.

## 3. Group B — Core pedagogical computation route

### Scope and membership

**Group model:** guided-route stage with a transition to the next stage.

**Core pages**
1. site/fr/transformer.qmd
2. site/fr/queries-keys-values.qmd
3. site/fr/scaled-dot-product-attention.qmd
4. site/fr/causal-masking.qmd

**Optional advanced pages**
- site/fr/cross-attention.qmd
- site/fr/attention-score-scaling.qmd

**Downstream context:** site/fr/logits.qmd.

### Intended reader journey

Transformer overview → Q/K/V projections → scaled dot-product attention → causal masking → logits.

This is a conceptual sequence, not the order of implementation dependencies. It does not require the learner to study multi-head attention or every advanced architecture before understanding core computation.

### Transition analysis

| Transition | Established by previous page | Assumed by next page | Assessment |
|---|---|---|---|
| Transformer → Q/K/V | A GPT forward pass contains Transformer blocks and self-attention. | Learned projections inside self-attention. | Strong: Q/K/V explicitly refers back to the Transformer overview. |
| Q/K/V → scaled attention | Roles and shapes of Q, K and V. | Matrix products, softmax and weighted aggregation. | Strong: the next page owns the calculation deliberately excluded from Q/K/V. |
| Scaled attention → causal mask | Scores become normalized weights and aggregate values. | Where a mask constrains attention scores. | Strong: the attention page delegates the temporal constraint. |
| Causal mask → logits | Future positions are excluded in an autoregressive pass. | The network state is transformed into vocabulary scores. | Acceptable: the Transformer overview covers the full forward pass; a short bridge may help, but a new mandatory page is not justified. |

### Assessment

**Verdict: coherent core sequence with a small optional-depth coverage gap.**

The page-map contracts are aligned: each page names what it covers and delegates the next operation. The sequence connects attention computation to the autoregressive constraint and then to output scores.

### Findings

| ID | Priority | Scope | Evidence and impact | Recommendation |
|---|---|---|---|---|
| B-01 | Implemented / verified (2026-11-09) | Guided route/depth | The current `data/guided-route.yml` lists `fr/attention-score-scaling` and `en/attention-score-scaling` in the computation stage's `optional_pages`; the page remains a deep dive linked to scaled dot-product attention. | Preserve as optional depth. No further route or page change is required. |
| B-02 | Verified / no defect | Transition | The FR and EN causal-masking pages contain explicit next-step navigation to logits; page metadata also identifies logits as the next route step. | No additional bridge is justified by the inspected source. |
| B-03 | Observation | Optional depth | Cross-attention belongs to a different architectural setting and should not be inserted into the core decoder-only GPT sequence. | Preserve its optional status and explain its encoder-decoder/multimodal context where linked. |

### What is working

- Core pages have explicit scopes and page-specific outcomes.
- suggested_route.previous/next agrees with the conceptual progression.
- Hierarchy edges describe conceptual containment rather than replacing sequence.
- Scaling and cross-attention have distinct purposes and are not redundant with the core route.

### Acceptance checks

- The four core pages remain the computation-stage core.
- Advanced scaling and cross-attention remain optional, not prerequisites.
- The scaling deep dive is either exposed in the guided route or its exclusion is documented.
- The causal-mask → logits hand-off does not duplicate either page.

## 4. Group C — Transformer architecture and practice family

### Scope and membership

**Group model:** architectural concept family spanning multiple reader-facing destinations.

- site/fr/transformer-architectures.qmd — Understand / optional architecture comparison.
- site/fr/transformer.qmd — Understand / system-level GPT computation overview.
- site/fr/transformer-explainer.qmd — Practice / experiment comparing BERT, GPT-2 and T5 and exploring a GPT-2 visualization.
- site/fr/transformer-block-walkthrough.qmd — Build / code walkthrough of the implemented pre-LN Transformer block.
- site/fr/cross-attention.qmd — Deepen / advanced cross-attention mechanism.

### Intended relationship

These pages share the Transformer subject but do not form one reading sequence:

- architecture comparison answers which broad Transformer configurations exist;
- the system overview answers how a GPT forward pass fits together;
- the experiment asks what can be observed and tested in running implementations or visualizations;
- the code walkthrough explains how this project's block is implemented;
- cross-attention explains how a decoder consults a separate encoder representation.

This is a cross-destination family, not a chapter sequence. Readers may enter from different points depending on whether they want conceptual understanding, implementation, experimentation or advanced depth.

### Assessment

**Verdict: conceptually coherent, intentionally heterogeneous, with a navigation-labeling risk.**

Different page types are an architectural strength when their destinations and purposes are visible. Making the pages uniform or forcing them into one sequence would damage the information architecture.

### Findings

| ID | Priority | Scope | Evidence and impact | Recommendation |
|---|---|---|---|---|
| C-01 | P1 | Group/navigation | The pages occupy Understand, Build, Practice and Deepen. A generic next-page chain would misrepresent the relationship and imply false prerequisites. | Present them as distinct ways to explore the Transformer, with destination labels and task-oriented descriptions. Do not merge them into one linear path. |
| C-02 | P2 | Cross-link | The block walkthrough links to concept pages for Q/K/V, scaled attention and causal masking. This is the correct concept-to-implementation bridge. | Preserve these links and make the direction explicit: concept page for mechanism; walkthrough for this project's executable realization. |
| C-03 | P2 | Scope/entry point | The architecture comparison is optional and distinct from the GPT computation overview. A learner studying decoder-only GPT need not complete BERT/T5 comparison first. | Keep the architecture comparison optional/background; do not make it a prerequisite of the core computation route. |
| C-04 | Observation | Experiment | Transformer Explainer distinguishes visual observation from computational proof and documents interface limitations. | Preserve this epistemic distinction; do not present visualization as a substitute for concept pages or implementation tests. |

### What is working

- The group has different and complementary learning modes.
- Architecture comparison, GPT overview and cross-attention do not compete for the same scope.
- The experiment makes limits of visual evidence explicit.
- The code walkthrough is grounded in a concrete source file and links back to concepts.

### Acceptance checks

- Navigation distinguishes Understand, Build, Practice and Deepen.
- No generic previous/next chain is introduced across this family.
- Concept-to-code links remain useful without duplicating large explanations.
- Experimental observations remain explicitly bounded.

## 5. Group D — Five-page local sequence around attention

### Scope and membership

**Group model:** five-page local reading window, including the downstream hand-off.

1. site/fr/transformer.qmd
2. site/fr/queries-keys-values.qmd
3. site/fr/scaled-dot-product-attention.qmd
4. site/fr/causal-masking.qmd
5. site/fr/logits.qmd

This is five pages total, not five previous and five next. The order is verified against page metadata and the narrative curriculum, not inferred from filenames.

### Assessment

**Verdict: coherent sequence with clear scope hand-offs.**

This is a useful regression case for sequential audits. Each page establishes the conceptual object needed by the next, and each page's scope excludes the main subject of the following page.

### Transition matrix

| From → To | Established | Assumed | Bridge quality | Action |
|---|---|---|---|---|
| Transformer → Q/K/V | Self-attention as a component of the GPT block. | Learned query, key and value projections. | Strong | Preserve the explicit introductory reference. |
| Q/K/V → scaled attention | Roles and shapes of Q, K and V. | Scores, scaling, softmax and aggregation. | Strong | Preserve the deliberate scope boundary. |
| Scaled attention → causal mask | Score/weight/value computation and mask insertion point. | Future positions must be excluded for autoregressive prediction. | Strong | Preserve separate treatment of calculation and causal constraint. |
| Causal mask → logits | Causal restriction on information flow. | The resulting network state is transformed into vocabulary scores. | Adequate | Verify rendered hand-off; add only a short bridge if needed. |

### Findings

| ID | Priority | Scope | Evidence and impact | Recommendation |
|---|---|---|---|---|
| D-01 | Verified / no defect | Transition | The causal-masking page has an explicit next-step card to logits in FR and EN. | No change required; preserve the existing transition. |
| D-02 | Observation | Group boundary | The window does not include probabilities, likelihood or generation. These belong to the next prediction/decoding portion of the route. | Retain the boundary and identify the next stage as context rather than expanding every local window indefinitely. |

### What is working

- The five-page sequence agrees with the computation stage plus the logits hand-off.
- Page metadata provides an explicit route rather than relying on filename sorting.
- Page scopes are complementary and avoid teaching the whole attention mechanism repeatedly.

## 6. Cross-group synthesis

| Recurring issue | Groups | Interpretation | Method consequence |
|---|---|---|---|
| Group membership has different roles | A, B, C | A flat list can falsely imply sequence or mandatory status. | Require a role-aware group map. |
| Several navigation systems coexist | A–D | Site hierarchy, guided stage, suggested route, concept hierarchy and destination answer different questions. | Inspect each relevant projection separately; never treat one as a proxy for another. |
| Relatedness does not imply core-path membership | A–C | A page can be related without being a prerequisite or sequential step. | Record membership role and relation type separately. |
| Bilingual file parity is not semantic parity | A–D | Matching paths do not establish equivalent scope, examples or route membership. | Compare EN/FR content and metadata explicitly, and report confidence. |
| Transition quality depends on page purpose | B–D | Concept-to-concept, concept-to-build and concept-to-experiment transitions need different bridges. | Classify transition types, not only adjacent page pairs. |

## 7. Prioritized action plan

| Priority | Action | Affected sources | Acceptance criterion |
|---|---|---|---|
| P1 | Preserve role-aware group membership in audits and navigation summaries. | Audit skill and future reports | Every member is marked core, optional, branch or context; sequence is stated separately. |
| Verified | Keep attention-score-scaling as an optional computation-stage deep dive in FR and EN. | data/guided-route.yml | Both language IDs are present; it is not promoted to a core prerequisite. |
| Verified | Retain the explicit text-data → corpus-preparation hand-off. | FR/EN text-data pages | Both pages identify corpus preparation as a separate Build concern, not a conceptual inference prerequisite. |
| Verified | Retain the causal-mask → logits next-step navigation. | FR/EN causal-masking and logits | Both language versions expose the next-step link; no extra explanatory paragraph is needed. |
| P2 | Add semantic bilingual parity to the audit procedure. | Audit skill | EN/FR comparison covers metadata, role, examples, scope, links and stage membership, not only file existence. |
| P3 | Reuse these four groups as regression examples for future skill changes. | This report and audit skill | A proposed skill change is checked against all four cases and preserves intentional differences. |

## 8. Iteration log — skill improvements

The initial skill is strong on audit dimensions but underspecifies practical mechanics for repeatable application. The next revision should add:

1. Role-aware membership: core, optional, branch, context, and excluded-but-relevant pages.
2. Scope semantics: distinguish N pages total from N neighbors on each side; do not treat context pages as core findings.
3. Multiple projections: inspect curriculum, guided-route YAML, Build route, Quarto navigation, page metadata route/hierarchy/related edges, and destination tags where relevant.
4. Transition types: concept→concept, concept→deep-dive, concept→build, concept→experiment, and stage→stage.
5. Bilingual parity protocol: compare counterpart existence first, then semantic equivalence; report the two separately.
6. Evidence ledger: every claim must trace to a path, metadata field, rendered element or observed link. Mark unverified rendered behavior unknown.
7. Regression calibration: test new skill versions against at least one sequential group, one route stage, one heterogeneous family, and one group with optional/Build branches.
8. Change control: audits are diagnostic unless implementation is requested; do not silently alter page content or canonical registries.

## 9. Limitations and confidence

- **High confidence:** group roles and route boundaries stated directly in canonical curriculum, guided-route YAML and page-map metadata.
- **Medium confidence:** transition usability inferred from source text and explicit links without a rendered browser walkthrough.
- **Not assessed:** learner comprehension, responsive rendering, keyboard/screen-reader experience, and full semantic parity of all EN/FR page bodies.
- Quarto rendering, metadata validation, link checks and CI were not run for this audit. No candidate action is claimed as implemented.


## 10. Revalidation pass — 2026-11-06

A second, targeted read of the actual transition sections resolved three checks that the first pass had correctly left open:

- **A-02 — verified:** both FR and EN text-data pages explicitly link to their corpus-preparation counterpart and state that corpus preparation has its own canonical page. The French text says that text-data retains only the distinction needed to situate prompt encoding; the English page communicates the same boundary. No additional bridge is required on these pages.
- **B-02 / D-01 — verified:** the French causal-masking page contains an explicit route-navigation card to logits, labelled as the next step. The English counterpart uses the corresponding next-step card. The suggested-route metadata also points to logits. The transition is therefore present in source; a further explanatory sentence is not justified by this audit.
- **Bilingual parity — partially verified:** the text-data boundary and causal-masking → logits navigation were checked in both languages and are semantically aligned in these specific places. This does not establish full semantic parity across all pages in the groups.

**Finding lifecycle correction:** A recommendation phrased as "verify whether X exists" must be closed as verified when the evidence is found. It must not remain in the open action plan as though the project still needs the work. The outstanding action plan is therefore limited to A-01, A-03, B-01, C-01 through C-04 where applicable, and the method-level refinements.


## 11. Revalidation — 2026-11-09

The previously open **B-01** decision is resolved in the current `main` source. `data/guided-route.yml` now exposes `fr/attention-score-scaling` and `en/attention-score-scaling` as optional resources in the computation stage. This matches the page's declared deepening role and its parent relation to scaled dot-product attention. The resource is discoverable from the guided stage without becoming a core lesson or prerequisite.

**Disposition:** B-01 is **Implemented / verified**. No additional configuration, page metadata, generator, or test is justified; the existing route validator already checks the bilingual page references. The historical recommendation is retained above for traceability, while the action plan now records the resolved state.

This revalidation is source-level. It does not claim a new rendered browser review or learner study. Pedagogical effectiveness and transfer remain unmeasured; the existing independent learner pilot remains tracked by [#447](https://github.com/JM-Brun/llm-lab/issues/447).
