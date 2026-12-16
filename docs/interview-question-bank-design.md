# LLM interview question bank — design

**Status:** design proposal  
**Scope:** LLM-specific professional and research interviews  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

## 1. Purpose

Provide a curated, evidence-backed collection of assessment prompts that can be assembled into role-specific LLM interviews. The bank assesses whether a candidate can explain, reason about, implement, diagnose, evaluate, and research LLM mechanisms and systems.

It is not a generic interview repository, a replacement for the learning exercises, or a candidate-performance database.

## 2. Scope boundary

### In scope
- Tokenization, representations and context construction;
- Transformer architecture and attention;
- language-model training objectives, pre-training and post-training;
- fine-tuning and adaptation methods for LLMs;
- autoregressive generation, decoding and inference efficiency;
- KV cache, quantization and serving trade-offs;
- LLM evaluation, benchmark validity, robustness and failure analysis;
- retrieval-augmented generation and retrieval/generation diagnosis;
- agents, tool calling, orchestration and memory;
- multimodal LLMs;
- LLM-specific research methodology, experimental design and reproducibility;
- LLM safety, security and system-level reliability.

### Out of scope

General ML and data-science interview content belongs in the planned separate ML repository. This includes standalone questions on classical supervised/unsupervised learning, generic statistical learning theory, general-purpose optimization, generic algorithms, broad software engineering and generic MLOps.

Mathematics, probability, statistics, optimization or systems concepts may appear where needed to assess a concrete LLM mechanism or engineering decision. They must not become a back door for a general ML question bank.

## 3. Reuse existing canonical knowledge

The question bank must reference, not recreate, existing knowledge:
- 'data/concepts.yml': canonical concepts and their stable IDs;
- 'data/domains.yml': controlled LLM knowledge domains;
- 'data/misconceptions.yml': documented misconceptions, corrections and diagnostic questions;
- 'data/resources.yml': learning resources;
- 'data/sources.yml' and 'data/extractions/': provenance and extracted evidence;
- existing Practice exercises: learning and self-check activities that may inspire interview prompts.

The current controlled domains include:
- 'architectures-mechanisms'
- 'text-tokenization'
- 'mathematical-tools-geometry'
- 'probabilistic-foundations-training'
- 'inference-efficiency'
- 'scale-research'

Do not add an interview-only domain taxonomy. Do not duplicate concept definitions or misconception explanations in question records.

## 4. Distinguish the knowledge objects

| Object | Purpose | Canonical owner |
|---|---|---|
| Concept | Scientific meaning and relations | 'data/concepts.yml' |
| Misconception | Common false claim and correction | 'data/misconceptions.yml' |
| Learning resource | Explanatory or practical material | 'data/resources.yml' / pages |
| Practice exercise | Deliberate learning and self-check | Existing exercise pages |
| Interview question | Role-relevant assessment prompt | Proposed interview question bank |
| Interview blueprint | Timed composition of question IDs | Proposed interview blueprint data |
| Candidate answer and result | Personal preparation evidence | Private 'career-knowledge', not this repository |

An interview question may reuse the subject matter of an exercise, but it has a distinct assessment context, expected reasoning and rubric. Do not copy the exercise wholesale or treat an exercise score as an interview score.

## 5. Question record: proposed minimum contract

The first data contract should remain small. A question record needs:

| Field | Requirement | Notes |
|---|---|---|
| 'id' | Required | Stable semantic kebab-case ID |
| 'prompt.fr', 'prompt.en' | Required | Equivalent, unambiguous prompts |
| 'domain' | Required | Existing 'data/domains.yml' ID |
| 'question_type' | Required | Controlled assessment mode |
| 'difficulty' | Required | Calibrated level, not prestige wording |
| 'duration_minutes' | Required | Plausible response time |
| 'concepts' | Required | Existing concept IDs only |
| 'expected_answer' | Required | Key reasoning and essential answer elements |
| 'rubric' | Required | Observable criteria and anchored score levels |
| 'follow_ups' | Optional | Branching prompts with a clear assessment purpose |
| 'failure_modes' | Optional | Typical misconceptions or incomplete reasoning |
| 'evidence' | Required | Existing resource/source references where claims need grounding |
| 'status' | Required | Draft, reviewed, deprecated |

Avoid a separate competency registry in the MVP. Record the observable capabilities assessed by each question within its rubric. Promote a cross-question competency vocabulary only if interview assembly demonstrates a real need.

### Question types

Use a controlled vocabulary with a small number of modes:
- 'mechanism-explanation'
- 'mathematical-or-computational-reasoning'
- 'implementation-or-debugging'
- 'architecture-tradeoff'
- 'system-diagnosis'
- 'evaluation-and-benchmark-critique'
- 'experimental-design'
- 'research-problem'
- 'applied-case-study'

### Assessment rubric

Rubrics should assess observable evidence, not confidence or verbosity. The common dimensions are:
1. Technical correctness;
2. depth of mechanistic understanding;
3. mathematical or computational reasoning, when relevant;
4. quality of assumptions and trade-off analysis;
5. experimental or diagnostic discipline, when relevant;
6. awareness of limitations and uncertainty;
7. clarity of technical communication.

Not every question needs every dimension. Each rubric must specify which dimensions apply and what distinguishes weak, adequate and strong evidence.

## 6. Interview blueprint

An interview blueprint composes question IDs; it does not duplicate their content or expected answers.

