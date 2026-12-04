# Source review — Nakkiran et al. (2021), Deep double descent

**Canonical source:** `nakkiran-deep-double-descent-2021`
**Status:** partially scanned; integrated by reference into the bilingual `double-descent` lesson.

## Inspected scope

- Journal metadata, abstract and relationship to the earlier ICLR 2020 version.
- Introduction and the distinction between the classical bias–variance intuition and the under-/over-parameterized regimes.
- Definition 2.1 and the informal generalized double-descent hypothesis.
- Experimental setup for ResNets, CNNs and Transformers.
- Model-wise results, including Figure 8 and its Transformer translation caption.
- Discussion of label noise, early stopping and the still-open mechanism.
- The paper's pointer to the raw experimental data.

This is a bounded claim-driven inspection, not a full scan of all appendices or every experiment.

## Claims used in LLM Lab

| Claim | Primary locator | Qualification |
|---|---|---|
| Effective model complexity depends on the training procedure and data distribution, not just parameter count | Definition 2.1, §2 | The near-zero tolerance is heuristic; the authors use 0.1 in experiments |
| Test loss can rise and fall again as Transformer embedding dimension increases | Figure 8, §5 | Encoder–decoder translation; IWSLT'14 and subsampled WMT'14; Adam, 80k steps, 10% label smoothing, no dropout |
| The generalized hypothesis is not a theorem | Hypothesis 1 and discussion, §2 | The critical interval and mechanism are not fully characterized |

## Transfer limits

- Figure 8 is a neural machine-translation experiment, not decoder-only GPT pretraining; it uses Adam, so the paper's separate intuition about SGD's implicit bias is not a demonstrated explanation of this result.
- Do not turn the observed curve into a universal rule about increasing LLM parameter counts.
- Do not equate raw parameter count with effective model complexity.
- Label noise accentuates several reported peaks but is not necessary for every observed peak or plateau.
- The project has not downloaded, rerun or independently reproduced the raw experiments.
- Figures are linked/referenced, not copied; no figure reuse rights were established.

## Editorial decision

The source supports a distinct lesson on double descent because it provides an empirical phenomenon and a nontrivial operational notion of effective model complexity not covered by the existing training-loop lesson. It does not justify a general law or a prescriptive model-sizing rule.
