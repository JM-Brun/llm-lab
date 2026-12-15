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

## Additional sources captured — 15 December 2026

Three further sources extend the dossier from an architectural proof-of-concept to implementation, operational evaluation and benchmark robustness. They are complementary, not three independent replications of one protocol.

| Source | Contribution | Inspection boundary |
|---|---|---|
| Jared Palmer, [Kev](https://github.com/jaredpalmer/kev) | Open implementation, Qwen3.5/3.8 backbone, pointer head, question isolation, training recipe, frozen evaluation suites and model cards | README and Kev-9B model card inspected at pinned commit `3293aa87b21a121ea36939f684e740e9d1de9cc6`; implementation and evaluation code not executed |
| Nhu Hoang, [Jev vs. LLMs](https://towardsdatascience.com/jev-vs-llms-when-ai-moves-from-generation-to-decision-making/) | Single-dataset Jev-versus-Qwen comparison, confidence-bin analysis and a negative result for a confidence-based fallback cascade | Canonical TDS page inaccessible; body recovered from indexed syndication copies; reported experiment not reproduced |
| Jim Bennett, [Arize decision-model benchmark](https://arize.com/blog/decision-model-benchmark/) | Cross-vendor comparison on RAGTruth, Phoenix evaluators and agent routing; equivalent-polarity wording stress test | Canonical page inaccessible to direct retrieval; indexed article body and result tables inspected; harness and raw case-level outputs not independently audited |

### 1. Kev: a concrete open implementation

Kev turns the typed-decision interface into a reproducible open implementation. Its current family uses Qwen3.5-0.8B/4B/9B and Qwen3.8-27B. The smaller models use a rank-16 LoRA adapter and a pointer head on a frozen base; the 27B model instead fine-tunes all backbone weights from a post-trained Qwen3.8 release.

The documented readout is not a vocabulary projection. It scores the closing-token hidden state of each option against the final hidden state of the corresponding question, then applies softmax over that question's options. This is a useful concrete bridge from the generic notion of a task-specific readout to an implementable tensor-level design.

A particularly important distinction from the earlier joint-prompt experiments concerns question isolation. The current Qwen3.5/3.8 backbones contain Gated DeltaNet recurrent layers that do not obey ordinary attention masks. Kev therefore evaluates each question as a separate row containing the state and that question. The serving path computes the state once and reuses its cache; the benchmark's simpler forward path repeats the state per question and is reported to match to fp32 rounding. This gives exact question isolation at the row level, but it does not establish invariance to option ordering within a question.

Static code inspection at the pinned Kev revision adds an important qualification to the README summary. Kev distinguishes question isolation from option-order robustness. The current Qwen3.5/3.8 hybrid backbones use independent question rows because their Gated DeltaNet layers cannot honour the packed attention mask; the state prefix is reused by the serving path. Separately, the code offers optional option-order controls: a symmetric permutation-KL training term (`--perm_kl`, default 0) and an `option_isolation` mode that makes option spans permutation-invariant by construction. The latter is disabled by default and is rejected for hybrid Gated DeltaNet backbones. Do not attribute either optional mode to a released checkpoint without inspecting its recorded training arguments.

Kev also makes the training and evaluation pipeline inspectable: cross-entropy over typed options; public datasets plus generated policies and rule structures; separate held-out and transfer suites; manifests and checksums; and reporting of accuracy, Brier score, calibration error, confident errors, selective coverage at a fixed error budget, option-order sensitivity and question isolation. Its README explicitly states that Jev was evaluated only on development splits for the headline new-source comparison, not on the corresponding test split. That distinction must remain visible in any comparison table.

The model cards also show why one should not collapse all performance into a single accuracy figure. Results vary by model size, source family, knowledge burden, context length and calibration procedure. A temperature fitted on held-out data can reduce calibration error and confident errors, but it cannot change the winning option or repair all distribution shifts.

### 2. Towards Data Science: confidence and cascades on Banking77

Nhu Hoang's article reports a comparison on all 3,080 examples in the Banking77 test split, with 77 in-scope intents and no out-of-category examples. Jev 1.13.0 obtains 81.1% accuracy; Qwen3-Coder-Next-80B-A3B obtains 76.4%, with a paired difference of 4.7 percentage points and a reported 95% interval of 3.7–5.7 points.

The comparison is informative but narrow: one English dataset, one Jev version, one Qwen model, one prompt per system, and no unknown-class test. The remote Jev API and locally run Qwen also make the reported latency comparison unsuitable as a clean deployment benchmark. The author reports 245 ms median for Jev and 249 ms for Qwen, but the network and execution environments differ.

The article's most useful contribution is its confidence analysis. It reports ECE 0.097. Of 1,516 cases with a confidence field exactly equal to 1.00, 97.1% were correct—not 100%. The 0.7–0.9 confidence group averaged 0.81 confidence but only 53% accuracy. Confidence therefore cannot be treated as a uniformly reliable ranking or as a guarantee for individual cases.

The cascade experiment is a useful negative result. Routing lower-confidence cases to the tested Qwen fallback reduced total accuracy at every reported threshold. At the exact-1.00 threshold, Qwen fixed 84 Jev errors but introduced 211 errors on cases Jev had answered correctly. A gate can identify a harder subset without identifying a fallback that is competent on that subset. Selective prediction must be evaluated end-to-end, including the fallback and its routing policy.

### 3. Arize: benchmark breadth and wording robustness

Arize compares eight decision models on three distinct tasks:
- RAGTruth hallucination detection: 2,675 rows;
- 13 Phoenix evaluator suites: 655 labelled cases;
- agent tool/skill routing: 52 decisions.

The article separates hosted APIs from local models for latency comparisons and reports accuracy, latency and cost per 1,000 decisions. In its consolidated table, Jev 1.13 obtains 85.5% on RAGTruth, 91.1% on Phoenix and 49/52 routing; Kev 9B obtains 76.8%, 88.7% and 48/52; Clef 27B obtains 85.2%, 91.5% and 50/52. These values are not one common benchmark score: task definitions and denominators differ. Local latency is measured on one MacBook Pro M4 Max and should not be compared directly with hosted API latency. The 52-case routing set is too small to support fine-grained ranking.

The most generalizable diagnostic is the equivalent-polarity test. Arize asks whether every claim is supported, then asks whether a response contains an unsupported claim, using the same 1,338 RAGTruth test rows. A semantically competent model should preserve its ranking under this polarity reversal. Jev, Clef and OpenAI remain close to their original AUCs; Kev 9B falls from 0.85 to 0.54, while Liquid d1 falls from 0.92 to 0.17. This is not a general paraphrase benchmark, but it exposes a serious failure mode: a decision model can be highly accurate under one wording and collapse or invert under a logically equivalent formulation.

The article also discloses a request-format asymmetry for OpenAI Decisions: its API accepted a plain text block with questions, while most other systems received named fields. The authors acknowledge that the chosen serialization could affect the result. The benchmark's tournament structure is useful for communication, but the complete task-specific tables and methodological qualifications are more informative than the bracket outcome.

## Cross-source synthesis and revised evidence boundaries

These sources now support a richer set of claims, with different evidence roles:

1. **Architecture:** Rastogi and Saravia provide the controlled comparison of readout and prompt regimes; Kev provides a public implementation example. The two should not be conflated: the paper's joint-prompt experiments and Kev's row-based question isolation address related but distinct implementations.
2. **Operational comparison:** Hoang and Arize report different task-specific benchmarks. Their accuracy values must not be pooled or treated as replications because datasets, models, prompts, versions, deployment modes and evaluation protocols differ.
3. **Calibration:** Softmax normalization, temperature scaling, confidence ranking, empirical calibration and selective coverage are separate properties. Hoang's Banking77 results show confidence bins can be badly miscalibrated even when a model's top-line accuracy is useful. Kev's model cards show temperature fitting improves selected calibration metrics, but coverage at a fixed error budget remains workload-dependent.
4. **Robustness:** Arize's polarity reversal reveals a failure mode not captured by ordinary held-out accuracy. Kev separately reports option-order sensitivity. These are different invariance tests and should be evaluated separately.
5. **System utility:** A decision model is not a complete decision policy. The application still chooses thresholds, error costs, abstention rules, fallback behavior, human escalation and deterministic checks. Hoang's failed cascade demonstrates that a selective gate can reduce end-to-end performance when the fallback is weaker on the selected cases.
6. **Architecture transparency:** Kev is inspectable as an open repository; Jev remains a black box in Hoang's account. Laya's ModernBERT design is an explanatory example only and must not be attributed to Jev.

### Pedagogical decision

The optional Deepen resource proposed in PR #2314 remains the right destination, but its eventual content should be expanded after this source batch is reviewed. The resource should explain:
- a task-specific option readout using the Kev pointer-head example;
- how question isolation differs between joint causal prompts and independent rows on hybrid attention/DeltaNet backbones;
- how to read accuracy, Brier score, ECE, confident-error rate and selective coverage without conflating them;
- why confidence-based cascades need end-to-end validation;
- why question polarity and option order are separate robustness dimensions;
- why decision-model benchmarks need matched prompts, pinned model versions, explicit OOD/unknown-class cases and comparable execution environments.

Do not turn this source batch into a new core Understand stage or a new branch in the canonical computational spine. The canonical next-token path remains intact; typed decisions are an alternate task-specific readout and application interface. The Build path remains unchanged. The earlier open question about a matched generation-plus-JSON-parsing baseline is still open: none of these three new sources supplies a controlled same-backbone, same-data, same-inference comparison that resolves it.

## Updated validation state

- Three source identities and three extraction files have been added to the Phase A branch.
- Kev is pinned to commit `3293aa87b21a121ea36939f684e740e9d1de9cc6`; the two article records preserve their canonical publisher URLs and explicitly record retrieval limitations.
- No source code, article text, figure or dataset has been copied into the repository.
- The source catalogue validator, full test suite and Quarto render have not yet been run on this new batch.
- No workflow was manually dispatched or rerun.

## Phase B — bilingual Deepen integration (updated after the 15 December source batch)

The bilingual optional resource is now authored at:

- `site/fr/typed-decision-models.qmd`
- `site/en/typed-decision-models.qmd`

It is discoverable from the Deepen hub and linked from the existing logits and probabilities lessons. The resource preserves the boundary established above: it does not add a canonical concept, computational-graph node or edge, Understand stage, optional core prerequisite, or Build milestone. The GPT next-token computational spine remains unchanged.

### Evidence incorporated

The resource retains the controlled five-readout comparison from Rastogi and Saravia and the framing boundary of the DAIR.AI article. It now also integrates selected evidence from the three sources captured later on 15 December:

- **Kev** supplies an inspectable pointer-head implementation and a concrete distinction between question isolation on hybrid Gated DeltaNet backbones and optional option-order controls. The page records that option isolation and permutation-KL are disabled by default and does not attribute them to a released checkpoint without its training arguments.
- **Hoang's Banking77 comparison** supplies a bounded confidence and cascade example. The page preserves the single-dataset scope, the absence of unknown-class examples, the author-reported calibration figures and the negative end-to-end cascade result.
- **Arize's benchmark** supplies task-specific evidence on equivalent-polarity wording. The page keeps the three task denominators separate and treats the polarity reversal as a diagnostic, not as a general paraphrase benchmark.

The synthesis distinguishes four evaluation properties: question isolation, option-order robustness, wording/polarity robustness, and calibration/selective utility. They are not collapsed into a single notion of reliability. Application thresholds, abstention, fallback and escalation remain policy decisions outside the readout itself.

### Item-level editorial dispositions

The extraction records distinguish what the page actually uses from material retained for later work:

- **Kev:** pointer-head architecture, question isolation, evaluation metrics, calibration/selective coverage and option-order controls are retained as case-study evidence. Training-recipe details and long-document limitations are deferred.
- **Hoang:** the typed-interface boundary, Banking77 comparison, confidence calibration, fallback-cascade result and experiment scope limitations are retained.
- **Arize:** benchmark design, equivalent-polarity sensitivity and methodological caveats are retained. The detailed cross-model accuracy/cost/latency table and deployment recommendation are deferred.
- **Rastogi–Saravia and DAIR.AI:** the opening framing, controlled readout comparison, cosine head, calibration, prompt-cost comparison, answer-code prior, backbone scaling, question-order caveat and missing matched generation baseline retain their previously recorded case-study/defer dispositions.

The source catalogue links all five records to both language versions of the Deepen resource. Their integration status remains `partially-integrated`: this is a selected synthesis, not an exhaustive integration of every extracted item.

### Source status and limitations

The five source records used by the resource are marked `partially-integrated`, not `integrated`. The source inspection remains partial; the article bodies for Towards Data Science and Arize were recovered from indexed copies, Kev was inspected statically at a pinned commit, and none of the reported experiments was independently reproduced. The DAIR.AI article remains framing, not independent empirical corroboration of the paper.

The page links to source records without copying article text, figures, code or datasets. The page's quantitative claims remain scoped to the protocols and limitations stated by each source.

### Phase B validation still required

The current integration branch is based on the latest `main`, rather than the older divergent history of the original Phase B branch. It preserves the expanded Phase A source review already present on `main` and applies the Phase B dispositions and bilingual learner-facing content selectively.

Required before merge:

- source-catalogue and extraction validation;
- full test suite, including generated learning-map freshness;
- full Quarto render and local-link audit;
- language-switch and browser checks for both new pages;
- learner-facing review of the advanced resource and its links from the core lessons.

No validation claim from the earlier Phase A run is carried forward to this expanded Phase B state.
