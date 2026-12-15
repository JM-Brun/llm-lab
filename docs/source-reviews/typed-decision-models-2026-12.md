# Typed-decision models — source extraction report

**Date:** 2026-12-15  
**Phase:** A — source registration and extraction only  
**Tracking issue:** [LLM Lab #2310](https://github.com/JM-Brun/llm-lab/issues/2310)

## Scope and status

Two distinct works have been registered: the DAIR.AI article requested through LinkedIn, and the primary research paper to which it refers. They are linked by provenance but are not treated as independent empirical evidence.

No learner-facing page, canonical concept, concept relation, guided route, Build path, or computational-graph record is changed in this phase.

## Source inspection

| Source | Identity/version | Inspected | Status |
|---|---|---|---|
| DAIR.AI, *Analyzing Architecture Designs in Decision Models* | LinkedIn Pulse post; author-controlled Substack mirror | LinkedIn title/URL, indexed opening summary and DAIR.AI newsletter archive; opening framing cross-checked against the paper | Partial |
| Rastogi & Saravia, *Small Heads, Strong Decisions* | arXiv:2611.15592 v5, 2026-12-01 | arXiv metadata and selected PDF text sections, equations and tables through a third-party PDF mirror | Partial |

### Access and rights limitations

- The LinkedIn article body was not directly retrievable. The DAIR.AI mirror could not be opened directly in the current reader; only indexed content was available. Its archive lists the article on 9 December 2026, but the exact LinkedIn timestamp was not independently verified.
- The paper's canonical arXiv record identifies the work and version. The inspected PDF text came from a third-party mirror because direct PDF access was unavailable. The paper's figures were not visually audited; text-extracted captions and diagram descriptions do not count as visual inspection.
- Appendices and supplementary material, code, model artifacts and datasets were not exhaustively inspected or independently reproduced.
- No text, figure, code or data reuse licence was established. Keep text and figures link-only unless rights are verified separately.

## Extraction inventory

### DAIR.AI article

Two source-grounded items were retained from the accessible opening summary:

1. Definition and problem framing for typed-decision models.
2. The motivating design question: how to allocate effort between backbone, prompt regime and readout complexity.

A partial source-local graph and route are recorded in the extraction YAML. They describe only the accessible opening summary; they must not be mistaken for a reconstruction of the complete article.

### Primary paper

Twelve items were extracted with section/table/equation locators:

1. Typed-decision problem formulation.
2. Independent axes: prompt regime and readout taxonomy.
3. Cosine-head scoring mechanism.
4. Post-hoc temperature calibration.
5. Controlled five-readout comparison on Qwen3-0.6B.
6. Joint-prompt accuracy and compute trade-off.
7. Pretraining prior induced by answer-code labels.
8. Causal versus bidirectional attention ablation.
9. Projection-width and backbone-scaling results.
10. Question-order sensitivity in the joint causal prompt.
11. 27B benchmark results and their distinct training scope.
12. Absence of a matched generation-plus-JSON-parsing baseline in the controlled comparison.

The empirical results remain scoped to the paper's models, data, recipes, hardware and benchmark versions. The 25.8 question-order result is a subscore of coherence JevBench, not the overall score. The 27B results use a larger training mix and are not the same experiment as the controlled Qwen3-0.6B readout comparison.

## Cross-source evidence boundary

The DAIR.AI article is an author-authored explanatory summary of the same study. It can provide framing and an accessible entry point, but it does not independently corroborate the paper's measurements. Technical and quantitative claims should cite the primary paper.

The paper's controlled comparison evaluates readout designs and prompt regimes under a shared protocol. Its §7 leaderboard comparison includes external systems that generate text before answering, but those systems are not a matched baseline with the same backbone, data, training recipe and evaluation protocol. A direct comparison against generation followed by JSON/tool-call parsing therefore remains an open experiment.

## Architectural interpretation for Phase B

The typed-decision readout reuses a language-model backbone and its contextual representations, then scores a finite task-specific option set. This is an alternate output interface, not a replacement for the autoregressive next-token distribution and not a modification to the canonical shared computational spine.

The relevant distinctions to preserve are:

- backbone representations versus task-specific readout;
- vocabulary logits versus option logits;
- softmax normalization versus empirical calibration;
- probability distribution versus downstream decision rule;
- joint prompt efficiency versus causal question-order dependence.

The extraction does not authorize a new canonical concept, a computational-graph edge, a guided-route stage or a Build prerequisite.

## Phase B hand-off

Compare the extracted contributions with the current bilingual logits lesson and its adjacent probability/softmax and calibration explanations. Test the smallest useful option first: a bounded, clearly optional contrast in the existing output-head lesson. Create a separate Deepen resource only if the comparison identifies a durable learner question that cannot be handled cleanly in that subsection.

The no-new-page and bounded-subsection alternatives must be compared explicitly. The main Understand and Build routes remain unchanged unless later evidence justifies otherwise.

## Validation state

- Source identity and extraction-to-source references: authored against the current v1 catalogue contract.
- Item locators and evidence boundaries: recorded at section, equation and table level where inspected.
- Canonical YAML validator, full repository tests, Quarto render and browser/learner review: **not run** in this Phase A pass.
- No GitHub Actions workflow was triggered.


## Phase A validation — completed after the initial hand-off

The initial validation-state paragraph above records what was known when the extraction PR was opened. The completed GitHub checks subsequently established:

- The canonical source-catalogue and extraction validator passed.
- The full test suite passed.
- Python quality, domain, page-metadata, concept-registry and resource-registry checks passed.
- The full Quarto site rendered successfully and the local-link audit passed.
- Secret scanning passed.
- The browser review of learner-facing pages was skipped because Phase A changed no learner-facing pages. No learner-facing or usability claim is inferred from that skipped step.

The extraction PR was merged as [#2312](https://github.com/JM-Brun/llm-lab/pull/2312), merge commit `dfd068fcc2b531dec451717e13517ecfe91753ad`. The CI run is [#11010](https://github.com/JM-Brun/llm-lab/actions/runs/49518049922); the Quarto site run is [#9909](https://github.com/JM-Brun/llm-lab/actions/runs/49518049866).

## Phase B — editorial disposition and bilingual integration

### Accepted integration

Create one optional advanced resource in both languages:

- `site/fr/typed-decision-models.qmd`
- `site/en/typed-decision-models.qmd`

The resource is registered under the existing Deepen architecture/mechanisms domain. It answers a distinct advanced question: how a language-model backbone can score a task-defined finite option set through a specialized readout, and what the resulting probabilities do and do not guarantee.

The integration distinguishes:
- vocabulary logits in `R^V` from task-option logits in `R^{K_j}`;
- the LM-letter readout, which reuses selected vocabulary-head rows, from readouts built from contextual hidden states;
- prompt regime from readout design;
- softmax normalization from empirical calibration;
- type validity, accuracy, calibration and downstream application policy.

The cosine readout is the worked architectural example. The controlled comparison is reported separately for in-domain and held-out sources. Its scope, prompt-port caveat, answer-code prior, backbone-scaling result and missing matched generation-plus-JSON baseline are explicit. The 27B benchmark numbers and the detailed attention-direction ablation are not expanded into this resource.

### Cross-links and route boundary

The new resource is discoverable from the FR/EN Deepen maps and is linked as an optional extension from the existing logits and probabilities lessons. Those lessons retain their existing definitions and suggested routes.

No new canonical concept ID, concept relation, computational-graph node or edge, Understand stage, optional core prerequisite, or Build milestone is introduced. The standard GPT next-token computational spine remains unchanged.

### Item dispositions

The source extraction records now carry explicit item-level dispositions and rationales:
- the two DAIR.AI framing items and the primary paper's definition, readout taxonomy, cosine mechanism, calibration, controlled comparison, prompt-cost comparison, answer-code prior, backbone-scaling component, question-order caveat and missing-baseline finding are retained as a **case study**;
- the detailed causal-versus-bidirectional attention ablation and the quantitative 27B benchmark results are **deferred** from this bounded resource;
- the projection-width sweep is deferred while the backbone-scaling result from the same extraction item is retained.

Both source records are marked `partially-integrated`, not `integrated`: their inspection remains partial and not every extracted item is included. The DAIR.AI article remains a framing source, not independent empirical corroboration of the paper.

### Validation still required for Phase B

The bilingual pages and cross-links have been authored on a separate integration branch. Their technical validation, Quarto render, local-link check and learner-facing review are pending the Phase B pull request. The successful Phase A checks do not validate these new pages.

### Phase B validation incident — generated learning-map ranks

The first Phase B test run exposed two FR/EN generated-map consistency failures. The typed-decision page had been inserted at rank 165, but the subsequent page ranks in the generated fragments had not all been shifted. The two committed fragments now place the new page at rank 165 and shift the following page records by one position. This is a generated-data alignment correction only; the page ordering and guided route are otherwise unchanged. A fresh CI run on the corrected branch head is required before merge. The earlier full-site render and browser audit apply to the preceding head and are not represented as validation of this correction.
