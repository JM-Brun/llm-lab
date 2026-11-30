# Source review — Mayank Kejriwal, “Language Models Can Rewrite Their Own Weights”

**Source ID:** `kejriwal-language-models-self-rewriting-2026`  
**Author/creator:** Mayank Kejriwal  
**Publisher:** AI Scientist (Substack)  
**Publication/version:** 28 November 2026; discusses Fan et al., arXiv:2611.21885v2 (18 November 2026)  
**Canonical URL:** https://aiscientist.substack.com/p/language-models-can-rewrite-their  
**Primary research:** https://arxiv.org/abs/2611.21885  
**Review date:** 30 November 2026  
**Source type / language / audience:** Blog commentary / English / advanced learners, practitioners and researchers

## 1. Scope, provenance and scan status

The direct Substack page returned a cache miss. The author-authored article body was available as an indexed full-body result for the exact URL, including the conclusion and one visible discussion comment. The primary paper was inspected through a text-extracted PDF mirror, with its arXiv version/date, abstract, introduction, self-rewriting protocol, selected experimental sections, tables and appendix extracts checked. The official arXiv HTML/PDF page was not directly retrieved in this pass.

| Component | Status | Coverage and evidence | Limitations |
|---|---|---|---|
| Author-authored text | partial | Full indexed article body, opening through conclusion | Direct Substack page unavailable; indexed retrieval rather than direct HTML |
| Figures/media | partial | Figure captions and extracted descriptions available in the paper text | Original image bytes not visually inspected; no visual claims beyond text descriptions |
| Code/data | not-inspected | Experimental setup and code-operation descriptions read | No repository, code, dataset or model weights inspected or executed |
| Comments/community | partial | One visible reader comment captured separately | Full thread and replies not inspected |
| Linked resources | partial | Primary paper identified and text-extracted PDF mirror inspected | Other references and supplementary resources not exhaustively audited |
| Metadata/version | partial | Substack date and arXiv v2 date visible in indexed records | Direct publisher metadata not independently retrieved |
| Licence/reuse rights | unknown | No licence evidence established | Text and figure reuse rights unknown; link-only |

**Overall status:** `partially-scanned`. Textual coverage is substantial, but direct article retrieval, original figure assets, code/data, the full discussion and reuse rights remain unresolved. The paper's experiments were not independently reproduced.

## 2. Atomic contribution inventory

Structured extraction: [`data/extractions/kejriwal-language-models-self-rewriting-2026.yml`](../../data/extractions/kejriwal-language-models-self-rewriting-2026.yml).

| Item | Contribution | Evidence confidence | Novelty / complementarity | Disposition |
|---|---|---|---|---|
| self-rewriting-setting | Model directly edits its own weights without gradients or an optimizer | well-supported | High / high | case-study |
| paired-evaluation | Matched tests, reserved-practice gate and held-out evaluation | well-supported | Moderate / high | integrate-by-reference |
| activation-direction-edit | Hidden-state contrast motivates a small layer-8 weight intervention | well-supported | High / high | case-study |
| eight-session-result | 57.2% → 63.8% on 490 held-out problems; +6.6 points | well-supported | High / moderate | case-study |
| model-scale-comparison | 2B/4B/9B/27B results under one family and setup | context-dependent | High / high | defer generalization |
| damaged-copy-repair | Planted matrix fault diagnosed and partly repaired | well-supported | High / high | case-study |
| cross-modal-transfer | Text-derived repair transfers to six unseen image benchmarks | context-dependent | High / high | case-study |
| recursive-self-improvement-limit | Sessions restart from original weights; no recursive loop tested | well-supported | Moderate / high | clarify |
| evaluation-objective-comment | Reader asks who defines “better” | unverified | Moderate / high | defer |

The reader comment is a separate voice, not an author or paper claim.

## 3. Technical assessment

### What the work demonstrates

The paper defines **self-rewriting** as a model receiving access to its own weight tensors, graded practice answers and the ability to run itself, then writing weight changes through its own reasoning without gradient computation or an optimizer.

The distinction from ordinary training is specific: the model still runs forward passes to inspect behavior and compare candidate edits, but it does not calculate gradients or run an optimizer. A short Python operation writes values into named tensors. The persistent change is therefore in the weights, rather than only in a prompt or request-time harness.

The 27B Qwen3.5 experiments include two distinct forms of intervention:

1. **Editing an undamaged model.** In the first protocol, the model compares hidden states from completed and token-truncated answers, constructs a direction from their difference and weakens its projection in two output matrices of layer 8. The held-out result rises from 57.2% to 58.3% (+1.1 points, p = 0.038).
2. **The larger result in the second protocol.** Of eight sessions, three submit an edit and five withdraw. Session 8 raises the time-step bias by 0.5 in all 48 linear-attention layers. On 490 held-out problems with eight answers each, accuracy rises from 57.2% to 63.8% (+6.6 percentage points, p < 10⁻⁵). This is not the same intervention as the layer-8 direction edit.

The paper also tests repair on a deliberately damaged copy. Eight rows of a layer-30 MLP output matrix are overwritten with extreme noise. The model identifies a 1397× largest-to-median outlier and submits a clipping rule. The broad repair raises accuracy on 200 held-out text problems from 0% to 33%; clipping only the identified matrix yields 55%, showing that the submitted repair also modified healthy matrices unnecessarily.

The text-derived repair is then tested on six image benchmarks not used during repair: pooled accuracy rises from 7.3% to 70.2%, compared with 84.3% for the undamaged model. On ScreenSpot-v2, the scores are 0%, 89% and 93%, respectively. This is recovery toward the healthy baseline, not performance above it.

### Claims requiring qualification