Minimum fields:
- stable blueprint ID;
- target role family and seniority;
- intended duration;
- interview language;
- selected question IDs and order;
- time allocation per question;
- intended topic coverage;
- selection rationale;
- optional substitutions for alternative emphasis.

The blueprint should make the selection inspectable. Do not claim that a blueprint reproduces a named company's actual hiring process unless public evidence supports that claim.

## 7. Pilot question set

The following eight prompts are candidates for a manually reviewed pilot. They are not yet approved records in the canonical bank.

| ID proposal | Prompt | Existing concept anchors | Main assessment |
|---|---|---|---|
| 'transformer-attention-mechanism' | Explain scaled dot-product self-attention, including the roles of Q, K and V. What assumptions and limitations are hidden by the usual explanation? | 'self-attention', 'attention-score', 'attention-weight', 'scaled-dot-product-attention', 'multi-head-attention' | Mechanistic explanation and mathematical reasoning |
| 'tokenization-model-behaviour' | How can tokenizer design affect sequence length, multilingual behaviour and downstream model performance? | 'tokenization', 'tokenizer', 'token-fertility', 'multilingual-tokenization', 'tokenizer-evaluation' | Causal reasoning and measurement |
| 'pretraining-posttraining-objectives' | Distinguish pre-training and post-training objectives. What capabilities can each stage encourage, and what can the comparison fail to establish? | 'training-objective', 'next-token-prediction', 'pretraining', 'post-training', 'fine-tuning' | Objective analysis and limits of inference |
| 'kv-cache-inference-tradeoffs' | Explain how a KV cache changes autoregressive inference. Analyse its memory and latency trade-offs under different serving conditions. | 'kv-cache', 'autoregressive-generation', 'inference-time-compute', 'quantization' | Mechanism and systems trade-offs |
| 'rag-retrieval-generation-diagnosis' | A RAG system returns an incorrect answer. Design a diagnostic procedure that separates retrieval, context construction and generation failures. | 'retrieval-augmented-generation', 'document-retrieval', 'context-injection' | System diagnosis and experimental design |
| 'llm-benchmark-validity' | A new model scores higher on a benchmark. What evidence is needed before claiming a genuine capability improvement? | 'held-out-evaluation', 'training-objective' (plus validated evaluation resources) | Evaluation validity, confounding and reproducibility |
| 'agent-tool-use-failure-analysis' | An agent repeatedly calls tools without completing a task. How would you identify the failure mode and test a corrective intervention? | 'agentic-system', 'tool-calling' | Failure analysis and controlled experimentation |
| 'llm-research-experiment-design' | Design a reproducible experiment to compare two LLM adaptation or inference strategies under a fixed resource budget. | Relevant method-specific concepts selected after narrowing the experimental scenario | Research design and evidence quality |

The anchor list is a starting point, not a guarantee that every listed concept is the sole or complete dependency. Before records are accepted, verify every ID against the current concept registry and add only concepts that genuinely support the prompt.

The benchmark and experiment-design prompts need especially careful scoping: avoid turning them into generic statistics or generic ML interviews. Their subject must remain a specific LLM capability, method, or system.

## 8. First role blueprint: LLM Research Scientist / Applied Scientist

A 60-minute pilot can be assembled from the question bank after question review:

| Segment | Time | Assessment purpose |
|---|---:|---|
| Transformer mechanism | 10 min | Foundational mechanistic depth |
| Training and post-training | 10 min | Understanding of model objectives and adaptation |
| Inference trade-offs | 10 min | Systems reasoning |
| RAG or agent diagnosis | 12 min | Applied system-level reasoning |
| Benchmark critique | 8 min | Scientific judgement |
| Research experiment design | 10 min | Research maturity and reproducibility |

This is a target blueprint for testing the bank, not a claim about a specific employer's interview format. Alternative blueprints should be created for LLM Engineer, Inference/Systems Engineer and RAG/Agent Engineer only after the first one has been reviewed.

## 9. Quality gates

A question may be marked 'reviewed' only when:
- its prompt is precise, answerable and genuinely LLM-specific;
- its concepts and domain references resolve to canonical IDs;
- its expected answer distinguishes essential from optional points;
- its rubric contains observable, anchored criteria;
- follow-ups deepen or disambiguate assessment rather than merely increase difficulty;
- factual and technical claims are supported by traceable evidence;
- difficulty and duration have been calibrated through a pilot;
- French and English prompts are semantically equivalent;
- it is not a duplicate of another question or exercise.

A blueprint may be marked reviewed only when all referenced questions are reviewed, time allocations sum to the declared duration, and topic coverage and selection rationale are explicit.

## 10. Implementation sequence

1. Review and approve this scope and contract.
2. Check all pilot concept IDs and identify missing canonical knowledge (do not create duplicate concepts).
3. Review existing source and resource references for each prompt.
4. Draft a small number of full question records with expected answers and anchored rubrics.
5. Assemble one 60-minute role blueprint.
6. Only then add the canonical registry and a focused validator following existing 'site/tools/check_*.py' conventions.
7. Add a dedicated workflow or skill only if the pilot exposes a recurring procedure that the existing knowledge-change workflow cannot own.

## 11. Architectural invariants

Workflows define procedures; skills distribute/orchestrate responsibilities; registries define canonical data; validators control invariants.

Do not create a parallel ontology, competency database, interview application, general ML question bank, candidate profile store, or workflow-per-category. The public LLM Lab repository contains generic, reusable interview knowledge only. Personal answers, scores, progress and target-company application history remain private in 'career-knowledge'.
