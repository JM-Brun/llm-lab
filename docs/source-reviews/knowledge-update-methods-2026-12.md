# Knowledge-update methods: continued pretraining, fine-tuning, editing, continual learning and retrieval

**Date:** 2026-12-16  
**Scope:** Comparative synthesis for the bilingual post-training lesson.  
**Status:** Abstract-level source comparison; not a full systematic review or reproduced benchmark.

## Why this comparison is needed

The post-training lesson already explains SFT, preference optimization, PEFT/LoRA, prompting and RAG. The missing distinction is between several different update operations often grouped under the vague phrase “adding knowledge”.

Keep three axes separate:
1. **Learning signal/objective:** next-token prediction, supervised target responses, preference signal, or a targeted edit objective.
2. **Update surface:** all or selected model parameters, added adapter parameters, or external data/indexes.
3. **Temporal strategy:** one-off adaptation or repeated acquisition with retention of previous capabilities.

## Comparative model

| Family | Update surface | Learning/update signal | Typical target | Persistence | Main evaluation concern |
|---|---|---|---|---|---|
| Continued pretraining (DAPT/TAPT) | Model parameters | Usually next-token prediction on additional unlabelled text | Domain or task-distribution adaptation | Persists in checkpoint | Domain gains versus general capability regressions |
| SFT | Model parameters, sometimes adapters | Supervised target-token loss | Instruction following, format, procedure, task behaviour | Persists in checkpoint | Demonstration coverage, generalization and regressions |
| PEFT / LoRA | Small trainable parameter subset added to or selected within model | Not a standalone objective; inherits SFT/pretraining/preference objective | Efficient parameter adaptation | Persists in adapter/checkpoint | Quality/cost trade-off, adapter interactions, regressions |
| Model editing | Targeted parameter intervention (method-dependent) | Edit-specific optimization/constraint | Local factual association or targeted behaviour | Persists in edited model | Reliability, generalization, locality, portability, consistency, edit accumulation |
| Continual learning | Repeated updates to model/adapter/memory, depending on method | A sequence of learning objectives and retention mechanisms | Evolving data/task stream | Persists across updates | Catastrophic forgetting, stability/plasticity, old-task retention |
| RAG / application memory | External corpus/index/records; fixed base parameters | Retrieval, selection and context transmission, not gradient descent | Fresh, traceable, frequently changing facts or state | Persists in external store | Retrieval recall, context faithfulness, provenance, stale/conflicting records |

This is a conceptual comparison, not a mutually exclusive taxonomy. A continual-learning system may use continued pretraining or SFT; LoRA may parameterize either; a model editor may maintain an external cache or use parameter interventions. Compare methods by operation and update surface, not by labels alone.

## Source-by-source contribution

### Gururangan et al. (ACL 2020), “Don’t Stop Pretraining”

The paper studies domain-adaptive pretraining and task-adaptive pretraining over four domains and eight classification tasks. It makes continued pretraining visible as a separate operation: the model continues language-model training on in-domain or task-distribution text before downstream task adaptation.

**Use:** distinguish continued next-token training from SFT on annotated instruction-response examples.

**Limit:** the abstract-level result is not evidence that continued pretraining universally improves modern generative LLMs, factual recall, or every downstream task. Full experimental tables and setup were not audited for this integration.

### Jin et al. (NAACL 2022), “Lifelong Pretraining”

The abstract frames pretraining as an incremental process over emerging corpora, including a stream of research papers and a chronological tweet stream. It provides a bridge from one-time domain adaptation to temporal adaptation.

**Use:** illustrate why continual learning is a maintenance problem over a sequence, not merely another name for fine-tuning.

**Limit:** only indexed first-page/abstract material was inspected; methods and full results were not audited.

### Meng et al. (NeurIPS 2022), ROME

ROME uses causal interventions to investigate factual predictions in GPT-style autoregressive Transformers. The authors report decisive roles for middle-layer feed-forward modules while processing subject tokens, then test rank-one MLP-weight updates to change factual associations.

