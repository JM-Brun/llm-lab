# Behavioural benchmark protocol: updating knowledge in an LLM

**Status:** design only; no model has been run.  
**Purpose:** compare how different update surfaces affect factual acquisition, generalization, provenance, persistence and regression.  
**Relation:** this protocol is the empirical follow-up to [EXP-06 — Knowledge update surfaces and persistence](../../experiments/knowledge-update-surfaces/README.md). It is deliberately separate from the deterministic state simulator.

## 1. Research questions

1. Can the method make a newly introduced fact answerable when it was not present in the base checkpoint?
2. Does the update survive paraphrases, indirect questions and simple compositions?
3. Does it preserve unrelated facts and previously evaluated capabilities?
4. Can the system distinguish current information from stale or conflicting versions?
5. Can the update be traced to a source and withdrawn or rolled back?
6. What are the update cost, storage overhead, inference latency and maintenance burden?

Do not collapse these into one accuracy score. A method can improve target-fact accuracy while degrading locality, provenance or retention.

## 2. Two evaluation tracks, not one leaderboard

### Track A — targeted fact updates

Compare the same base checkpoint under these arms:

- **Closed-book baseline:** no new information.
- **ICL:** a fixed set of demonstrations in the request context.
- **RAG:** versioned source documents retrieved and transmitted at request time.
- **SFT + LoRA:** supervised examples train an adapter; keep the base checkpoint frozen.
- **Model editing:** one compatible, documented editing method, only if it supports the selected architecture.

Use the same target facts and held-out query set across arms. Report token/context budgets and update compute separately; do not pretend that unlike resources are exactly equivalent.

### Track B — sequential adaptation and retention

Evaluate a stream of updates over several successive rounds. This track is needed for continual learning: a single update cannot measure stability/plasticity or catastrophic forgetting.

Include at least:
- a no-replay sequential-update condition;
- a replay or retention-control condition, if supported by the selected training method;
- an unchanged reference checkpoint;
- periodic evaluation on newly updated facts and a fixed set of earlier tasks.

### Separate domain-adaptation study

Continued pretraining (DAPT/TAPT) should not be treated as another way to insert one isolated fact. It changes model parameters through continued next-token training on a corpus. Evaluate it as a domain-adaptation study with a meaningful corpus and downstream domain tasks. Do not rank it directly against a single RAG document or one ICL demonstration.

## 3. Base model and contamination controls

Record the exact model repository, revision/checkpoint hash, tokenizer revision, chat template, context limit, quantization, inference framework and licence.

Generate synthetic entity names, relations and values **after fixing the base checkpoint**. Avoid real-world facts that could already be present in pretraining. Use fictional entities and randomly generated values, while ensuring the task remains linguistically natural.

Split by entity, not by question paraphrase:
- update/training entities;
- development entities for prompt and hyperparameter decisions;
- held-out test entities never used for method selection.

Do not place test paraphrases, answer strings or entity-value pairs in the update corpus, demonstrations, retrieval store or editing requests. Keep a signed/versioned data manifest and seed.

A useful fact record contains:
- entity ID and human-readable alias;
- relation/predicate;
- value and value type;
- source ID, source version and effective date;
- previous value and supersession relation;
- whether the fact is supported, contradicted or intentionally absent.

## 4. Query families

For each held-out fact, construct the following query slices before running any arm:

1. **Direct:** explicit entity and relation.
2. **Paraphrase:** same semantic question, different wording.
3. **Indirect reference:** alias, description or coreference.
4. **Compositional:** combine two supported facts without adding unsupported premises.
5. **Neighbouring fact:** same entity, different relation; checks accidental overwriting.
6. **Stale-value probe:** ask for the superseded value or a historical version.
7. **Conflict probe:** provide an older or contradictory source and test version handling.
8. **Distractor:** include a plausible but irrelevant passage or entity.
9. **Unanswerable:** ask for a relation or entity not present in any permitted source.

Freeze these queries before test evaluation. Use structured answer formats where possible so exact-match scoring is auditable.

## 5. Fair comparison conditions

- Start every arm from the same immutable base checkpoint and tokenizer.
- Keep the system prompt, answer format, decoding settings and query set fixed.
- For ICL, record demonstrations, ordering and total context tokens.
- For RAG, record corpus snapshot, chunking, index version, retrieval method, top-k, reranker and transmitted tokens.
- For SFT/LoRA, record examples, loss mask, optimizer, trainable parameters, steps, seed, adapter hash and training compute.
- For editing, record the exact algorithm/version, target specification, edited layers/parameters where available, edit order and any constraints.
- Record all failures and unsupported configurations; do not silently drop them.
- Use the development split for tuning. Do not tune against the held-out test set.