- **“It keeps getting better” is not a cumulative recursive loop.** Each session starts from the original weights; a submitted edit replaces the currently deployed edit, while a withdrawal leaves the model unchanged. No improved checkpoint is fed into a further self-editing session.
- **The size comparison is narrow.** It covers 2B, 4B, 9B and 27B models from one family and a limited number of sessions. It does not establish a universal size threshold or scaling law.
- **The repair task is deliberately favorable to diagnosis.** The corruption is artificial and creates a conspicuous matrix outlier. The result does not establish repair of arbitrary natural faults.
- **The image result is pooled.** The aggregate does not imply equal recovery on every benchmark, and the repaired model remains below the undamaged baseline.
- **No new knowledge or general skill acquisition is demonstrated.** The clearest result is removal of a failure mode that prevented the model from using capabilities it already exhibited in completed answers.
- **Gradient-free does not mean cost-free.** The method still spends computation on diagnosis, code execution and repeated forward-pass tests. The reported gain avoids an additional per-answer inference cost after the edit is installed, but the editing session itself is computational work.
- **The evaluation defines “better”.** The reader comment usefully asks who chooses the task, metric, token budget and acceptance threshold. This is a question for critical evaluation, not an empirical result of the paper.

The paper itself recommends that model-generated edits be evaluated for safety and confirmed by a person before use.

## 4. Source-local knowledge model

The extraction reconstructs the following process:

```text
Original weights + graded practice evidence
                  |
                  v
          Model diagnosis
                  |
          optional hidden-state
              inspection
                  |
                  v
        Candidate weight edit
                  |
                  v
       Paired forward-pass tests
                  |
          submit or withdraw
                  |
                  v
       Fixed held-out evaluation
```

A separate repair experiment begins from a deliberately damaged copy and attempts to identify and repair a parameter fault.

This is an editorial reconstruction of the experimental protocol, not a formal graph supplied by the authors. It is not the LLM Lab canonical computational graph: the graph describes a research workflow around an existing model, not the ordinary next-token forward pass.

## 5. Source teaching route

The article's narrative proceeds from the meaning of changing a model, to the headline 27B result, to the controlled editing setup, the model's diagnosis and failed interventions, the comparison across model sizes, the damaged-copy repair, transfer to image tasks and the limits of recursive self-improvement.

Its strongest teaching move is to show failed edits and withdrawals. It makes experimental discipline—not merely tensor access—the central challenge. It is not a tutorial: it does not derive the matrix operations, teach paired statistical tests or provide a reproducible implementation.

## 6. Differential comparison with LLM Lab

| Learner question | Existing project treatment | Contribution and decision |
|---|---|---|
| What changes when parameters are updated? | [Gradients](../../site/fr/gradients.qmd) and [Post-training](../../site/fr/post-training.qmd) teach gradient-based optimizer updates and distinguish them from context changes | Link as an advanced exception/case; do not redefine gradient-based training |
| How do we know an edit improved a model? | Existing evaluation concepts and the Deepen research map cover held-out evaluation and empirical claims | The paired-test / withdrawal story is a useful research case, but not enough for a new general lesson |
| What do hidden states reveal? | Existing representation and interpretability material covers internal representations at a broader level | Layer-8 intervention is a specific example of activation-informed parameter editing; retain as a case |
| What does scale establish? | The Deepen map distinguishes empirical capability claims from universal conclusions | Retain the four-size comparison with its one-family limitation |
| Does this demonstrate recursive self-improvement? | Existing emergence and capability discussions emphasize measurement and interpretation | Explicitly state that repeated sessions restart from original weights; no recursive loop is shown |

### Destination and depth

The source is linked from the bilingual **Deepen → Scale and research questions** section. This is the appropriate current home: the contribution is an advanced, model-specific research case, not a core prerequisite.

The article also links conceptually to the core Gradients and Post-training lessons, but those pages should not absorb the research details. No dedicated page is created from one commentary and one paper case. A future page or source collection would need additional primary work on model editing, activation interventions, parameter repair and evaluation protocols.

## 7. Integration decision

**Implemented:** a short bilingual reference entry in the Deepen research map, linking first to the primary paper and then to Kejriwal's commentary.

**Intentionally unchanged:**
- `data/concepts.yml`: no new canonical concept. Existing `gradient`, `parameter-update`, `held-out-evaluation`, `operational-competence` and `emergent-ability` provide sufficient anchors for this single case.
- `data/computational-graph.yml`: no new edge. The paper's editing protocol is not part of the ordinary forward-pass/scoring/training computation.
- `data/guided-route.yml` and Build path: no new prerequisite or milestone. This is optional research depth.
- Core bilingual lessons: no content copied into the main route.

No source figure is reused; rights remain unknown.

## 8. Visual assets and rights

The paper's figures are described in the text-extracted PDF, but the original image assets were not retrieved and visually inspected. Their exact asset provenance, creator-specific metadata and reuse rights remain unresolved. No figure is embedded, traced or reconstructed.

## 9. Validation evidence

Pending repository validation on the PR branch:
- source catalogue and extraction schema checks;
- source ID, locator and concept-reference validation;
- bilingual Deepen page checks and link validation;
- Quarto render for the two changed Deepen pages.

No experiment was reproduced, no model weights were run and no visual asset was inspected.

## 10. Open questions and next actions

1. Reopen the direct Substack page when its HTML is retrievable and compare the indexed body with the live version.
2. Inspect the official arXiv source and supplementary material; verify any discrepancy between the commentary and paper.
3. Inspect the original figures as image bytes only if a future visual integration is proposed.
4. If more primary sources accumulate, create one multi-source dossier for model editing / self-rewriting rather than adding separate unconnected case pages.
5. For any future experiment, define the objective, evaluation set, safety checks, rollback path and human approval gate before considering parameter edits.