**Use:** establish what a concrete parametric editing method actually changes, rather than describing editing as an abstract “fact replacement”.

**Limit:** the paper studies specific GPT-style models and factual-association tasks. It does not show that every kind of knowledge, or all factual knowledge in all LLMs, is stored at one localized MLP site. The full paper and experiments were not audited or reproduced in this integration pass.

### Meng et al. (ICLR 2023), MEMIT

MEMIT extends the ROME line toward mass editing by distributing parameter updates across multiple layers. The paper reports experiments scaling to thousands of associations on GPT-J (6B) and GPT-NeoX (20B).

**Use:** illustrate how a targeted edit approach is extended from a single association to batches of edits.

**Limit:** the reported scale is specific to the models and edit tasks evaluated. It is not a general guarantee that arbitrary facts can be safely inserted into any LLM. The full paper and benchmark protocols were not audited or reproduced.

### Gupta et al. (Findings ACL 2024), “Model Editing at Scale…”

The study evaluates sequential edits with ROME and MEMIT, tracking edit proficiency, fact forgetting and downstream performance. Its abstract reports progressive degradation as edits accumulate, followed by abrupt/catastrophic forgetting in the studied settings.

**Use:** challenge the simplistic claim that localized weight editing is a reliable database-like fact update.

**Limit:** do not generalize the reported behaviour to all model-editing methods. The full paper and experiments were not reproduced.

### Rosati et al. (NAACL 2024), “Long-form evaluation of model editing”

This work argues that next-few-token evaluations miss effects on longer generation. Its long-form protocol reports factual drift and consistency/locality issues for some evaluated methods.

**Use:** explain why edit success must be tested in complete answers and not only in a short completion.

**Limit:** only the abstract and bibliographic record were inspected in this pass; the full protocol and annotations were not audited.

### Wang et al. (TPAMI 2024), continual-learning survey

The abstract frames continual learning as incremental acquisition, updating, accumulation and use of knowledge, and identifies catastrophic forgetting as a central challenge.

**Use:** provide a general conceptual definition of continual learning and distinguish it from one particular training recipe.

**Limit:** this is a broad continual-learning survey, not an LLM-only source; only metadata and abstract were inspected.

### Hu et al. (2021), LoRA

The paper freezes pretrained weights and trains low-rank decomposition matrices, reducing the number of trainable parameters. This supports the distinction between which parameters are updated and what learning objective is optimized.

**Use:** retain LoRA as parameter-efficient adaptation, not as a separate knowledge-update objective.

**Limit:** quantitative claims are tied to the evaluated models/tasks; they are not universal hardware or quality guarantees.

## Synthesis and editorial decision

1. Keep the **Understand** route unchanged: this comparison enriches the existing post-training lesson, not the canonical token-to-output computation route.
2. Add a concise bilingual section to post-training, comparing continued pretraining, SFT, PEFT, model editing, continual learning and RAG.
3. Keep the RAG/memory page responsible for external storage, retrieval, transmission and use. Link to it rather than duplicating its architecture.
4. Keep the training loop and gradients pages responsible for optimization mechanics. This section compares purposes and update surfaces, not algorithm derivations.
5. Do not create a new canonical concept page or a new Build milestone from this source set.

## Evaluation checklist for any knowledge update

- **Targeted success:** does the intended fact, behaviour or domain capability improve?
- **Generalization:** does it survive paraphrases, indirect questions and new combinations?
- **Locality:** do untargeted facts and behaviours remain stable?
- **Retention:** do previously acquired capabilities remain usable?
- **Long-form consistency:** does the update remain coherent across a complete answer?
- **Temporal validity:** can stale information be superseded, traced and retracted?
- **Operational cost:** training, storage, inference latency, retrieval latency and maintenance.
- **Provenance:** can the system identify the source and version of the updated information?

No model was trained, edited or benchmarked for this dossier. No Quarto rendering, automated tests or CI runs are claimed.