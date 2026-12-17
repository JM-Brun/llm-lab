# LLM knowledge boundaries: memorization, generalization, context and retrieval

**Review date:** 2026-12-16  
**Status:** partial source review; bilingual page integration completed at source level  
**Primary destination:** existing Deepen page, [RAG, memory, and context transmission](../../site/en/rag-memory-boundaries.qmd) / [RAG, mémoire et transmission au contexte](../../site/fr/rag-memory-boundaries.qmd)

## 1. Question and editorial decision

The question is not simply whether an LLM "has knowledge". It is how information enters the system, what changes during training, how it is accessed at inference, and what evidence can justify claims about memorization or generalization.

**Editorial decision:** extend the existing RAG/memory/context page rather than create a new Deepen page or a new taxonomy category. The existing page already owns the lifecycle from external storage through retrieval, transmission and model use, and already distinguishes ICL from storage and search. Parametric knowledge is the missing adjacent boundary, not a separate learning route.

No new canonical concept, mandatory Understand prerequisite, Build milestone, or computation-graph node is introduced. This is a conceptual comparison of information pathways and learning mechanisms, not a new computational graph.

## 2. Working distinctions

| Term | Operational meaning in this review | What it must not be confused with |
|---|---|---|
| Parametric knowledge | Information or regularities usable from the trained model without a query-time external source | An explicit symbolic database or a directly inspectable fact store |
| Memorization | Dependence of model behaviour on training exposure; operational definitions include exact recall and distributional/statistical dependence | A synonym for every correct answer |
| Generalization | Applying learned regularities to inputs or combinations not encountered identically | A guarantee of correctness or universal out-of-distribution competence |
| In-context learning | Prediction changes in response to examples/instructions supplied in the current context, without parameter updates in standard ICL | Retrieval, persistent storage, or fine-tuning |
| Non-parametric/external memory | Documents or records retained outside model weights and made available by retrieval/tooling | Model knowledge before transmission |
| Context transmission | Supplying selected information to the current model computation | Proof that the model will interpret or follow it correctly |
| Parametric adaptation | Updating weights through fine-tuning, continual learning or model editing | A prompt-only intervention |

The system-level lifecycle is:

`external source → storage/index → retrieval/selection → transmission → model use`

This runs alongside:

`training data → parameter updates → parametric behaviour`

and:

`prompt examples/context → current activations → current prediction`

These paths can interact, but they are not interchangeable.

## 3. Source comparison

### 3.1 Knowledge mechanisms survey — Wang et al., Findings EMNLP 2024

The survey organizes knowledge mechanisms around utilization and evolution. Its abstract distinguishes memorization, comprehension, application and creation, and discusses the fragility of parametric knowledge.

**Distinct contribution:** a broad conceptual lens for asking not only what information is present, but how it is used and changes over time.

**Limit:** this is a survey taxonomy, not a universally accepted ontology or a directly measurable partition of a model's weights. The full paper's mechanism-level evidence was not exhaustively audited for this integration.

Source: https://aclanthology.org/2024.findings-emnlp.416/

### 3.2 Knowledge boundary survey — Li et al., ACL 2025

The survey formalizes the idea of a knowledge boundary and reviews motivations, methods for identifying it, and mitigation strategies. Its abstract states that LLMs can store large amounts of knowledge while still failing to memorize or use some of it reliably.

**Distinct contribution:** shifts the question from "what does the model know?" to "under what conditions can a model identify, access and use information?"

**Limit:** the full four-part taxonomy and its complete supporting studies were not exhaustively reconstructed here. Use the paper as a research map, not as proof of one settled definition.

Source: https://aclanthology.org/2025.acl-long.256/

### 3.3 Generalization versus memorization — Wang et al., ICLR 2025

The paper introduces *distributional memorization*, measuring a relationship between model output probabilities and the frequency of semantically related task input/output n-gram pairs in pretraining data. In Pythia models trained on The Pile, it compares factual QA, world-knowledge understanding, translation and mathematical reasoning. Its abstract reports a stronger memorization effect for factual QA, while translation and reasoning tasks show more generalization in the studied setup.

**Distinct contribution:** provides an operational approach to trace task performance back to patterns in the pretraining corpus, instead of treating memorization as a binary label.

**Limit:** findings are scoped to the studied models, corpus, task-gram measure and tasks. They do not establish that all factual QA is memorized or that all reasoning generalizes.

Source: https://proceedings.iclr.cc/paper_files/paper/2025/hash/7cdf000d22c6cda21f3cbd7467aaf26f-Abstract-Conference.html

### 3.4 Parametric and non-parametric memories — Mallen et al., ACL 2023

The paper evaluates factual open-domain QA on PopQA and EntityQuestions, with attention to entity popularity. It reports weaker closed-book performance for less popular entities and substantial gains from retrieval on long-tail facts. It also reports that misleading retrieved passages can hurt on popular-entity questions.

**Distinct contribution:** a concrete empirical case for complementarity rather than a blanket preference for either model parameters or retrieval.

