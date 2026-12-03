# EXP-05 — RAG information-flow boundaries

## Question and hypothesis

At which points does an externally available fact become retrievable, enter the model input, and get used by a consumer?

**Hypothesis:** each stage is a separate condition. Availability, storage, indexing, and retrieval do not by themselves imply transmission; transmission makes content available to the consumer but does not guarantee its use.

## Baseline and controlled system

The baseline is the same synthetic source document with no downstream stage enabled. Six deterministic scenarios isolate the successive boundaries:

1. available only;
2. stored but not indexed;
3. indexed but the query retrieves no document;
4. retrieved but not transmitted;
5. transmitted but deliberately not used by the consumer;
6. transmitted and used by the consumer.

The source contains one artificial fact: `Project ORBIT retention period is 17 days.` The query is fixed: `What is the ORBIT retention period?`

## Method and data

The experiment is fully local and deterministic. It uses:

- one synthetic document, with no external corpus or personal data;
- a case-folded lexical inverted index;
- retrieval ranked by token overlap, with document ID as a deterministic tie-breaker;
- an explicit context assembly step;
- a tiny rule-based reader that extracts the stated number of days.

The reader is intentionally **not a language model**. It is a transparent probe that makes the final "used" state observable without implying that an LLM was executed. Each scenario records a trace for the stages available, stored, indexed, retrieved, transmitted, and exploited.

## Results

The full successful path returns `17 days`. The controls show:

| Scenario | Retrieved? | Context transmitted? | Context used? | Answer |
|---|---:|---:|---:|---|
| Available only | No | No | No | unknown |
| Stored, not indexed | No | No | No | unknown |
| Indexed, query misses | No | No | No | unknown |
| Retrieved, not transmitted | Yes | No | No | unknown |
| Transmitted, not used | Yes | Yes | No | unknown |
| Transmitted and used | Yes | Yes | Yes | 17 days |

The JSON report includes the stage-by-stage trace for every condition. The experiment is deterministic; repeated stochastic trials and uncertainty intervals are not applicable to this fixed state-transition demonstration.

## Error analysis and interpretation

The negative controls deliberately break one transition at a time. In particular:

- retrieval without transmission leaves the consumer with an empty context;
- transmission without use leaves the fact available but unused;
- a failed lexical query is a retrieval failure, not evidence that the source is absent;
- a successful extraction proves only that this rule-based reader can parse this synthetic fact.

This experiment operationalizes the system boundary between external information and model input. It does **not** measure whether an LLM attends to, understands, or faithfully uses a retrieved passage.

## Reproduction

From the repository root, after `uv sync --locked --dev`:

```bash
uv run --locked python experiments/rag-information-flow/run.py
uv run --locked pytest tests/unit/test_rag_information_flow.py
```

The script prints the report and refreshes [the machine-readable trace](../../reports/rag-information-flow.json).

## Limitations

- One synthetic document and one fact are used.
- Lexical overlap is not semantic retrieval; embeddings, chunking, reranking, metadata filters, context budgets, and source updates are not modeled.
- The consumer is a rule-based extractor, not an LLM or an evaluation of LLM behavior.
- No factuality, answer quality, calibration, robustness, or generalization claim is evaluated.
- No model parameters are trained or updated.
- This is a pipeline-boundary demonstration, not a production RAG implementation or benchmark.
