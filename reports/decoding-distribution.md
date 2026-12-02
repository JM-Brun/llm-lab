# Synthetic decoding distribution: temperature, selection and truncation

**Question and baseline.** For fixed synthetic logits `[2, 1, 0, -1]`, compare greedy selection and seeded categorical sampling at temperature 1, temperatures 0.5 and 2, top-k=2, and top-p=0.9. No dataset, tokenizer, checkpoint, fitted model or data split is used.

**Method.** Temperature rescales logits before softmax. Greedy selects the argmax and is deterministic. Sampling draws 10,000 categorical outcomes per sampled scenario with Python `random.Random(seed=42)`; cumulative probabilities map each uniform draw to a token. Top-k and top-p are applied to the temperature-scaled distribution, then renormalized. Entropy is measured after filtering; retained mass is measured under the pre-filter distribution. Empirical frequencies are compared with the configured probabilities.

## Theoretical distribution and observed samples

| Strategy | Temperature | Filter | Candidates retained | Entropy (nats) | Pre-renormalization mass |
|---|---:|---|---:|---:|---:|
| Greedy | 1.0 | none | 4 in policy distribution | 0.9475 | 1.0000 |
| Sampling | 1.0 | none | 4 | 0.9475 | 1.0000 |
| Sampling | 0.5 | none | 4 | 0.4554 | 1.0000 |
| Sampling | 2.0 | none | 4 | 1.2451 | 1.0000 |
| Sampling | 1.0 | top-k=2 | 2 | 0.5822 | 0.8808 |
| Sampling | 1.0 | top-p=0.9 | 3 | 0.8324 | 0.9679 |

Greedy chooses token index 0, the argmax. For the unfiltered temperature-1 distribution, the seeded sample counts are `[6410, 2444, 812, 334]` out of 10,000; the empirical frequencies are close to, but not identical to, the theoretical probabilities. The top-k and top-p cases retain different numbers of candidates (two versus three), illustrating that the filters are not interchangeable.

## Interpretation

For this fixed vector, lower temperature concentrates probability and reduces entropy; higher temperature spreads probability and increases entropy. Greedy and sampling use the same underlying distribution but different selection rules. Top-k fixes the candidate count, whereas top-p adapts it to the cumulative probability mass. After truncation, the surviving probabilities are renormalized, so their post-filter values must not be confused with the original retained mass.

## Reproduction and limits

Run `uv run --locked python experiments/decoding-distribution/run.py` from the repository root. The machine-readable [JSON output](decoding-distribution.json) records the seed, sample counts, frequencies and software environment.

This is one synthetic logit vector and one seeded run per sampled scenario. The frequency comparison is a reproducibility check, not a statistical study across prompts or models; no uncertainty interval or generalization claim is warranted. No generated text is evaluated, and no claim is made about quality, factuality, calibration or model capability. A model-level study would require a named checkpoint/tokenizer, a justified prompt sample, pre-specified output metrics, repeated seeds and an analysis of quality/diversity trade-offs.
