# Synthetic decoding-distribution investigation

**Question:** for one fixed vector of synthetic logits, how do temperature, greedy selection, categorical sampling, top-k and top-p change the next-token distribution and observed selections?

**Pre-specified expectations:**

- Lower temperature reduces entropy and higher temperature increases it for this non-uniform fixed logit vector.
- Greedy decoding always selects the maximum-probability token; it does not sample.
- Seeded categorical samples approximate the configured distribution, with finite-sample deviations.
- Top-k keeps a fixed number of candidates; top-p keeps the smallest probability-ranked set whose cumulative mass reaches its threshold. Their candidate counts can therefore differ.
- Filtering renormalizes the retained probabilities. Retained mass is measured before this renormalization.

From the repository root after `uv sync --locked --dev`:

```bash
uv run --locked python experiments/decoding-distribution/run.py
```

The script emits JSON containing the input, policy settings, theoretical probabilities, entropy, retained mass, empirical sample counts/frequencies and runtime environment. Sampling uses Python's `random.Random` with seed 42 and 10,000 draws per sampled scenario, so the sampling stream does not depend on NumPy's random-generator implementation. The [report](../../reports/decoding-distribution.md) records one run and its limits.

This remains a synthetic-logit experiment: the random stream is seeded and no model, tokenizer, corpus, checkpoint or train/test split is used. It demonstrates the mechanics of decoding policies, not the quality or factuality of generated text. Floating-point metadata can differ across platforms.
