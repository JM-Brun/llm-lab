# Tabular foundation models — NVIDIA Kumo Labs TLP

**Review date:** 2026-12-16  
**Topic:** Tabular Foundation Models (TFM), tabular in-context learning and hybrid tabular-language prediction.  
**Placement candidate:** optional Deepen topic; not part of Understand or Build prerequisites.

## 1. Scope, provenance and scan status

| Source | Access and evidence | Status | Limitations |
|---|---|---|---|
| [MLQ.ai — NVIDIA releases Open Kumo Labs model](https://mlq.ai/news/nvidia-releases-open-kumo-labs-model-bringing-tabular-in-context-learning-to-llms/) | Exact URL attempted; no usable page text or metadata recovered. | inaccessible | No claims attributed to this article. |
| [LavX — NVIDIA Kumo-Labs TLP outperforms its TFM and LLM](https://news.lavx.hu/article/nvidia-kumo-labs-tlp-outperforms-its-tfm-and-llm-on-low-data-classification) | Full article text recovered from search-index content; canonical page could not be directly retrieved. | partially-scanned | Figures, comments, outbound resources, code/data and rights not inspected. |
| [NVIDIA / Hugging Face — TLP announcement](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model) | Full author-authored article retrieved directly, including architecture, training, benchmark claims, limitations and example API. | partially-scanned | Figures not inspected as original assets; code repository not audited or executed; paper full text unavailable. |
| [Kothapalli et al., arXiv:2612.11190](https://arxiv.org/abs/2612.11190) | Abstract, authors, submission/version metadata and access links inspected directly. | partially-scanned | Full paper/PDF/HTML inaccessible in this pass; abstract alone cannot validate detailed methods or results. |

The LavX report closely follows the NVIDIA announcement and is not independent experimental evidence. The MLQ article remains unverified; its title is not enough to assume that it duplicates LavX.

## 2. Core concept: Tabular Foundation Models

A Tabular Foundation Model is pretrained across many tabular prediction tasks and can be applied to a new table through in-context examples rather than fitting a new task-specific model from scratch. In the Kumo Tabular formulation, labeled context rows and unlabeled query rows are processed together; prediction occurs at inference time.

This is distinct from:
- conventional task-specific tabular ML, where parameters are fitted on the target dataset (for example, gradient-boosted trees);
- an LLM receiving a table serialized as text, where row structure is represented through tokens and consumes context-window capacity;
- a generic LLM agent that calls data-analysis tools, which delegates computation rather than using a pretrained tabular encoder as a learned input modality.

The NVIDIA documentation describes Kumo Tabular as a tabular in-context learning model. The present TLP work extends that family by combining tabular statistical representations with semantic/domain information expressed in text.

## 3. Kumo-Labs TLP: architecture reconstructed from the NVIDIA article

TLP combines three principal components:

1. **Tabular encoder — Kumo Tabular.** It reads labeled context rows together with the query row and produces a representation of the query row informed by the table's statistical structure.
2. **Projector.** A trained projection maps the tabular query representation into the LLM token-embedding space, represented as a small number of tokens. The number of projected tokens does not grow with the number of table rows read by the TFM.
3. **Language model — Nemotron 3 Nano.** It receives the projected tabular representation alongside ordinary text: a table description, column names and descriptions, query values, and candidate classes mapped to answer letters. Probabilities over answer letters are used as class probabilities.

The design is analogous at a high level to a vision-language bridge such as LLaVA: a specialized encoder processes a non-text modality, and a projector exposes its representation to an LLM. This is a conceptual analogy, not a claim that the architectures are identical.

### Source-local flow

```text
Labeled table rows + query row
              |
              v
       Kumo Tabular TFM
              |
      query-row representation
              |
              v
       learned projector
              |
     a handful of LLM-space tokens
              |
              +------------------------------+
                                             |
Table description + column descriptions     |
+ query values + candidate class letters    |
              |                              |
              +---------------+--------------+
                              v
                     Nemotron 3 Nano
                              |
                   answer-letter probabilities
                              |
                              v
                      class probabilities
```

The source also reports learned soft-prompt tokens shared across tables: four after the table description and four after each column. During fine-tuning, the TFM and LLM use LoRA adapters while the projectors are trained in full.

## 4. Why combine tabular and textual information?

The article's central argument is that a table does not necessarily contain all information relevant to prediction. Column semantics, task descriptions, domain knowledge, labeling rules and recent changes in the meaning of labels may live outside the rows.

A TFM is designed to identify statistical patterns in rows and columns. An LLM can interpret textual descriptions and world/domain knowledge. TLP attempts to combine these complementary information channels instead of forcing the entire table into a textual prompt.

The important teaching perspective is therefore not simply "LLMs can read tables". It is: **a structured-data encoder can compress statistical evidence into a representation that an LLM can condition on, while text supplies semantics and task-specific context that the table alone may not express.**

## 5. Synthetic alignment and training

The NVIDIA article describes a synthetic alignment corpus:
- tables are sampled from Structural Causal Models (SCMs);
- an LLM writes schemas so that generated relationships can reflect world knowledge; NVIDIA calls this family of schemas WorldSCM;
- an LLM also creates descriptions using SCM access, larger data samples or deliberately introduced label shifts;
- table, descriptions, findings and labeling rules are paired so the model learns when textual information should complement or override patterns in the rows.

The article reports more than one million generated examples and 10,000 training steps. These are author-reported training details, not independently reproduced results. The full paper and released training corpus were not inspected here.

## 6. Empirical claims and their scope

NVIDIA reports evaluation on 31 classification datasets drawn from TabArena, BeyondArena and STRABLE, with up to eight classes and up to 8,192 context rows.

| Setting | Reported result | Interpretation and caveat |
|---|---|---|
| Binary classification, small context | TLP improves AUROC by up to 22% versus the TFM and 12% versus the LLM; two labeled rows can match the TFM at 64–256 rows on the reported comparison. | The article's strongest low-data result; the percentages are maxima, not guaranteed average gains. |
| Larger context | TLP stays ahead of or within error of the TFM; the gap narrows as row count increases. | The TFM's statistical evidence becomes more informative as more labeled rows are available. |
| Multiclass classification | TLP has a significant reported advantage over both components on negative log-likelihood; the LLM alone is below the TFM at every context size. | Do not conflate AUROC and NLL: they are different metrics and task settings. |
| Runtime | At the largest context size where the LLM still runs, TLP is reported to be 15× faster than the LLM. | This is a comparison at a specific context boundary, not a general claim that hybrid TLP is always faster than a TFM or any LLM. |

Prompts/descriptions were engineered using a held-out validation split. The full paper is needed to audit split construction, prompt-selection procedure, test-set separation, uncertainty, per-dataset results and statistical comparisons. Until then, benchmark claims should be attributed to NVIDIA and not presented as independently established.

## 7. Limitations and unresolved questions

- The released KumoLabsTLP implementation exposes classification probabilities for up to 8 classes and an 8,192-row posttraining context scope; this implementation metadata is narrower and more precise than the earlier provisional 10-class statement.
- Useful performance depends on descriptions of the table and columns.
- In the main training/evaluation setup, at least one example of each class was present in the context rows. The unseen-class result is a research case study, not yet equivalent evidence of broad open-set classification.
- Textual descriptions remain subject to the LLM's context limit.
- The full paper, model implementation, benchmark code and raw data have not been independently audited or executed.
- Deployment and licensing require component-level attention: the model card distinguishes OpenMDW-1.1 terms for the tabular encoder/projector/prompt weights from the separate NVIDIA Nemotron Open Model License for the LLM/tokenizer components.

## 8. Comparison of the supplied sources

| Dimension | MLQ.ai | LavX | NVIDIA / Hugging Face |
|---|---|---|---|
| Direct access | Failed | Failed; indexed article body available | Full article retrieved |
| Distinct contribution established | None | No distinct empirical contribution identified | Primary explanatory account of architecture, training, results and limits |
| Evidence role | Unverified secondary pointer | Secondary summary | Author-authored announcement; still not independent evaluation |
| Integration decision | Retain as inaccessible source record | Retain as secondary coverage, no duplicated extraction | Main source for the topic extraction |

The arXiv abstract provides an independent primary-research record for the paper's stated contribution and broad 31-task result, but its full methodology and evidence remain to be examined. The model card supplies usage and component-license details; it is not a substitute for the paper.

## 9. Comparison with LLM Lab and Deepen placement

The current Deepen map already distinguishes optional architecture/research extensions from the core Understand and Build routes. TFM does not belong in the main Transformer sequence: it is a specialized model family for structured data, not a necessary component of autoregressive language modeling.

**Proposed placement:** a new optional topic under a broader structured-data / foundation-models research area, or initially a case study under **Scale and research questions**. It should not be added as a new one-entry category without a broader family of related pages.

A future learning page could explain:
1. why tabular data is not naturally equivalent to a text sequence;
2. how tabular in-context learning differs from fitting CatBoost/Random Forest on one dataset;
3. how context rows and query rows enter a TFM;
4. how a learned projector bridges tabular representations and LLM token embeddings;
5. how semantic text complements statistical evidence;
6. how to read low-data benchmarks and their limitations.

### Conceptual links to existing LLM Lab material

- **In-context learning:** same broad inference-time adaptation idea, but the context consists of labeled table examples rather than preceding text tokens.
- **Transformer blocks and attention:** relevant as architectural ingredients, but tabular attention operates over rows and columns and should not be described as ordinary causal self-attention over a token sequence.
- **Embeddings and projectors:** the projector creates a representation bridge into the LLM input space; it does not make the original table cells ordinary tokenizer tokens.
- **Training examples and synthetic data:** SCM/WorldSCM generation provides a concrete advanced case for learning task distributions from simulated datasets.
- **Evaluation:** compare with task-specific baselines, the standalone TFM, the standalone LLM and the hybrid model; separate low-data from high-data regimes and classification metrics.

No canonical concept, computational-graph relation, Understand page or Build milestone is added in this Phase A ingestion. These are candidate connections for a later integration decision.

## 10. Next evidence needed

1. Retrieve and audit the full arXiv paper, including all figures, tables, appendices and benchmark protocol.
2. Inspect the NVIDIA `structured-data-models` repository at a pinned revision, including preprocessing, model code and tests.
3. Inspect the exact TLP model card, component licenses and model weights metadata at a pinned revision.
4. Recover the MLQ article directly or through a reliable archive; otherwise preserve its inaccessible status.
5. Compare TFM families beyond Kumo (including TabPFN and TabICL) before proposing a durable Deepen page rather than a single-vendor case study.
6. Only after these checks, decide whether to create a bilingual page, add a short reference to the Deepen map, or keep the material as a source dossier.

## 11. Full-paper audit and corrections (2026-12-16)

The full text of [arXiv:2612.11190](https://arxiv.org/abs/2612.11190) is now accessible through an indexed full-text mirror. In addition, the NVIDIA structured-data-models repository was inspected at its current main branch for the TLP model, prompt, recipe, benchmark README and model tests; this is a source inspection, not an execution or independent reproduction. Its architecture, figures, training recipe, evaluation protocol, ablations, unseen-class experiment, storm-warning case study and limitations were inspected. The arXiv record and Hugging Face model card confirm identifier 2612.11190; one PDF mirror header appears to transpose digits, so the canonical arXiv record is authoritative.

### Correction: TLP is a reusable integration pattern, not only Kumo + Nemotron

The paper trains and evaluates two backbone pairings: (1) Kumo Tabular large + Nemotron 3 Nano 4B; and (2) TabICLv2 + Qwen3-4B-Instruct-2507. TLP therefore combines a pretrained tabular in-context encoder, a learned projector and an LLM; it is not hard-wired to one vendor's tabular model or language model.

### Architecture and representation details

The tabular encoder processes each query row jointly with labeled context rows and retains all layers before its classification head. It produces query representations across V input views that permute features and vary preprocessing. A shared MLP projector maps each view representation to one LLM input token, with a learned view embedding added. At evaluation, at most eight row-derived tokens enter the LLM; their number is fixed by the number of views, not by the number of context rows.

The prompt also contains a table description and four learned table soft tokens; each column's name, type and description plus four learned column soft tokens; query feature values (numeric values include percentiles relative to context values); candidate classes and their observed frequencies; optional query-specific text; and projected in-context tokens. The LLM emits one answer token, and a softmax over candidate answer-letter logits yields class probabilities.

Complexity distinction: the LLM prompt does not grow with the number of labeled context rows, but the tabular encoder still processes those rows. This does not make the entire system constant-time or independent of context size. Wider tables increase prompt cost because every column contributes text and learned tokens.

### Training: precise synthetic alignment recipe

The paper defines two task families. RandomSCM generates semantically anonymous tables from random structural causal models, teaching reliance on labeled rows without meaningful external semantics. WorldSCM uses 5,790 LLM-authored schemas describing organizational records and their variables/classes, then samples tables from schema-specific SCMs.

WorldSCM supervision has four levels of text: column names; column notes; schema descriptions; and study findings generated from separate realizations of the schema. Further constructions teach the model to follow query-time labeling changes and infer feature-target relations from paired-table study summaries. Some study summaries are deliberately noisy, irrelevant or mismatched so the model learns not to trust all text indiscriminately.

The objective is next-token likelihood for the correct answer letter and end-of-turn token. Projector and soft tokens are trained fully; both the tabular encoder and LLM are adapted using LoRA for 10,000 steps. Ablations indicate that alignment training, adapted components and semantically relevant text matter; simply passing frozen TFM class probabilities as text to a frozen LLM is substantially weaker.

### Evaluation protocol and interpretation

The principal comparison uses 31 classification tables (22 binary, 9 multiclass) from TabArena, BeyondArena and STRABLE. Tables have more than 8,192 context-pool rows, at most eight classes and at most 100 feature columns. Each receives one fixed split, stratified, grouped or temporal as appropriate; these are not necessarily the original benchmarks' official splits. Context rows are sampled at powers-of-two sizes, with three seeds and identical contexts for compared methods. Binary tasks use AUROC; multiclass tasks use negative log-likelihood. Ablations extend to 57 tables.

At two context rows, the paper reports mean binary AUROC improvements over the respective TFM backbone of 19% for Kumo/Nemotron and 22% for TabICLv2/Qwen3. These are relative improvements, not percentage-point increases. The advantage narrows as context rows accumulate and approaches the TFM result at larger context sizes. Text helps most where columns and domain have meaningful semantics; unrelated table text performs similarly to no useful context text.

The 15x runtime claim in NVIDIA's announcement is specific to the Kumo/Nemotron setup and a comparison with a frozen LLM that serializes rows as text, at a particular table and context boundary. The paper's TabICLv2/Qwen3 pairing reports a separate up-to-49x comparison in its own timing setup. Neither figure means TLP is faster than the TFM encoder alone: the TFM is a component and lower-bound cost. Inference still includes the tabular encoder and LLM forward pass.

### Capabilities and limitations corrected

The paper demonstrates query-specific text conditioning (for example, storm warnings) and a training setup that lets TLP consider classes absent from labeled context. However, unseen-class prediction is explicitly not yet strong generalized zero-shot classification: it is bounded by the zero-shot ability of the 4B LLM and varies substantially across tables. TLP predicts class labels only, not regression targets or free text; it processes one table at a time and does not model relational databases; wider tables increase prompt cost.

The storm-warning case study supports a bounded conclusion: query text helps identify when a storm threatens outages, but the model is much less successful at locating which specific counties will be affected. It should not be presented as general spatial reasoning.

### Broader TFM landscape

The comparison should extend beyond three product names. TabPFN represents synthetic-prior / prior-data-fitted prediction; its original Nature paper explains the Bayesian-inference perspective and small-data motivation. TabICL uses column-then-row attention to form row embeddings before ICL; TabICLv2 extends the family to classification and regression with a revised synthetic generator, scalable attention and revised pretraining. Kumo Tabular is another TFM backbone. TLP is a cross-modal integration pattern that can use Kumo Tabular or TabICLv2 as its tabular encoder and an LLM as the semantic/text component.

TabPFN-3's official technical report claims scaling to one million rows and broader tabular, relational and tabular-text capabilities. Treat these as vendor-reported claims and compare under aligned splits, compute budgets and licenses. The Prior Labs technical-report index also lists TabPFN-3.5 and TabPFN-4 announcements, illustrating how quickly the landscape changes.

### Pedagogical implication

The durable Deepen page should teach Tabular Foundation Models as a model family, use TabPFN, TabICL/TabICLv2 and Kumo as contrasting architecture/pretraining strategies, and present TLP as a hybrid multimodal case study. Suggested progression: (1) why tabular data is not just text arranged in rows; (2) task-specific learners versus pretrained priors and in-context prediction; (3) context/query rows; (4) column/row attention and context complexity; (5) synthetic priors, SCMs and assumptions; (6) TLP's projector and semantic context; (7) evaluation by data regime, splits, metrics, compute and license; (8) limits including shift, task support, relational structure and text quality.

No canonical page, concept or learning-route change is made in this audit update. The evidence supports a stronger Phase B design decision, but implementation-level comparison and cross-model benchmark auditing remain outstanding.
### Implementation inspection: NVIDIA Structured Data Models

Current repository inspection confirms that the released KumoLabsTLP class is implemented in sdm/models/kumo/tlp/model.py and is initialized from the Kumo Tabular encoder plus Nemotron 3 Nano 4B. Its public metadata declares classification only, up to 8 classes, missing-value handling and a posttraining context scope up to 8,192 rows. Supported feature types are numerical, categorical and text; the target is categorical; multi-target and related-table prediction are not supported.

The prompt implementation uses explicit learned soft-token slots. The shared prefix (table description, row count, column names/types/descriptions and their soft tokens) is separated from a query-specific suffix. The suffix can include query description text, query values, candidate classes and a statistical-verdict token. The code comment states that the shared prefix is encoded once, allowing caching across query rows. This makes the paper's prompt decomposition concrete in the implementation.

The benchmark README identifies the reproducibility entry point and the 31-table sweep, but this audit did not install dependencies, download model weights, execute inference or run tests. The repository's current main branch is mutable; a reproducible code audit still needs a pinned commit SHA.

License distinctions must remain explicit: the library implementation code is Apache-2.0; the TLP model weights use OpenMDW-1.1; the Nemotron-derived language-model and tokenizer components are governed by NVIDIA Nemotron Open Model License terms. The Hugging Face model card and repository third-party notices should be consulted before redistribution or commercial deployment. Do not describe the entire model artifact as Apache-2.0 merely because the implementation code is.

## 12. Comparative landscape update: TabPFN-3.5, TabPFN-4, TabICLv2 and Kumo (2026-12-16)

This section extends the TLP paper audit into a family-level comparison. It is an architecture and evidence comparison, not a leaderboard assembled from incomparable headline scores.

### 12.1 Four distinct approaches

| Family / model | Main learning or inference idea | Architecture and prior | Supported scope documented in the inspected sources | Evidence boundary |
|---|---|---|---|---|
| **TabPFN-3.5** | Prior-data-fitted prediction: learn across synthetic tabular tasks so prediction on a new dataset can be performed in-context, with cached context processing. | Revised per-cell encodings and feature grouping; one checkpoint jointly trained for classification and regression; synthetic prior specifically broadened for high-cardinality, wide and grouped data. | The report recommends up to 1M rows and 6,000 features for the core release. Text/date and richer multimodal capabilities are distributed across Plus/API variants; relational prediction uses a separate TabPFN-Rel harness. | The report is detailed and includes multiple benchmarks, but remains author-reported. Comparisons sometimes reuse published baselines, vary preprocessing or use distinct variants. |
| **TabPFN-4** | Extends the TabPFN prior-data-fitted approach to much larger contexts with subquadratic inference scaling. | The launch material describes a new subquadratic architecture but does not provide enough detail to reconstruct its mechanism from first principles. | Prior Labs states support for up to 10M context rows and API availability from 1 Dec 2026; the launch article says open weights are planned for 2027. | Vendor launch and preview claims only. The preview benchmark table uses family-best entries and reports one seed for several comparisons; do not present it as an independently audited result or assume open-weight availability. |
| **TabICLv2** | Tabular in-context learning: a pretrained model uses labeled context rows to predict query rows. | Column-then-row processing and row representations; synthetic data engine designed for diversity; scalable softmax attention; Muon-based pretraining. | Classification and regression; the paper reports million-scale generalization under 50GB GPU memory and releases inference, pretraining and synthetic-data code. | Peer-reviewed ICML 2026 paper with ablations. Its benchmark claims still belong to its own TabArena/TALENT protocols and should not be numerically merged with TabPFN or TLP results. |
| **Kumo Tabular** | Tabular in-context learning using context rows and query rows together at inference time. | Cell-level Fourier/value embeddings; alternating column attention and row attention; a further in-context transformer over rows. Pretraining uses synthetic tables generated from structural causal models. | Classification and regression; NVIDIA's current model documentation describes up to 60,000 context rows and 100 columns, subject to model/runtime limits. One table and one target per prediction; related-table prediction is not the Kumo Tabular task. | Official NVIDIA documentation and model card. The 60,000-row model documentation must not be conflated with the separate TLP release/benchmark scope of 8,192 rows. |

### 12.2 TabPFN-3.5: important corrections to a simplistic “synthetic prior” description

The technical report describes a family evolution rather than a single static architecture. TabPFN-3.5 retains the broad TabPFN-3 design but revises per-cell encodings, widens the model, jointly trains classification and regression in one checkpoint, and adjusts its synthetic prior toward high-cardinality, wide and grouped datasets. The report lists recommended scales of up to one million rows and 6,000 features for the 3.5 core and Fast checkpoints.

The variants must remain distinct:
- **TabPFN-3.5 core / Fast**: open-source package and weights; the Fast checkpoint trades a small amount of accuracy for lower latency.
- **TabPFN-3.5-Plus**: additional text/date and multimodal capabilities plus inference optimizations; API/enterprise offering.
- **TabPFN-3.5-Thinking**: inference-time computation variant, not simply the same model with a different context size.
- **TabPFN-Rel**: a task-specific relational harness built on the TabPFN family; it does not mean the base model natively accepts arbitrary relational databases.

Licensing is a material part of the comparison. The report says the package/client code is Apache-2.0, while TabPFN-3.5 and Fast weights are under TABPFN-3.5 License v1.0. That weight license permits academic research, evaluation and internal benchmarking, but excludes commercial or production use of the models, derivatives and outputs without a commercial enterprise license. “Apache-2.0” must not be applied to the weights.

### 12.3 TabPFN-4: treat the release and the preview as separate evidence

The 19 November technical preview reports a subquadratic architecture, 10M-row scaling, and benchmark comparisons with TabPFN-3.5 and Kumo. The preview itself notes that the TabPFN-4 column uses four estimators and one seed, and that different benchmark rows use family-specific best entries. For example, the RelArena comparison uses the TabPFN-Rel recipe and has no Kumo entry; other benchmark rows use different preprocessing choices such as TF-IDF or frozen text/image embeddings.

The 1 December launch article says TabPFN-4 is available through the Prior Labs API and that open-weight release is planned for 2027. Consequently:
- “trained”, “available by API”, and “open weights released” are three different states;
- the reported 10M-row capability is an author-reported product claim, not a result independently reproduced here;
- the reported 100×/200× speed comparisons are tied to the vendor's synthetic-table setup and chosen defaults, not universal ratios;
- the benchmark preview is useful for understanding the direction of progress, but not a controlled comparison against all TFMs under a common compute and split protocol.

### 12.4 Kumo Tabular and TLP have different contracts

The current Kumo Tabular documentation describes a general classification/regression tabular ICL model with a context interface and architecture based on cell embeddings, alternating row/column attention and in-context attention. Its current documentation gives context capacities up to 60,000 rows and 100 columns, subject to the model/runtime configuration.

The TLP paper and released KumoLabsTLP implementation have a narrower contract: classification, at most eight candidate classes, and a benchmark context sweep capped at 8,192 rows. These numbers describe the TLP experiment/release, not the general Kumo Tabular family. TLP also introduces an LLM and prompt/text pathway; it is not just another name for Kumo Tabular.

The TLP paper evaluates two distinct pairings:
1. Kumo Tabular large + Nemotron 3 Nano 4B.
2. TabICLv2 + Qwen3-4B-Instruct-2507.

This is why TLP is best taught as a **hybrid integration pattern** (tabular encoder + learned projector + language model), rather than as a fifth TFM backbone.

### 12.5 What the benchmark comparison can and cannot establish

The reviewed sources cover different questions:
- TabICLv2 reports classification/regression quality and scaling on TabArena and TALENT.
- TabPFN-3.5 broadens the evaluation to standard, grouped, temporal, text, multimodal, relational and predictive-distribution benchmarks, but some comparisons use published baselines or variants with different feature processing.
- TabPFN-4's launch preview emphasizes large-scale, grouped/temporal and multimodal regimes, with one-seed and family-best-entry caveats in the preview table.
- TLP focuses on low-context classification, with 31 tables in its principal comparison, multiple context sizes, three seeds, AUROC for binary tasks and NLL for multiclass tasks.

These results must not be collapsed into one numerical ranking. A fair cross-family experiment would need common datasets and splits, consistent context construction, explicit feature/text preprocessing, comparable tuning/ensemble budgets, hardware, runtime accounting, uncertainty estimates and license/access constraints. The source review does not claim that such an experiment has been run.

### 12.6 Pedagogical decision

**Recommendation: create one bilingual optional Deepen page under the existing “Scale and research questions” category, not a new top-level category and not a new Understand or Build prerequisite.**

The page should have two nested layers:
1. **The TFM family** — task-specific tabular ML versus prior-data-fitted prediction and tabular ICL; synthetic priors; context/query rows; row/column attention; model/task/data-regime boundaries. Use TabPFN-3.5, TabICLv2 and Kumo as contrasting examples; mention TabPFN-4 as the current scale frontier with vendor-evidence caveats.
2. **TLP as a hybrid case study** — why combine statistical row evidence with semantic text; encoder → projector/soft tokens → LLM; two backbone pairings; low-data evaluation; limitations and component-level licensing.

Do not add a canonical concept or computational-graph edge simply because these models use Transformers. Their row/column attention and synthetic-task priors are specialized tabular mechanisms, not steps in the autoregressive LLM computational spine. Existing concepts such as in-context learning, embeddings/projectors, synthetic training data and evaluation can be linked contextually without forcing them to absorb the whole TFM taxonomy.

**Publication and validation status:** the bilingual optional Deepen page is now present in FR and EN, linked from both Deepen maps, the Quarto sidebar/render list and the learning-map data. The TLP code/tests have been inspected but not run; a common-protocol cross-family benchmark has not been performed. Automated Quarto rendering and site/schema tests are not claimed as run.

### 12.7 Pinned NVIDIA implementation inspection

The NVIDIA structured-data-models repository was re-inspected at commit **eff563bc226e70012894e0829c4ce5a453123a33** (2026-12-16). Inspected files include:
- sdm/models/kumo/tlp/model.py, prompt.py, recipe.py, lm.py and hook.py;
- benchmark/tabular/tlp/README.md;
- test/models/kumo/tlp/test_model.py and conftest.py;
- THIRD_PARTY_LICENSES.md.

The benchmark README confirms the 31-table sweep, 2–8,192 class-stratified context rows and three random splits. The test code uses a small local language-model fixture and tests model behavior; inspecting those tests does not mean they were executed. No dependencies were installed, weights downloaded, inference run, tests run or benchmarks reproduced.


### 12.8 Bilingual editorial pass

A source-level editorial pass was completed after the FR/EN pages were added. It corrected escaped Markdown code fences in both pages so the context/query and TLP architecture diagrams are valid fenced text blocks, and clarified French terminology for gradient-boosted trees, scalable softmax attention and cell representations. The section-heading lists were checked against both learning-map page records. This verifies source consistency only; rendered Quarto output remains unverified because no render/test environment was run.


### 12.9 Cross-page conceptual audit: ICL, embeddings, multimodal interfaces and SCMs

The existing LLM Lab lessons were checked before extending the TFM page:

- `site/en/in-context-learning.qmd` and its French counterpart define LLM ICL through prompt demonstrations, token-sequence processing and fixed parameters at inference. The TFM page now makes the shared functional idea explicit while distinguishing the table's structured context/query interface from an ordered language prompt.
- `site/en/embeddings-deep-dive.qmd` distinguishes input embedding lookups, contextual hidden states and task-specific vector representations. The TFM page now specifies that TLP's MLP projector maps tabular latent representations into the LLM input-embedding space; it does not perform tokenizer lookup or turn cells into lexical embeddings.
- `site/en/multimodal-architectures.qmd` describes modality encoders, learned projectors and language-model boundaries. TLP is now linked as a structured-data instance of this integration pattern, without suggesting that its mechanism generalizes to arbitrary modalities.
- `site/en/causal-inference.qmd` distinguishes prediction from intervention and treats SCMs as explicit generative assumptions. The TFM page now warns that training on SCM-generated synthetic tables does not establish causal identification, causal-graph recovery or intervention competence on real-world data.

**Editorial decision:** retain the links as contextual Deepen references. Do not merge the TFM material into the core ICL lesson, add a new canonical embedding concept, or create an edge in the autoregressive computational graph. The concepts overlap at the level of interfaces and representations, but the model families and their computations remain distinct.

This comparison is based on the current source pages in the repository. It verifies conceptual consistency at source level, not rendered Quarto output.


### 12.10 Side-by-side architecture comparison and computational-graph boundary

The FR/EN reader pages now include a compact three-lane diagram:

1. **LLM ICL:** prompt demonstrations → tokenizer/token IDs → token embeddings and positions → causal Transformer → next-token distribution.
2. **TFM:** table schema + labeled context rows + query row → table-specific encoder → query representation → target prediction.
3. **TLP:** table context/query → tabular in-context encoder → query latents → learned projector/soft tokens; alongside table/column descriptions, query values and candidate classes → LLM → class answer.

The diagram deliberately shares no internal arrows between the three lanes. Their commonality is the inference-time use of task examples with fixed pretrained parameters. Their input contracts and computations differ. Only TLP composes a tabular encoder with a language model.

**Registry decision:** do not add TFM or TLP nodes/edges to `data/computational-graph.yml`. That registry describes the canonical autoregressive next-token computation and its generation, scoring, evaluation and training branches. The new diagram is a local explanatory comparison inside the optional Deepen topic; it is not a second computational graph, a new concept taxonomy or a new learning prerequisite. Existing links to ICL, embeddings, multimodal architectures and causal inference provide the appropriate conceptual cross-references.

The diagram was checked at source level in both language pages. No Quarto render or browser validation is claimed.


### 12.11 Minimal mathematical formulations

The FR/EN pages now give three schematic formulations to make the conditioning boundary explicit:

- **LLM ICL:** autoregressive factorization of the generated answer conditioned on demonstrations and query, (p_\theta(y_{1:T}\mid D,x)=\prod_t p_\theta(y_t\mid D,x,y_{<t})).
- **TFM:** direct task prediction from labeled context rows and a query row, (\hat y_q=f_\phi(D_{ctx},x_q)).
- **TLP:** tabular encoder (E_\phi) followed by learned projector (g_\psi), with the LLM scoring candidate answer tokens (a_j) conditioned on text (s) and projected representation (h_q).

The TLP expression is explicitly labeled as a conceptual abstraction, not a full reconstruction of multi-view prompt construction. It makes no claim that the tabular encoder itself is an LLM or that the projector is a tokenizer embedding lookup.

Source-level validation confirms that all displayed math delimiters are balanced in both language pages. Quarto rendering remains unverified.


### 12.12 Training distributions and objectives: LLM, PFN and TLP

This section adds a training-objective comparison so that the shared term *in-context learning* is not mistaken for a shared pretraining mechanism.

#### Autoregressive LLM

The standard causal-LM pretraining objective is next-token negative log-likelihood over token sequences sampled from a text corpus:

\[
\mathcal L_{\mathrm{NTP}}(\theta)=-\mathbb E_{x\sim\mathcal D_{\mathrm{text}}}\sum_t\log p_\theta(x_t\mid x_{<t}).
\]

This objective fits a conditional sequence distribution. It should not be equated with all stages of modern LLM training; instruction tuning, preference optimization and auxiliary or multimodal objectives are separate. Bachmann and Nagarajan (ICML 2024) are useful for distinguishing teacher-forced training from autoregressive inference and for cautioning against assuming next-token prediction alone guarantees faithful planning.

#### Prior-data fitted tabular models

The TabPFN Nature paper describes training over synthetic datasets sampled from a prior. A model is optimized to predict held-out targets conditioned on training rows:

\[
\mathcal L_{\mathrm{PFN}}(\theta)=\mathbb E_{\mathcal D\sim p(\mathcal D)}[-\log q_\theta(y_{test}\mid X_{test},\mathcal D_{train})].
\]

The authors interpret the learned predictor as approximating the Bayesian posterior predictive distribution under the chosen prior over datasets and latent variables. The prior is not neutral: its synthetic task generator encodes assumptions about the relationships and noise processes the model sees. At inference, a new table's labeled rows condition the learned predictor; they are not a fresh weight-update stage.

#### TLP alignment training

The TLP alignment recipe pairs synthetic tables and query targets with table/task descriptions and labeling information. RandomSCM provides semantically anonymous tasks; WorldSCM uses LLM-authored schemas/descriptions to inject semantic context into synthetic tasks. The projector is trained fully and the tabular encoder and LLM are adapted with LoRA. The target sequence includes the class answer token and end-of-turn token. A compact schematic loss is:

\[
\mathcal L_{\mathrm{TLP}}=-\log p_{\theta,\psi}(a_{target},\mathrm{EOT}\mid D_{ctx},x_q,s).
\]

This is an explanatory abstraction; it omits multiple views, learned shared soft tokens and full prompt construction. TLP's alignment corpus is not the same object as TabPFN's prior over tabular tasks, and it is not the same as the base LLM's broad text pretraining corpus.

#### Comparative conclusion

| Dimension | LLM | TabPFN-like PFN | TLP |
|---|---|---|---|
| Training distribution | Text token sequences | Synthetic tabular datasets/tasks from a prior | Synthetic tabular tasks paired with semantic descriptions/rules |
| Main target | Next token | Held-out query target | Class answer token and end-of-turn |
| Learned capability | Conditional text continuation | Posterior-predictive-style tabular prediction under the prior | Alignment of tabular evidence, projected representations and language context |
| New-task inference context | Prompt demonstrations | Labeled table context rows | Table context/query plus projected latents and descriptive text |

Do not infer that the use of SCMs proves causal reasoning. SCMs specify the synthetic generator and its assumptions; predictive performance on generated tasks does not establish causal identification or valid intervention reasoning on real-world data.

**Source basis:** [TabPFN Nature paper](https://www.nature.com/articles/s41586-024-08328-6); [NVIDIA/Hugging Face TLP training description](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model); [Bachmann & Nagarajan, *The Pitfalls of Next-Token Prediction*, ICML 2024](https://proceedings.mlr.press/v235/bachmann24a.html). The formulas above are concise reconstructions of the respective objectives, not claims that the three papers use interchangeable notation or identical optimization setups.


### 12.13 TLP scope reconciliation: benchmark limits vs. runtime demonstration

A fresh read of the official NVIDIA Hugging Face model card and the NVIDIA-authored Hugging Face overview article exposes three distinct quantities that must not be collapsed into one hard-cap statement:

- The **model card's main evaluation** describes 31 benchmark tables designed for classification on up to 8 classes and supporting up to 8,192 context rows.
- The **overview article's limitations section** says the model is trained for classification tasks with up to 10 target classes.
- The **overview article's runtime section** describes a 71,000-row table in timing tests to illustrate the tokenization/prompt-length advantage over serializing rows into an LLM prompt. This is not the same as the 31-table quality benchmark and does not, by itself, establish a universal supported context cap.

The reader-facing FR/EN page now distinguishes the benchmark protocol, the stated training coverage and the runtime demonstration. It no longer describes eight classes and 8,192 rows as an unqualified universal maximum. The exact operational boundary should be checked against the pinned implementation/configuration and model version before deployment.

Sources: [official NVIDIA model card](https://huggingface.co/nvidia/Kumo-Labs-Tabular-Language-Predictor), Results section; [NVIDIA-authored overview article](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model), How TLP Works, Performance and Limitations sections. These are author/vendor sources, not independent reproduction.