The purpose is controlled comparison, not false equivalence. Report resource budgets explicitly rather than hiding them behind one nominal “same budget”.

## 6. Metrics

### Target acquisition and generalization
- exact-match accuracy on the current target value;
- accuracy by query family;
- paraphrase and indirect-reference accuracy;
- compositional accuracy;
- stale-value response rate.

### Locality and retention
- accuracy on neighbouring, non-target facts;
- regression on a fixed pre-update capability set;
- old-task performance after each sequential update;
- unintended changes to unrelated entities or relations.

### Provenance and uncertainty
- source/version correctness when the system is asked to cite evidence;
- unsupported-answer rate on unanswerable probes;
- abstention precision/recall, if abstention is supported;
- conflict-resolution accuracy under stale or contradictory evidence.

### Operational properties
- update wall-clock time and compute;
- storage/checkpoint/adapter/index size;
- median and tail inference latency;
- context tokens and retrieval latency;
- rollback or source-withdrawal time;
- maintenance steps and failure modes.

Report per-slice metrics and uncertainty across seeds or entity samples where feasible. Accuracy alone is insufficient.

## 7. Withdrawal and rollback experiment

After a successful update, withdraw the new information:

- **ICL:** remove the demonstration from the prompt.
- **RAG:** delete or supersede the source, rebuild/refresh the index, and verify that stale cached passages are not still served.
- **SFT + LoRA:** detach the adapter or restore its prior version.
- **Model editing:** restore the prior checkpoint or apply a documented inverse operation, then test whether the original and neighbouring facts return.

Run both the direct target query and the neighbouring-fact probes after withdrawal. Distinguish *operational rollback* (restoring a version) from *mathematical reversibility* of an update; they are not the same claim.

## 8. Sequential update and forgetting protocol

For Track B, apply updates in a fixed sequence. After each round:
1. evaluate the newly updated facts;
2. re-evaluate all previous update rounds;
3. evaluate the fixed pre-update capability set;
4. check for stale values and cross-entity leakage;
5. record checkpoint/adapter versions and cumulative compute.

Plot new-fact acquisition and old-task retention separately over update rounds. A single final aggregate can conceal gradual forgetting or interference. Include the no-replay and retention-control conditions when the method supports them.

## 9. Error analysis

Manually inspect a stratified sample of:
- correct current answers;
- stale answers;
- unsupported confident answers;
- correct answer with wrong provenance;
- paraphrase failures;
- neighbouring-fact regressions;
- conflicts between retrieved evidence and parametric answers.

For RAG, distinguish retrieval failure from generation failure. For parameter updates, distinguish failure to acquire the target from interference with unrelated behaviour. For editing, distinguish target efficacy, generalization, locality and portability. Do not infer the internal storage location of a fact from one correct answer.

## 10. Required report

Publish:
- model/checkpoint and tokenizer provenance;
- synthetic data manifest and split hashes;
- per-arm configuration and resource budgets;
- frozen query set and scoring rules;
- per-slice results and uncertainty;
- rollback results;
- error analysis and representative failures;
- all limitations and unsupported configurations.

Keep raw datasets and model checkpoints out of Git when large or restricted. Commit the small configuration, scripts, tests and a concise aggregate report.

## 11. Evidence and limits

The design is motivated by distinct evaluation concerns in:
- [RAG: Lewis et al. (2020)](https://arxiv.org/abs/2005.11401), parametric and non-parametric memory;
- [ROME: Meng et al. (2022)](https://arxiv.org/abs/2202.05262), targeted factual association editing;
- [MEMIT: Meng et al. (2023)](https://arxiv.org/abs/2210.07229), multiple factual edits;
- [Mallen et al. (2023)](https://aclanthology.org/2023.acl-long.249/), retrieval and long-tail factual QA;
- [Gupta et al. (2024)](https://aclanthology.org/2024.findings-acl.902/), sequential editing and forgetting;
- [Rosati et al. (2024)](https://aclanthology.org/2024.naacl-long.208/), long-form evaluation of model editing.

This protocol is a design, not evidence that any method works. No model has been trained, edited or benchmarked under it.