**Limit:** the paper concerns factual entity-centric QA, and uses popularity as a proxy for exposure. It does not directly inspect each model's training corpus and its results should not be generalized to all knowledge types or RAG architectures.

Source: https://aclanthology.org/2023.acl-long.546/

### 3.5 Induction heads and ICL — Olsson et al., 2022

The paper proposes induction heads as a mechanism for sequence continuation patterns such as `[A][B] ... [A] -> [B]`. It reports causal evidence in small attention-only Transformers and correlational evidence in larger models with MLPs.

**Distinct contribution:** a mechanistic bridge between pretraining dynamics and the ability to exploit examples in context.

**Limit:** this is not a complete explanation of ICL in modern LLMs. The evidence strength differs by model class; do not state that induction heads are the sole mechanism.

Source: https://arxiv.org/abs/2209.11895

### 3.6 Knowledge expansion survey — Wang et al., L2M2 2025

The survey covers continual learning, model editing and retrieval-based explicit adaptation, and discusses consistency and scalability.

**Distinct contribution:** clarifies that "adding knowledge" is not one operation: it may change parameters, retrieve external documents, or use explicit adaptation paths.

**Limit:** the full taxonomy and comparative evaluations were not exhaustively audited; no method ranking is claimed.

Source: https://aclanthology.org/2025.l2m2-1.12/

## 4. Synthesis: why a correct answer does not identify its source

At least four pathways can produce a correct answer:

1. A pattern or fact is usable from the trained parameters.
2. The model generalizes from learned regularities to the current input.
3. The current context contains the answer or demonstrations that shape the response.
4. An external system retrieves and transmits evidence.

These pathways can combine. A model may use parametric knowledge to interpret a retrieved passage, or context examples to infer a task rule. A correct answer can also occur by chance. Output accuracy alone does not identify which pathway caused it.

Likewise, a failure is ambiguous: the fact may not be represented, may be inaccessible from the prompt formulation, may be overridden by conflicting context, may be ignored, or may be expressed incorrectly.

## 5. Diagnostic experiment design

Use the same model, query and evaluation protocol while varying only the information pathway:

| Condition | Intervention | Diagnostic question |
|---|---|---|
| Closed-book | No external evidence | What can the trained model answer without query-time evidence? |
| Storage only | Store a document, do not search | Does mere external availability affect the model? It should not. |
| Retrieved, not transmitted | Retrieve but do not expose result to model/tool | Does retrieval alone affect the output? It should not. |
| RAG | Supply retrieved passage with provenance | Can the model use supplied evidence? |
| ICL | Supply examples of a rule/task | Can the model adapt its behaviour in the current context? |
| Parametric update | Fine-tune/edit, then remove the source from context | Did the parameter update change later closed-book behaviour? |

Measure more than exact-match accuracy:
- paraphrase robustness and sensitivity to question wording;
- rare versus popular entities;
- temporal freshness and source conflicts;
- evidence attribution and faithfulness to supplied passages;
- abstention when evidence is absent;
- distractor resistance and context position effects;
- generalization to held-out combinations/tasks;
- regressions on previously correct answers after model editing or continual learning.

For memorization studies, corpus contamination and exposure-frequency proxies must be considered. For generalization studies, hold out genuinely novel combinations or task structures. A test set being new to the evaluator does not prove that its facts or patterns were absent from pretraining.

## 6. Pedagogical integration

The bilingual RAG/memory page now adds four nested subsections:
- parametric knowledge, memorization and generalization;
- parameters, active context and external memory;
- ICL as learned behaviour expressed through current context;
- controlled tests for distinguishing information pathways.

The addition deliberately preserves existing page ownership:
- the Understand ICL lesson remains the canonical first explanation of prompt-conditioned adaptation;
- the RAG/memory page owns the system lifecycle and the boundary between internal parameters and external information;
- the post-training lesson owns parameter adaptation procedures;
- the causal-inference lesson is not used to equate statistical generalization with causal reasoning.

No new concept registry entry or edge in the canonical autoregressive computational graph is justified by this comparison.

## 7. Validation and evidence boundaries

- Official proceedings/abstract pages and the ACL Anthology PDF text for Mallen et al. were inspected.
- The full survey taxonomies were not all exhaustively audited.
- No models were probed, no datasets were reproduced, and no training corpora were inspected.
- The bilingual page changes were checked at source level only; no Quarto render or automated site tests are claimed.
- Source records are marked partially scanned where only bibliographic metadata, abstracts or bounded paper sections were inspected.

## 8. Sources

- Li et al. (2025), https://aclanthology.org/2025.acl-long.256/
- Wang et al. (2024), https://aclanthology.org/2024.findings-emnlp.416/
- Wang et al. (2025), https://proceedings.iclr.cc/paper_files/paper/2025/hash/7cdf000d22c6cda21f3cbd7467aaf26f-Abstract-Conference.html
- Mallen et al. (2023), https://aclanthology.org/2023.acl-long.546/
- Olsson et al. (2022), https://arxiv.org/abs/2209.11895
- Wang et al. (2025), https://aclanthology.org/2025.l2m2-1.12/
