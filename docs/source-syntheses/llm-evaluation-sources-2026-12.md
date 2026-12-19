# LLM evaluation — multi-source synthesis (2026-12)

**Status:** source comparison, page specification, and bilingual lesson are present in this PR; awaiting final CI, Quarto, and publication validation.  
**Scope:** evaluation of language models and LLM-powered applications, including RAG and agents.  
**Proposed destinations:** `site/fr/llm-evaluation.qmd`, `site/en/llm-evaluation.qmd` (deepening, not a main-path lesson).

## 1. Question and boundary

How can a learner make a defensible claim about the quality of an LLM or an application that uses one?

This dossier is deliberately distinct from:

- `site/fr/evaluation-experimentale.qmd` / `site/en/experimental-evaluation.qmd`: an applied exercise on estimands, grouped sampling, leakage, selection bias, average precision, calibration and uncertainty for a scientific-passage ranker. It teaches experimental protocol, not the LLM evaluation landscape.
- `site/fr/rag-memory-boundaries.qmd` / its English counterpart: already includes the ARES dimensions for RAG (context relevance, answer faithfulness and answer relevance), judge validation and prediction-powered inference. Reuse and cross-link this content; do not duplicate it.
- `site/fr/post-training.qmd`: explains how parameters are adapted. Evaluation of the resulting assistant is downstream and outside that page's stated scope.

The new resource should be an advanced/deepening page reached after generation, post-training and context/RAG foundations. It should not be inserted into the core first-token-to-trained-parameters route.

## 2. Current coverage and exact gap

| Existing resource | What it already teaches | What remains missing |
|---|---|---|
| Experimental evaluation (FR/EN) | Target estimand, sampling unit, leakage, model selection, AP, calibration, uncertainty and reproducibility | LLM-specific graders, open-ended outputs, benchmark validity, LLM-as-judge, agent trajectories and continuous evaluation |
| RAG memory boundaries (FR/EN) | Context relevance, faithfulness, answer relevance; judge validation and PPI | General evaluation framework across base models, assistants, RAG and agents |
| Post-training (FR/EN) | Preference signals and parameter updates | Evaluation of the resulting behavior and system |
| Build / serving material | Runtime constraints and performance concepts | Task-quality evaluation alongside latency, throughput and cost |

The gap is therefore real, but it is a **new subject-specific deepening resource**, not a replacement for the existing experimental-methodology exercise.

## 3. Source contribution map

