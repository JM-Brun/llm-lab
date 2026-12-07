# Causal-inference foundations — source review

**Review date:** 2026-12-04  
**Status:** targeted review; not a complete literature review  
**Owner:** issue [#2088](https://github.com/JM-Brun/llm-lab/issues/2088)  
**Architecture note:** [Causal reasoning and LLM analysis](../causal-reasoning-and-llms.md)

## 1. Decision

Use two complementary sources for the first pedagogical foundation:

1. **Brady Neal, _Introduction to Causal Inference from a Machine Learning Perspective_** as the primary learning sequence. Its course notes move from motivation and potential outcomes to graphical models, structural causal models, interventions and adjustment. The ML-facing framing and minimal prerequisite of basic probability make it a particularly good fit for LLM Lab.
2. **Pearl, Glymour and Jewell, _Causal Inference in Statistics: A Primer_** as a complementary reference for graph structures, d-separation, Simpson's paradox and interventions. Its first chapter and chapter previews offer precise terminology and compact examples.

Do not attempt to ingest both books in full. Retain the source-scoped items needed to design a short Deepen module. The broader _What If_ book by Hernán and Robins remains a valuable optional reference for study design, target-trial thinking and longitudinal confounding, but is not part of this first extraction: it would broaden the scope before the core distinction between association and intervention is established.

## 2. Source inspection and limitations

### Brady Neal

- Source identity: [course page](https://www.bradyneal.com/causal-inference-course); [PDF snapshot dated 2020-12-17](https://www.bradyneal.com/Introduction_to_Causal_Inference-Dec17_2020-Neal.pdf).
- Inspected: course framing and prerequisites; the 132-page PDF preface and table of contents; targeted passages in Chapters 1–4.
- Relevant structure:
  - Chapter 1: motivation, Simpson's paradox, association versus causation.
  - Chapter 2: potential outcomes, the fundamental problem, exchangeability, positivity and consistency.
  - Chapter 3: graph terminology, Bayesian networks, causal graphs, chains, forks, colliders and d-separation.
  - Chapter 4: do-operator, interventional distributions, modularity, truncated factorization, backdoor adjustment and structural causal models.
- Strength: unusually direct bridge between potential outcomes and graphical/structural causal models, presented for ML learners.
- Limitations: this is explicitly course lecture notes/a draft, not a verified final textbook. The snapshot is dated 2020; several later chapters in the contents are marked “Coming Soon”. Bibliographic notes were incomplete in the preface. The review was targeted, not line-by-line.
- Rights: no reproduction permission established; link-only use.

### Pearl, Glymour and Jewell

- Source identity: [UCLA companion page](https://bayes.cs.ucla.edu/PRIMER/); [Wiley bibliographic record](https://www.wiley.com/en-us/causal-inference-in-statistics-a-primer-p-9781119186847).
- Inspected: front matter, preface, table of contents, Chapter 1 PDF, and accessible preview PDFs/material for Chapters 2–4.
- Relevant structure:
  - Chapter 1: statistical and causal models, Simpson's paradox, probability/statistics, graphs and structural causal models.
  - Chapter 2: graphical models, chains, forks, colliders and d-separation.
  - Chapter 3: effects of interventions and do-operator.
  - Chapter 4: the companion site exposes a preview; it was not treated as full-text access.
- Strength: precise causal-graph vocabulary and carefully constructed examples. The primer explicitly links causal assumptions to data rather than treating graph edges as correlations.
- Limitations: the companion site provides previews and selected materials; this review does not claim full-book access. Errata are listed as last revised 2021-08-13.
- Rights: the preview PDFs carry a “please do not distribute without permission” notice; link-only use.

### Hernán and Robins

- Source identity: [What If book page](https://miguelhernan.org/whatifbook); [Harvard-hosted 2024 PDF snapshot](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/04/hernanrobins_WhatIf_26apr24.pdf).
- Inspected: author page describing the book's three-part structure and downloadable code/data; indexed contents for the 2024 snapshot and targeted accessible extracts around graphical representation, confounding and identification versus estimation.
- Relevant structure: causal inference without models; with models; and from complex longitudinal data. The contents include causal diagrams, confounding, selection bias, measurement bias, random variability, identification versus estimation, and later longitudinal methods.
- Strength: complements the graph/SCM approach with explicit causal-question formulation, study design, and the practical limitations of observational evidence.
- Limitations: the author states that the online text may be revised without documenting changes. The currently linked latest PDF was not fully retrievable in this review; the inspected snapshot is dated 2024-04-26. It is not necessary for the first compact module.
- Decision: keep as a recommended reference for a later practice/deepening extension, not a core first-pass extraction.

## 3. Synthesis: minimal learning concepts

| Learning concept | Why it is needed | Primary source support |
|---|---|---|
| Causal question / estimand | Specify what intervention and outcome are being compared before choosing a method. | Neal Ch. 2; Hernán & Robins Ch. 1 |
| Potential outcomes | Define outcomes under alternative treatment assignments and expose the missing-counterfactual problem. | Neal Ch. 2 |
| DAG / causal graph | Make assumptions about direct causes and common causes explicit. | Neal Ch. 3; Pearl et al. Chs. 1–2 |
| Confounder | Explain why observed treatment/outcome association may include a non-causal path. | Neal Chs. 2–3; Pearl et al. Ch. 1 |
| Chain, fork, collider | Understand when conditioning blocks or opens association paths. | Neal Ch. 3; Pearl et al. Ch. 2 |
| SCM | Express a causal model using structural equations and exogenous factors. | Neal Ch. 4; Pearl et al. Ch. 1 |
| Observation vs intervention | Distinguish conditioning from setting a variable through an intervention. | Neal Ch. 4; Pearl et al. Ch. 3 |
| Identification vs estimation | Separate whether the causal quantity follows from assumptions/data from how it is estimated. | Neal Chs. 4–6; Hernán & Robins Ch. 10 |
| Counterfactual | Reason about the unobserved outcome under an alternative treatment for the same unit. | Neal Ch. 2 |

This is a learning crosswalk, not a new canonical concept registry. Existing concept IDs should be reused where applicable; no new canonical concepts or relation types are proposed by this review.

## 4. Worked synthetic example: a confounded treatment

Let \(U\) be a binary baseline factor, \(X\) a binary treatment, and \(Y\) an outcome:

\[
U\sim\operatorname{Bernoulli}(0.5)
\]

\[
P(X=1\mid U=1)=0.8,\qquad P(X=1\mid U=0)=0.2
\]

\[
Y=2X+3U
\]

The causal graph is \(U\rightarrow X\), \(U\rightarrow Y\), and \(X\rightarrow Y\). The factor \(U\) is a common cause of treatment and outcome.

By Bayes' rule:

\[
P(U=1\mid X=1)=0.8,\qquad P(U=1\mid X=0)=0.2.
\]

Thus the observed conditional means are:

\[
E[Y\mid X=1]=2+3(0.8)=4.4
\]

\[
E[Y\mid X=0]=3(0.2)=0.6
\]

and the observational contrast is \(4.4-0.6=3.8\).

Under intervention, the distribution of \(U\) is not changed by setting \(X\):

\[
E[Y\mid do(X=1)]=2+3(0.5)=3.5
\]

\[
E[Y\mid do(X=0)]=3(0.5)=1.5.
\]

The causal contrast is therefore \(3.5-1.5=2\), which is also the individual treatment effect in this additive structural model.

The discrepancy \(3.8\neq2\) is the confounding contribution. This is a deliberately transparent synthetic SCM, not an empirical estimate. Positivity holds because both treatment levels have non-zero probability for both values of \(U\). If \(U\) were observed, adjustment for \(U\) would recover the causal contrast under the stated model, conditional exchangeability given \(U\), positivity and consistency assumptions.

This example is preferable to a vague “correlation is not causation” slogan: the data-generating process, observational contrast and interventional contrast are all inspectable and exactly calculable.

## 5. Proposed compact learning integration

Do not create a long causal-inference track. A single bilingual Deepen module can be structured around one question:

**Why does observing (X=x) differ from setting (X=x)?**

1. Start with a predictive question and an observational contrast.
2. Introduce potential outcomes and the missing-counterfactual problem.
3. Draw the three-node confounding DAG and read the backdoor path.
4. Define (do(X=x)) through the structural model.
5. Calculate the synthetic example above by hand.
6. State the identification assumptions and distinguish identification from estimation.
7. Bridge to LLMs: a dataset shortcut may be predictive because a contextual factor influences both a feature and a label; this is a hypothesis about the data-generating process, not a claim that the model's computational graph is a causal DAG.

Keep collider bias as a short warning/example, not a full d-separation treatment in the first module. Reserve frontdoor adjustment, do-calculus, causal discovery, sensitivity analysis and longitudinal methods for later deepening.

## 6. LLM Lab boundary and use cases

- **Dataset/evaluation:** causal graphs can make assumptions about label generation, selection and shortcut features explicit. They do not prove that a dataset's graph is correct.
- **Training comparisons:** randomized or carefully controlled runs can estimate the effect of a training change on an outcome metric. A causal claim still depends on controlled conditions, replication, metric validity and the scope of the intervention.
- **Mechanistic interpretability:** activation patching and circuit interventions manipulate internal states of a trained model. These are model-internal interventions and should be taught through the existing #1232/#1239/#1240 work, not conflated with population-level causal inference.
- **Architecture:** a Transformer computational graph represents operations and dataflow. It is not automatically a causal model of the external data-generating process.

## 7. Existing concept and page crosswalk

The targeted registry/page audit found the following:

| Existing asset | Current responsibility | Decision for causal inference |
|---|---|---|
| data/concepts.yml: causal-mask | Autoregressive restriction on future-token information flow. | Keep unchanged. It is not statistical causal inference. |
| site/fr/probabilites.qmd / site/en/probabilities.qmd | Softmax, next-token conditional distributions, normalization, calibration and factual interpretation. | Link as a prerequisite/reference only. Do not overload these pages with DAGs or interventions. |
| site/fr/evaluation-experimentale.qmd / site/en/experimental-evaluation.qmd | Practice exercise on estimands, grouping, leakage, selection, average precision, uncertainty and reproducibility. | Link as an applied companion. It is not currently a causal-DAG or identification lesson. |
| site/fr/causal-masking.qmd / English counterpart | Autoregressive masking and prefix invariance. | Preserve its narrow meaning of “causal”. |
| site/fr/scaled-dot-product-attention.qmd / English counterpart | Attention calculation and the limits of interpreting attention weights. | Preserve the warning that attention weights do not establish causal importance. |
| site/fr/llm-limits.qmd / English counterpart | Limits of next-token objectives and evidence about model behavior. | Use as motivation and link target, not as the causal-inference foundation. |
| site/fr/deepen.qmd / English counterpart | Optional deep dives grouped by intellectual question. | Best home for one new, self-contained bilingual page. |

No canonical concept currently represents statistical causal inference, causal DAGs, confounding, potential outcomes, SCMs or interventions. The existing causal-mask is the only direct lexical match and is semantically distinct. The probabilistic-foundations-training domain already covers probabilities, objectives and optimization, but adding every causal term to that domain would not by itself provide the missing conceptual model.

### Integration decision

One concise bilingual Deepen page has now been drafted on PR #2085:

- FR: **Raisonnement causal : des données aux interventions sur les LLM**
- EN: **Causal reasoning: from data to interventions on LLMs**

Place it under the existing **Scale and research questions** section of the Deepen map, where it complements evidence assessment and experimental claims. Do not insert it into the core probabilities page, the causal-masking lesson, or the existing Practice protocol.

The draft follows this sequence:

1. prediction versus a causal question;
2. potential outcomes and the missing-counterfactual problem;
3. a causal DAG as an explicit model of assumptions;
4. confounding, with the three-variable worked SCM in §4;
5. conditioning versus intervention and the \(do\)-operator;
6. identification assumptions: consistency, conditional exchangeability and positivity;
7. bounded LLM applications and the boundary with model-internal interventions.

Keep collider bias as a short caution, not a full d-separation course. Defer frontdoor adjustment, do-calculus, causal discovery, sensitivity analysis, longitudinal methods and a broad survey of causal representation learning.

### Canonical concept decision

Do not add canonical concepts or relations in this first page implementation. Use the terms in the page with source citations and explicit definitions. Reconsider canonical promotion only if a second or third page reuses the same concept definitions or if the existing interpretability workstream requires stable cross-page concept links. This is a deliberate source-local decision, not an assertion that the concepts are unimportant.

## 8. Remaining work: validation and publication gate

The learning content and its integration are drafted. A static repository review has already found and fixed one concrete publication defect: both new pages had `status:published` metadata and were linked from Deepen, but were absent from Quarto's explicit `project.render` list. The French and English pages are now included in `site/_quarto.yml` immediately after their respective Deepen entry points.

### Validation progress (2026-12-04)

Completed by inspection of the PR branch:

- [x] Confirmed both source records use the supported `book` source type; the instructional-source `pedagogical_model` requirement therefore does not apply.
- [x] Confirmed the two extraction files use their matching source IDs, source-prefixed item IDs, and extraction kinds present in `data/source-taxonomy.yml`.
- [x] Confirmed the new pages' declared related-page paths exist in the repository tree.
- [x] Compared the FR/EN page-map tags and related-topic targets; the language pairs are aligned.
- [x] Confirmed each Deepen page has one visible link to its causal-inference page and a matching hierarchy child declaration.
- [x] Fixed the missing Quarto render-list entries in `site/_quarto.yml` (commit `32d4769`).
- [x] Re-synchronized the branch with the three commits added to `main` (#2090 tokenizer refinements, #2091 calendar handoff, and #2092 tokenizer complexity clarifications) using merge commits `68d887b` and `e9a7080`; their changed paths were disjoint from this PR. The branch is up to date with `main` (0 commits behind).

These are static checks against repository contents, not executions of the repository validators. The arithmetic and identification assumptions of the synthetic SCM have also been independently checked by hand. The current execution environment has no local checkout and cannot resolve `github.com`; the attempted clone therefore failed before a working tree could be created. No claim is made that either validator or Quarto has run successfully. On the latest PR head, GitHub reports CI, Quarto, and Secret scanning workflow runs as `skipped`; these are not successful validation results.

### Phase A — repository-level metadata and source integrity

- [ ] Run `uv run python site/tools/check_source_catalogue.py`.
- [ ] Run `uv run python site/tools/check_page_metadata.py`.
- [ ] Confirm the validators pass against the complete branch, including all existing catalogue entries and page relations.
- [x] Confirm each Deepen index references the language-specific page exactly once in its visible content and once in its hierarchy declaration.
- [x] Confirm both new pages are present in `site/_quarto.yml` under `project.render`.
- [ ] Resolve only errors attributable to this change; do not broaden the task into a general catalogue or page-map refactor.

**Exit condition:** both existing validators pass locally, or any unavailable validator and its reason are recorded explicitly. No GitHub Actions run is required for this phase.

### Phase B — rendering and navigation

- [ ] Render the French page with the repository's configured Quarto environment: `quarto render site/fr/causal-inference.qmd`.
- [ ] Render the English page with the same environment: `quarto render site/en/causal-inference.qmd`.
- [ ] Run the existing math-delimiter check: `uv run python site/tools/check_math_delimiters.py site`.
- [ ] Inspect rendered mathematics, the causal DAG/Mermaid block, callouts, notation and responsive layout.
- [ ] Check internal links, source links, language navigation, Deepen parent and related-page navigation in both languages.
- [x] Verify FR/EN equivalence of learning objectives, assumptions, calculations and scope at source level; rendered equivalence remains unverified.

**Exit condition:** both pages render without errors and the rendered output has been visually and semantically inspected. If Quarto or a required dependency is unavailable, record the exact limitation rather than marking the check complete.

### Phase C — mathematical and editorial review

- [x] Independently recompute the synthetic SCM example: Bayes gives `P(U=1|X=1)=0.8` and `P(U=1|X=0)=0.2`; observed means are `4.4` and `0.6` (contrast `3.8`), while intervention means are `3.5` and `1.5` (contrast `2`).0.
- [x] Verify the example's identification assumptions: consistency holds by construction; positivity holds because both treatment probabilities are strictly between 0 and 1 in both `U` strata; conditional exchangeability holds given `U`, which determines the potential outcomes and the treatment assignment mechanism. The page separately distinguishes identification from estimation.
- [x] Ensure the DAG is presented as an explicit modelling assumption, not automatically inferred from observational data.
- [x] Check terminology consistency for association, intervention, potential outcomes, counterfactual, confounding, and causal masking.
- [x] Ensure the LLM examples remain bounded: dataset-generating assumptions, controlled training comparisons, and model-internal interventions are distinct use cases.
- [ ] Check for duplication with existing probability, causal-masking, experimental-evaluation, attention and interpretability lessons; preserve useful information and correct only concrete overlap.

**Exit condition:** no unresolved mathematical inconsistency, misleading causal claim, or material FR/EN divergence remains.

### Phase D — publication decision

- [ ] Review the final diff and confirm that the change remains within the documented scope.
- [ ] Record exact local checks executed and their outcomes in PR #2085; explicitly report unavailable checks.
- [ ] Keep PR #2085 in draft until Phases A–C are complete.
- [ ] Request/perform human review, then mark the PR ready only when the evidence supports publication.
- [ ] Close #2088 only after the accepted changes are merged and publication state is confirmed.

**Exit condition:** reviewable, validated PR; no claim that CI passed unless a CI run actually completed successfully.

### Explicitly out of scope for this completion

- No new causal graph registry, relation type, schema, validator, workflow, or visualization subsystem.
- No canonical concept promotion in this first iteration. Revisit only when repeated cross-page reuse creates a concrete need.
- No full ingestion of Neal, Pearl et al., or Hernán & Robins; the existing source-scope and access limitations remain.
- No expansion into frontdoor adjustment, do-calculus, causal discovery, sensitivity analysis, longitudinal methods, or a full causal-representation-learning survey.
- No duplication of activation patching or circuit-analysis work owned by #1232/#1239/#1240.

The current implementation is a content draft, not yet publication-validated.
