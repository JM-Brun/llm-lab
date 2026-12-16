# Interview pilot — coverage and blueprint review

**Status:** design review; no question has been promoted to a canonical registry  
**Parent:** [question-bank design](interview-question-bank-design.md)  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

## 1. Review outcome

The eight-question pilot is coherent and LLM-specific, but the original 60-minute blueprint does not cover all eight prompts. It prioritizes attention, training, inference, one applied system diagnosis, benchmark critique and research design; tokenization and agent tool-use are left outside the timed sequence.

The current repository already contains enough canonical knowledge to ground the eight prompts. The main gaps are not missing ontology entries: they are unevenly consolidated learning evidence for agent diagnosis and experimental design, and the need to distinguish interview assessment from existing self-check exercises.

Recommendation: keep the eight prompts as a pilot pool, but use a six-question core blueprint with one optional substitution. Do not create the canonical question registry or validator until this coverage and timing model has been piloted.

## 2. Eight-question coverage matrix

| Proposed question | Existing canonical anchors | Existing learning support | Exercise overlap and assessment distinction | Evidence status / review action |
|---|---|---|---|---|
| `transformer-attention-mechanism` | `self-attention`, `attention-score`, `attention-weight`, `scaled-dot-product-attention`, `multi-head-attention`, `attention-mask` | Q/K/V and scaled-dot-product-attention bilingual pages; Transformer block implementation resource | Existing Transformer exercise asks architecture/context distinctions (BERT, decoder, encoder-decoder); it does not ask the candidate to derive attention or qualify interpretability. Keep interview prompt. | Strongest evidence set among pilot items: Vaswani et al. plus the Jain–Wallace / Wiegreffe–Pinter interpretability debate. |
| `tokenization-model-behaviour` | `tokenization`, `tokenizer`, `tokenizer-pipeline`, `tokenizer-training`, `tokenizer-evaluation`, `token-fertility`, `multilingual-tokenization`, `tokenizer-compatibility` | `fr/en/tokenization-strategies`, `fr/en/tokenizer-design-evaluation`, `fr/en/text-data`; Karpathy tokenizer video; Hugging Face Tokenizers course; multilingual tokenizer research records | No matching interview exercise was identified in the inspected exercise pages. Assess causal reasoning across segmentation, token budget, multilingual cost and downstream measurement—not a vocabulary quiz. | Good resource breadth. Sources include Ahia et al. (2023), Ali et al. (2024), Wegmann et al. (2025), Arnett et al. (2025), and TokLens (2026); source records are marked partially scanned. Review claims against primary papers before marking the question reviewed. |
| `pretraining-posttraining-objectives` | `training-objective`, `next-token-prediction`, `pretraining`, `post-training`, `fine-tuning`, `instruction-tuning`, `reinforcement-learning-from-human-feedback`, `direct-preference-optimization` | `fr/en/post-training`, `fr/en/llm-evolution`, `fr/en/training-loop` | The inspected Transformer exercise asks whether next-token prediction defines all Transformers; that is adjacent but not equivalent. Interview assessment should compare objective, data, parameter updates, behavioural effects and limits of causal attribution. | Canonical anchors exist. Add a focused evidence map across pretraining, SFT and preference optimization; avoid claiming post-training is a single objective or that preference tuning guarantees truthfulness. |
| `kv-cache-inference-tradeoffs` | `kv-cache`, `autoregressive-generation`, `inference-time-compute`, `quantization` | KV-cache explanation; generation and inference pages | No equivalent interview assessment in inspected exercises. Candidate must explain what is cached, memory scaling and workload-dependent trade-offs—not merely define a cache. | Technical evidence review already completed in the pilot evidence document; keep assumptions on GQA/MQA and the fact that attention over the cached prefix remains. |
| `rag-retrieval-generation-diagnosis` | `retrieval-augmented-generation`, `document-retrieval`, `context-injection` | RAG/memory boundaries lesson and extensive applied exercise; Ragas and ARES evidence | **High overlap in subject matter**: the existing exercise already asks for failure-chain diagnosis, controlled RAG experiments and metric interpretation. Preserve the interview question only if it tests a new, unseen incident and requires the candidate to prioritize hypotheses, specify observability, and defend an intervention under constraints. Do not reuse the exercise scenario or numbers. | Strong evaluation references (ARES; Ragas) but automated judges and metrics require human-validated controls. The interview case should include trace-level evidence and an ambiguous failure, not a textbook checklist. |
| `llm-benchmark-validity` | `held-out-evaluation`, `training-objective`; misconception `benchmark-does-not-prove-human-like-understanding` | `fr/en/experimental-evaluation`, `fr/en/llm-limits` | No exact exercise identified. Assess whether the candidate can distinguish score movement from capability improvement, detect contamination/variance/selection effects and define a credible replication. | The misconception registry provides a useful guardrail, but it does not replace a technical evidence set on contamination, benchmark saturation, uncertainty and external validity. Add a small evidence map before review. |
| `agent-tool-use-failure-analysis` | `agentic-system`, `tool-calling` | Canonical concepts exist; inspect agent/tool-use learning pages before finalizing links | No inspected exercise duplicates the prompt. Ask for diagnosis of a concrete tool loop, with tool traces, state transitions and stopping criteria. Avoid broad “what is an agent?” exposition. | **Evidence and learning-support gap:** collect primary/official sources for tool-call protocol, orchestration state, retries, termination and evaluation. Do not create new concepts unless the current graph genuinely lacks a required mechanism. |
| `llm-research-experiment-design` | Select method-specific anchors after choosing one fixed comparison (e.g. two PEFT methods, decoding strategies, or inference optimizations); reuse `held-out-evaluation` where appropriate | Existing experimental-evaluation and training/inference pages | The RAG exercise already contains a controlled experiment, so avoid another generic “design an experiment” prompt. Give a distinct LLM-specific decision and require controls, compute budget, outcome measures, uncertainty and reproducibility. | **Prompt too broad as written.** Narrow to a concrete comparison before drafting; otherwise it risks becoming a generic statistics/ML interview. Evidence must match the selected method. |

