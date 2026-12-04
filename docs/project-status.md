# Project status

This is a high-level inventory; the [learning path](learning-path.md) owns curriculum order, module-level status, and evidence, while the [roadmap](roadmap.md) owns priorities. The [critical project evaluation (2026-12-03)](audits/critical-project-evaluation-2026-12-03.md) is a strategic diagnosis, not a status registry or parallel backlog. Update this summary when the underlying evidence or scope changes. A historical snapshot in either document is not a replacement for the current inventory.

| Area | Implemented and tested | Demonstrated | Still planned or incomplete |
|---|---|---|---|
| Learning site | Bilingual Quarto lessons, metadata and local-link checks | Site builds in CI; selected FR/EN pages receive rendered browser audits | Owner-led editorial reading is progressive; remaining visual/accessibility checks are scoped to active page issues. No external learner pilot or novice-review programme is planned; the former pilot protocol is retained as historical design material only |
| Inference | NumPy GPT configuration, attention, Transformer block, model, generation and decoding filters; unit and causal-invariance tests; GPT-2 parameter mapping with reference-parity tests against Hugging Face GPT-2 (G9) | Seeded, random-weight inference; mechanics only, not useful language generation | Loading and comparing the published GPT-2 checkpoint (A1) or a trained checkpoint |
| Data and learning | Sliding input/target windows; cross-entropy and gradient helpers | Small hand-checkable windows and numerical tests | Complete corpus/tokenizer pipeline, optimizer, training loop and held-out evaluation |
| Experiments | Small synthetic decoding-distribution investigation | [Recorded configuration, result and limitations](../reports/decoding-distribution.md) | Model-level evaluation, data-backed experiments and claims about language quality |
| Reproduction | Python lockfile and automated quality checks; Quarto version pinned in CI | CI checks the configured properties | Clean-environment results depend on platform and external documentation dependencies; browser review remains separate |
| Reuse | Terms for project-owned code and prose in [LICENSE.md](../LICENSE.md) | Scope and exceptions documented | Rights and provenance of visual assets and externally sourced material remain under review |

## Pedagogical progression: prediction, scoring, learning and generalization — 2026-12-02

This section records the current content sequence. It is separate from the implementation status in the table above: adding a pedagogical explanation of optimization does not mean the NumPy GPT implementation now supports end-to-end parameter training.

### Integrated

- The shared conditional distribution is now taught as the common computational result used by generation, observed-token scoring and training; these remain distinct operations.
- [PR #1968](https://github.com/JM-Brun/llm-lab/pull/1968) — merged: likelihood underflow and accumulation in log space.
- [PR #1969](https://github.com/JM-Brun/llm-lab/pull/1969) — merged: cross-entropy, expected code length and the KL-divergence decomposition.
- [PR #1970](https://github.com/JM-Brun/llm-lab/pull/1970) — merged: chain rule, shared-path gradient accumulation and a gradient reaching an early-layer parameter.
- [PR #1974](https://github.com/JM-Brun/llm-lab/pull/1974) — merged: quadratic learning-rate stability, curvature and conditioning, with the exact scope of the convex-quadratic bound stated.
- The canonical calendar manifest maps Days 18–20 to existing likelihood, gradients and training-loop lessons with reuse-audit status; it does not request duplicate permanent lessons.

### Immediate remaining work

1. **Completed — [PR #1966](https://github.com/JM-Brun/llm-lab/pull/1966):** merged on 2026-12-02. The bilingual output-probability Practice calculations and navigation between conditional prediction, generation, scoring and training are integrated. The stale branch-ahead/behind note is superseded; no merge or synchronization work remains.
2. **Calendar Day 19 — [#1684](https://github.com/JM-Brun/llm-lab/issues/1684):** the independent FR/EN story, shared-path gradient diagram, canonical lesson/Practice links and manifest destinations were integrated by [PR #1981](https://github.com/JM-Brun/llm-lab/pull/1981), merged 2026-12-02. CI, test suite, Quarto site/browser audit and secret scanning passed on the merged PR head. The issue remains open for its explicit final review of rendered FR/EN equivalence, figure/equation presentation, accessibility and mobile behavior; do not infer owner approval from CI.
3. **Calendar Day 20 — [#1685](https://github.com/JM-Brun/llm-lab/issues/1685):** the independent FR/EN quadratic-stability story, convergence-regime figure, canonical lesson/Practice links and manifest destinations were integrated by [PR #1981](https://github.com/JM-Brun/llm-lab/pull/1981), merged 2026-12-02. CI, test suite, Quarto site/browser audit and secret scanning passed on the merged PR head. The issue remains open for its explicit final review of rendered FR/EN equivalence, figure/equation presentation, accessibility and mobile behavior; do not infer owner approval from CI.
4. **Calendar Day 21 — [#1686](https://github.com/JM-Brun/llm-lab/issues/1686):** next scientific content slice. Audit existing bias–variance, capacity and regularization material; choose a reproducible or well-sourced double-descent setup; distinguish train/test error and interpolation threshold; do not present double descent as universal. Create a permanent lesson only if the audit demonstrates a distinct outcome.
5. **Calendar Day 22 — [#1687](https://github.com/JM-Brun/llm-lab/issues/1687):** reuse-audit the existing bilingual scaling-laws lesson. Clarify fitted variables, empirical regime, uncertainty, residuals and extrapolation range before adding any new material.

### Editorial and evidence boundaries

- Editorial reading is owner-led and progressive. No independent novice-reader campaign or external review task is planned.
- CI, Quarto rendering and browser checks establish only the technical properties they test; they do not establish editorial approval or learner mastery.
- Do not mark pages approved unless the owner explicitly approves the exact page or unambiguous FR/EN pair in the [explicit validation ledger](audits/page-audit-evidence-log.md#explicit-author-validation-ledger).
- Keep longer calculations and parameter sweeps in the existing Practice destinations. Do not create duplicate concept pages, a second exercise catalogue, or a parallel backlog.
- The educational sequence does not close the separate Build gaps: the current NumPy inference implementation still does not train parameters end to end or establish held-out model quality.

The inference implementation does not train its parameters. Tests check the cases and properties they exercise, not full model quality, general numerical safety, or learner mastery.
A controlled comparison of parametric information, fine-tuning, direct context, and retrieval-to-context is **deferred** until checkpoint loading and the SFT path exist. The current random-weight inference implementation cannot establish pretrained factual knowledge or fine-tuning effects. A future experiment should use controlled facts and a minimal local retrieval fixture, and report provenance, answer fidelity, persistence across fresh calls, latency, and cost separately.

The information-provenance curriculum update was merged in [PR #1104](https://github.com/JM-Brun/llm-lab/pull/1104) on 2026-11-13. Its implementation is part of the repository; this historical PR status is not a remaining-work item.


The former [learner-validation pilot protocol](learner-validation-pilot.md) is retained as historical design material only; it is not an active task or acceptance gate.

The [PR #422 follow-up](pr-422-followup-2026-11-04.md) records the historical close-out and remaining review decisions.
