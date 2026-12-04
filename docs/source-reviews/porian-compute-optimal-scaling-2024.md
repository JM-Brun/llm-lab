# Source review — Porian et al. (NeurIPS 2024), compute-optimal scaling

**Canonical source:** `porian-compute-optimal-scaling-2024`
**Status:** partially scanned; integrated by reference into the Day 22 calendar story.

## Publication identity

The inspected PDF identifies this work as a paper in the **38th Conference on Neural Information Processing Systems (NeurIPS 2024)**. It is not merely an ICML workshop paper. The arXiv identifier is `2406.19146`; the conference PDF and DOI are recorded in the source registry.

## Inspected scope

- Abstract and Figure 1.
- Equations 1–4 and parameter-count conventions in §2.1.
- Model set, corpora and held-out evaluation in §2.2.
- IsoFLOP estimation, weighted log-space fitting and bootstrap uncertainty in §2.3.
- Table 1 and the main methodological comparisons in §§3.1–3.5.
- Author-released code and data repository.

This is a bounded inspection of the claims used in the story, not a full audit of all appendices or a reproduction of the analysis.

## Claims used in LLM Lab

| Claim | Primary locator | Qualification |
|---|---|---|
| Compute is approximated as (C approx 6ND) | Eq. 1, §2.1 | Approximation; (N) excludes embeddings and normally includes the output head |
| The compute-optimal model size is fitted as (N^*(C) approx N_0^* C^a) | Eqs. 2–4 | Empirical fit under a stated compute and training setup |
| RefinedWeb exponent estimates move from 0.835 to 0.497 across configurations | Figure 1 and Table 1 | The cosine-decay and optimizer-tuned configurations branch from the corrected-warmup setup |
| The experimental grid contains 16 models from 5M to 901M and uses 160M held-out tokens | §2.2 | Extrapolated optimal sizes at the Chinchilla compute budget are far beyond the observed model grid |

## Transfer limits

- The Kaplan-reproduction row uses a different output-head counting convention from later rows.
- The final two Figure 1 configurations are alternatives, not sequential modifications.
- High (R^2) values do not establish that the fitted power law remains valid outside the observed range.
- Confidence intervals quantify uncertainty under the paper's noise/interpolation and bootstrap procedure; they do not capture every model-specification or transfer uncertainty.
- The work does not establish a universal compute allocation or predict downstream capability.
- The project has not rerun the authors' code or independently reproduced the experiments.

## Editorial decision

Use this source as a worked example of methodological sensitivity in compute-optimal scaling. Keep the existing scaling-laws lesson as the canonical overview; the calendar story owns the specific empirical fit, its assumptions and its extrapolation limits.