## 3. Exercise-overlap decisions

- **Transformer:** retain. Existing exercises test architecture distinctions, not the mathematical and mechanistic depth of the interview prompt.
- **RAG:** retain conditionally. The existing RAG exercise is already unusually comprehensive. Interview use must change the case, evidence available, and expected prioritization; otherwise it is a duplicate assessment.
- **Tokenization:** material overlap confirmed with its dedicated exercise hub; the interview version must test transfer to a constrained design decision rather than repeat the formative comparison.
- **Training/post-training, KV cache, benchmark critique, agent tool use:** no direct duplicate was found in the inspected exercise hubs. This is a bounded inspection, not a repository-wide proof of uniqueness.
- **Research experiment design:** narrow it to a concrete LLM method and ensure it does not simply reproduce the controlled-RAG experiment already taught.

## 4. Recommended first 60-minute blueprint

The current six-segment blueprint totals 60 minutes but omits tokenization and agent tool use. The revised blueprint should not attempt to ask all eight questions. Use six core questions and one substitution:

| Segment | Time | Question | Assessment objective |
|---|---:|---|---|
| Foundations | 9 min | Transformer attention | Mechanism, equation, assumptions and limitations |
| Model development | 9 min | Pretraining vs post-training | Objectives, data, adaptation and limits of inference |
| Representation | 7 min | Tokenization and model behaviour | Token fertility, multilingual effects and measurement |
| Inference | 9 min | KV cache trade-offs | Memory/latency reasoning under workload constraints |
| Applied diagnosis | 11 min | RAG failure case | Trace-based diagnosis and targeted intervention |
| Scientific judgement | 8 min | Benchmark validity | Evidence threshold for a capability claim |
| Research synthesis | 7 min | Candidate-led follow-up on the weakest/most relevant preceding answer | Clarify assumptions, propose a falsifiable next experiment |

**Total: 60 minutes.** The last segment is deliberately a structured follow-up, not a second broad research-design prompt. The interviewer should select a method-specific research-design probe only when the preceding discussion supplies a concrete technical context.

**Alternative substitution:** replace the RAG segment with `agent-tool-use-failure-analysis` for roles involving agentic systems. For an inference/systems emphasis, retain KV cache and use an inference optimization experiment as the final follow-up. This makes the blueprint adaptable without pretending one interview covers every LLM subdomain.

The candidate's questions and interviewer transitions must be accounted for in real administration. If the process reserves 5 minutes for candidate questions, reduce the technical segments by 5 minutes rather than silently exceeding the declared duration.

## 5. Changes required before questions become reviewable

1. **Tokenization:** add a short answer outline distinguishing token fertility, vocabulary coverage, byte/character normalization, multilingual allocation, context-window cost and downstream task evaluation. Require evidence rather than assuming fewer tokens always means better model quality.
2. **Pretraining/post-training:** distinguish objective, data distribution, optimization stage and behavioural evaluation. Include SFT and preference optimization without conflating them.
3. **Benchmark validity:** add a concrete benchmark result with at least one plausible confounder; ask what additional experiment would change the conclusion.
4. **Agent tool use:** create a trace-based scenario with a bounded tool schema, repeated call pattern, tool result and missing termination condition. Ask for competing diagnoses and a minimal intervention.
5. **Research design:** choose one LLM-specific comparison and fix the resource budget, evaluation set, controls and primary outcome before drafting the prompt.
6. **RAG:** replace the existing exercise's generic failure chain with a novel case; do not score recall of the lesson's checklist as research ability.

## 6. Scope and implementation decision

- Keep all eight prompts in the design document as the pilot pool.
- Use the revised six-question blueprint as the first timed test; the agent question is an explicit substitution.
- Do not yet create `data/interview_questions.yml`, `data/interview_blueprints.yml`, a new competency registry, a validator or a workflow.
- Next implementation should fully draft and calibrate the three missing high-value questions: tokenization, pretraining/post-training and benchmark validity. Then draft the agent substitution and narrow the research-design prompt.
- Mark evidence review as a desk review only. Existing source scan statuses remain unchanged; this document does not imply full literature review, code execution, benchmark reproduction, psychometric validation or external expert sign-off.

## 7. Repository inspection boundary

This review directly inspected the question-bank design, three-question pilot, canonical concept/resource/misconception/source registries, and the French Transformer and RAG exercise hubs. The overlap conclusions are limited to those inspected materials. A full site-wide duplicate search and a complete source-record audit remain outstanding.