| Source | Distinctive contribution | Evidence status | Editorial disposition |
|---|---|---|---|
| [ByteByteGo — A Guide to LLM Evals](https://blog.bytebytego.com/p/a-guide-to-llm-evals) | Introductory map of automatic, human and benchmark evaluation; datasets, contamination and variability | Secondary overview, partially scanned | Integrate as organizing overview; corroborate claims |
| [ByteByteGo — Evals for AI Engineers](https://blog.bytebytego.com/p/evals-for-ai-engineers) | Three diagnostic gaps (data understanding, specification, generalization) and Analyze → Measure → Improve | Practitioner framework, partially scanned | Integrate as heuristic, not exhaustive taxonomy |
| [ByteByteGo — Uber agent evaluation](https://blog.bytebytego.com/p/how-uber-evaluates-a-million-agentic) | Outcome versus trajectory evaluation; production traces and ablation | Case study, partially scanned | Case study; do not universalize its sampling proportions |
| [ByteByteGo — Airbnb evaluation pipeline](https://blog.bytebytego.com/p/airbnbs-same-day-bug-fix-pipeline) | Judge variability, reference caching and regression workflow | Partially scanned; details not fully verified | Defer technical claims pending full audit |
| [HELM](https://arxiv.org/abs/2211.09110) | Multidimensional evaluation across scenarios and metrics | Registered and extracted; partial primary-paper scan | Cite and use to explain coverage and limitations |
| [MT-Bench / LLM-as-a-Judge](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract-Datasets_and_Benchmarks.html) | Human preference agreement and known judge biases | Registered and extracted; partial primary-paper scan | Cite; explain position, verbosity and qualified self-enhancement findings |
| [HELMET](https://arxiv.org/abs/2410.02694) | Broad long-context evaluation beyond synthetic needle retrieval | Registered and extracted; partial primary-paper scan | Cite in context/RAG section |
| [ARES](https://arxiv.org/abs/2311.09476) | RAG-specific evaluators and prediction-powered inference | Already registered under its ACL Anthology publication and extracted as `saad-falcon-etal-ares-rag-evaluation-2024`; now assigned to this collection | Reuse existing extraction and RAG page; no re-ingestion |
| [OpenAI — Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | Practical dataset, grader, comparison and continuous-evaluation guidance | Registered and extracted as living documentation, accessed 2026-12-19 | Cite as operational guidance, not independent research evidence |

### Important distinctions to preserve

1. **Task specification vs metric.** Define the task, target population, operating context and success criteria before selecting a score.
2. **Dataset vs benchmark vs metric vs grader.** A dataset contains cases; a benchmark combines cases, protocol and reporting conventions; a metric summarizes a property; a grader produces judgments or labels. They are not synonyms.
3. **Quality vs measured score.** A score is evidence about a defined property under a protocol, not a direct observation of overall quality.
4. **Automatic metric vs semantic similarity.** Similarity to a reference is not proof of factuality, grounding or task completion.
5. **LLM-as-judge vs ground truth.** A model judge is another fallible measurement instrument. Validate it against human labels or external verifiers, and report its known biases.
6. **Model vs application vs agent evaluation.** A model response, an end-to-end RAG answer and an agent trajectory require different evaluation targets.
7. **Outcome vs trajectory.** Agent evaluation may need both final task success and justified intermediate actions; more steps are not inherently worse.
8. **Three uncertainty sources.** Separate generation stochasticity, grader variability and sampling uncertainty. They require different controls.
9. **Contamination vs leakage.** Benchmark overlap with pretraining is distinct from leakage introduced by downstream splitting or tuning.
10. **Proxy risk.** Optimizing a metric or judge can improve the measured score while degrading the actual objective.

## 4. Proposed teaching sequence

1. Why evaluating LLMs differs from testing deterministic software: open-ended outputs, multiple valid answers, stochasticity and context dependence.
2. Specify the task and target: population, input distribution, operating conditions, desired behavior, failure costs and acceptance criteria.
3. Diagnose failures before choosing metrics: data/comprehension gap, specification gap and generalization gap (heuristic framework).
4. Build the evaluation set: representative examples, edge cases, adversarial cases, held-out data, coverage, contamination and versioning.
5. Select measurement methods: deterministic tests, task-specific metrics, reference-based metrics, human evaluation, LLM judges and external verifiers.
6. Validate the graders: agreement, calibration where meaningful, position/verbosity biases, judge drift and human adjudication.
7. Quantify uncertainty: repeated generations, paired comparisons, confidence intervals or appropriate resampling; keep generation, grader and sampling variance distinct.
8. Evaluate complete systems: retrieval, grounding, tool calls, agent trajectories, safety, latency, throughput and cost.
9. Close the loop: Analyze → Measure → Improve, versioned datasets, regression suites, production monitoring and controlled release.

The drafted FR/EN page teaches a **measurement system**, not a catalogue of scores. Its publication remains gated on synchronized generated navigation artifacts and passing CI.

## 5. Experiments and practice

### Experiment A — graders disagree

Use a small fixed set of prompts and candidate answers. Compare exact match, a task-specific rule, semantic similarity, an LLM judge and human judgments. Inspect disagreements and classify which property each grader actually measures. Do not rank graders by one aggregate score without defining the target.

### Experiment B — outcome versus trajectory

Provide synthetic tool-use traces where:
- the final answer is correct but the path contains an unnecessary or unsafe action;
- the final answer is wrong despite a reasonable attempt;
- the agent uses a valid alternative tool sequence.

Score outcome and trajectory separately. Explain why trajectory criteria must be task-specific and should not reward verbosity or unnecessary actions.

### Experiment C — measurement stability

Repeat generations and judge evaluations on a fixed sample. Estimate separately:
- within-model output variation;
- judge variation on fixed outputs;
- sampling uncertainty across cases.

Compare paired system differences on the same cases. A fixed judge cache can aid reproducibility but needs explicit versioning and invalidation; it must not conceal judge drift.

### Experiment D — benchmark overfitting

Tune repeatedly against a visible evaluation set, then compare against a locked holdout. Discuss contamination, adaptive overfitting and the difference between benchmark performance and deployment generalization.

## 6. Page design and placement

- Proposed FR page: `site/fr/llm-evaluation.qmd`.
- Proposed EN page: `site/en/llm-evaluation.qmd`.
- Placement: Deepening / evaluation systems, linked from post-training, generation, RAG and agent material; not a new step in the main learning route.
- Link the existing experimental-evaluation exercise for statistical design and ARES from the RAG section.
- Keep the new page conceptual and methodological. Put executable graders and benchmark harnesses in Build/experiments, not in the lesson.
- A compact revision sheet can follow only after the lesson stabilizes.

## 7. Decisions, exclusions and open work

**Integrate now in the page specification:** the ByteByteGo taxonomy, three-gap diagnostic lens, outcome/trajectory distinction, and explicit decomposition of uncertainty.

**Use as evidence:** HELM, MT-Bench, HELMET and ARES are now registered and have source-scoped extractions (ARES reuses its existing extraction); the OpenAI guide is registered as living documentation. Their current inspection status remains partial, so the dossier does not claim a full-paper or implementation audit.

**Defer:** Airbnb-specific implementation details until the full article and claims are independently inspected.

**Do not duplicate:** ARES dimensions already explained in the RAG page; general statistical protocol already taught by the experimental-evaluation exercise.

**Do not copy as universal recommendations:** Uber's reported sample proportions, any vendor-reported speed/quality gains, or a single benchmark score as a proxy for overall capability.

## 8. Traceability

| Contribution | Extraction | Intended destination | Status |
|---|---|---|---|
| Evaluation families and measurement risks | `data/extractions/bytebytego-a-guide-to-llm-evals-2026.yml` | FR/EN LLM evaluation | Extracted; integrated into the bilingual lesson in this PR, awaiting publication validation |
| Three diagnostic gaps and iterative loop | `data/extractions/bytebytego-evals-for-ai-engineers-2026.yml` | FR/EN LLM evaluation | Extracted; diagnostic gaps integrated into the bilingual lesson in this PR |
| Outcome and trajectory | `data/extractions/bytebytego-uber-agent-evals-2026.yml` | FR/EN LLM evaluation | Extracted as case study |
| Judge variability and cache | `data/extractions/bytebytego-airbnb-llm-eval-pipeline-2026.yml` | FR/EN LLM evaluation | Deferred pending technical audit |
| RAG evaluation dimensions and PPI | `data/extractions/saad-falcon-etal-ares-rag-evaluation-2024.yml` | FR/EN RAG memory boundaries | Already integrated; reuse |

| HELM multidimensional coverage | \`data/extractions/liang-helm-holistic-evaluation-language-models-2022.yml\` | FR/EN LLM evaluation | Extracted; cite for coverage framework |
| MT-Bench judge biases | \`data/extractions/zheng-mt-bench-llm-as-a-judge-2023.yml\` | FR/EN LLM evaluation | Extracted; cite with study-specific qualifications |
| HELMET long-context evaluation | \`data/extractions/yen-helmet-long-context-evaluation-2024.yml\` | FR/EN LLM evaluation | Extracted; cite for benchmark coverage limits |
| OpenAI operational guidance | \`data/extractions/openai-evaluation-best-practices.yml\` | FR/EN LLM evaluation | Extracted; vendor documentation, not primary evidence |

A source record and an extraction record document the inspected scope. The bilingual lesson, language switch, and generated learning-map artifacts are included in this PR; publication remains pending successful CI, Quarto rendering, and final review.
