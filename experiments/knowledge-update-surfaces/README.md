# EXP-06 — Knowledge update surfaces and persistence

## Question

When a fact changes from “17 days” to “23 days”, where is the update recorded, what remains after the request ends, and how can the change be withdrawn?

**Structural hypothesis:** ICL, RAG, parameter adapters, weight editing and continual learning modify different state. Their persistence and withdrawal procedures differ.

## Baseline and method

The initial state contains one fully synthetic fact: Project ORBIT's retention period is 17 days. Six isolated scenarios represent an update to 23 days:

1. an ICL demonstration injected into the context;
2. an external document updated for RAG;
3. an SFT/LoRA adapter attached and detached;
4. a parameter edit followed by restoration of the original checkpoint;
5. a new checkpoint after continued pretraining;
6. a successive update in a continual-learning process.

The program records before/after states, versions and withdrawal operations. It does not execute a model. The implementation and tests have been added to the repository, but they have **not been run in this integration pass**.

## What the experiment makes observable

| Method | Model state modified | Represented persistence | Represented withdrawal |
|---|---|---|---|
| ICL | Request context | Temporary | Clear the context |
| RAG | External store | Persists outside the model, if retrieved | Remove/supersede the source and reindex |
| SFT with LoRA | Adapter artifact | While the adapter is attached | Detach or restore its version |
| Model editing | Parameter checkpoint | In the edited checkpoint | Restore an earlier checkpoint |
| Continued pretraining | Checkpoint trained on an updated corpus | In the new checkpoint | Restore an earlier checkpoint |
| Continual learning | State maintained across successive updates | Depends on the strategy and architecture | Roll back to an earlier version; test retention |

## Interpretation boundaries

This simulator represents **state surfaces**, not method effectiveness. The adapter is an abstract object: no LoRA matrix, gradient or SFT loss is computed. Likewise, a newer corpus does not guarantee that the model learned a particular fact. Continual learning does not guarantee preservation of earlier capabilities.

The experiment measures neither answer quality, generalization, catastrophic forgetting, edit locality nor context faithfulness. It complements [EXP-05 — RAG information flow](../rag-information-flow/README.md), rather than replacing it.

## Reproduction

From the repository root:

```bash
uv run python experiments/knowledge-update-surfaces/run.py
uv run pytest tests/unit/test_knowledge_update_surfaces.py
```

The script generates [the JSON report](../../reports/knowledge-update-surfaces.json).

## Later empirical phase

To measure behavioural effectiveness, a separate protocol is needed on a real model and controlled fact set, with a closed-book baseline, ICL, RAG, SFT/LoRA and, if a compatible implementation is available, a model-editing method. It should measure target-fact accuracy, paraphrases, neighbouring facts, provenance, long-form consistency, cost/latency and retention on earlier tasks. Methods should only be compared when checkpoints, data, budgets and evaluation conditions are explicitly documented.
