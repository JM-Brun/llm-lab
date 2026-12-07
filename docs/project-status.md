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

## Pedagogical progression: prediction, scoring, learning and generalization — 2026-12-04

This section records the current content sequence. It is separate from the implementation status in the table above: adding a pedagogical explanation of optimization does not mean the NumPy GPT implementation now supports end-to-end parameter training.

### Integrated

- The shared conditional distribution is now taught as the common computational result used by generation, observed-token scoring and training; these remain distinct operations.
- [PR #1968](https://github.com/JM-Brun/llm-lab/pull/1968) — merged: likelihood underflow and accumulation in log space.
- [PR #1969](https://github.com/JM-Brun/llm-lab/pull/1969) — merged: cross-entropy, expected code length and the KL-divergence decomposition.
- [PR #1970](https://github.com/JM-Brun/llm-lab/pull/1970) — merged: chain rule, shared-path gradient accumulation and a gradient reaching an early-layer parameter.
- [PR #1974](https://github.com/JM-Brun/llm-lab/pull/1974) — merged: quadratic learning-rate stability, curvature and conditioning, with the exact scope of the convex-quadratic bound stated.
- [PR #2087](https://github.com/JM-Brun/llm-lab/pull/2087) — merged: bilingual Day 21 double-descent lesson, Day 22 empirical scaling-law story, source provenance records, responsive figures, and the missing Day 19/20 Quarto render-list wiring.
- PR #2087 validation: 875 tests passed (1 skipped); Python/domain, source/extraction, page-metadata/learning-graph and concept/resource registry checks passed; full Quarto render, local-link checks, rendered bilingual browser audit and secret scanning passed.
- The 2026 calendar now exposes 7/24 doors: Day 01 published, Days 02/19/20/21/22 previews, and Day 03's existing Deepen lesson under reuse audit.
- The canonical calendar manifest maps Days 18–20 to existing likelihood, gradients and training-loop lessons with reuse-audit status; it does not request duplicate permanent lessons. Day 21 now has a distinct bilingual double-descent lesson because the reuse audit found a separate learning outcome. Day 22 keeps the existing scaling-laws lesson and adds only a focused empirical calendar story.

### Immediate remaining work

1. **Completed — [PR #1966](https://github.com/JM-Brun/llm-lab/pull/1966):** merged on 2026-12-02. The bilingual output-probability Practice calculations and navigation between conditional prediction, generation, scoring and training are integrated. The stale branch-ahead/behind note is superseded; no merge or synchronization work remains.
2. **Calendar Days 19–20 — [#1684](https://github.com/JM-Brun/llm-lab/issues/1684) / [#1685](https://github.com/JM-Brun/llm-lab/issues/1685):** PR #1981 merged the FR/EN story source files, figures and manifest destinations on 2026-12-02, but omitted them from the explicit Quarto render list. [PR #2087](https://github.com/JM-Brun/llm-lab/pull/2087) corrected that wiring and is merged. The full Quarto render, local-link checks and rendered bilingual browser audit now pass. The issues remain open for owner editorial review and any final real-device mobile or screen-reader observations; CI is not approval.
3. **Calendar Day 21 — [#1686](https://github.com/JM-Brun/llm-lab/issues/1686):** the bilingual Deepen lesson on double descent is integrated by [PR #2087](https://github.com/JM-Brun/llm-lab/pull/2087). It distinguishes parameter count from effective model complexity, bounds the Transformer evidence to encoder–decoder translation, and separates the paper's SGD intuition from its Adam-based Figure 8 experiment. Source extraction and review records are integrated. The issue remains open for owner editorial review.
4. **Calendar Day 22 — [#1687](https://github.com/JM-Brun/llm-lab/issues/1687):** the existing bilingual scaling-laws lesson remains canonical; the separate FR/EN worked story using Porian et al. (NeurIPS 2024) is integrated by [PR #2087](https://github.com/JM-Brun/llm-lab/pull/2087). It reports the RefinedWeb exponent estimates, confidence intervals, alternative branches, parameter-count convention and extrapolation limits. Source extraction and review records are integrated. The issue remains open for owner editorial review.

### Editorial and evidence boundaries

- Editorial reading is owner-led and progressive. No independent novice-reader campaign or external review task is planned.
- CI, Quarto rendering and browser checks establish only the technical properties they test; they do not establish editorial approval or learner mastery.
- Do not mark pages approved unless the owner explicitly approves the exact page or unambiguous FR/EN pair in the [explicit validation ledger](audits/page-audit-evidence-log.md#explicit-author-validation-ledger).
- Keep longer calculations and parameter sweeps in the existing Practice destinations. Do not create duplicate concept pages, a second exercise catalogue, or a parallel backlog.
- The educational sequence does not close the separate Build gaps: the current NumPy inference implementation still does not train parameters end to end or establish held-out model quality.

The inference implementation does not train its parameters. Tests check the cases and properties they exercise, not full model quality, general numerical safety, or learner mastery.
A controlled comparison of parametric information, fine-tuning, direct context, and retrieval-to-context is **deferred** until checkpoint loading and the SFT path exist. The current random-weight inference implementation cannot establish pretrained factual knowledge or fine-tuning effects. A future experiment should use controlled facts and a minimal local retrieval fixture, and report provenance, answer fidelity, persistence across fresh calls, latency, and cost separately.

The information-provenance curriculum update was merged in [PR #1104](https://github.com/JM-Brun/llm-lab/pull/1104) on 2026-11-13. Its implementation is part of the repository; this historical PR status is not a remaining-work item.



## Remaining work by canonical owner — 2026-12-04

This is a routing summary, not a second backlog. Detailed acceptance criteria and evidence stay in the linked owner issues.

1. **End-to-end parameter training — #78 / #656 (blocked).** The reference GPT supports tested forward inference, but no backward pass through model weights, optimizer, training loop, validation runner or trained checkpoint. #656 owns G8 exclusively. Do not start implementation until its private prerequisite review is explicitly completed and authorization is given. The G1b corpus/tokenizer pipeline is a separate gap under #78, not a prerequisite to the first synthetic-ID G8 runner. G9 checkpoint parity and task evaluation E1 remain separate claims.
2. **Source provenance and claim coverage — #1211 (P1).** The current catalogue has 193 sources and 677 extraction items. The previous locator inventory covered 671 items, including 571 section locators; #2087 adds six items (four section and two figure locators), so the full locator-type report must be refreshed before quoting its distribution or claiming source-revision coverage. Continue bounded, claim-driven sampling and source-by-source review of unknown dates/licences. Preserve unknown values when evidence is absent; do not infer from access dates, host defaults or arXiv distribution alone.
3. **Understand visual quality — #1729.** Source-level decisions and four implementation pilots are complete. Remaining work is manual rendered inspection of the 20-page FR/EN route across desktop/tablet/narrow mobile, figure-specific accessibility-tree review, reconciliation of the visual register, and an outcome for the 14 MathJax errors previously seen on EN `embedding-space`. Q/K/V/spine, menu/resource-map and asset rights remain with #1901, #1928 and #156 respectively.
4. **Calendar collection — #1513.** Seven of 24 doors are accessible (Day 01 published; Days 02/19/20/21/22 previews; Day 03 under reuse audit). Days 19–22 are technically integrated; #1684–#1687 remain open only for owner editorial review and any concrete manual observations. Collection work is the 24-door manifest/reference integrity and explicit crosswalk reconciliation. Later doors remain governed by their individual scope issues.
5. **Calendar Skeleton View — #2072.** The Day 02 pilot is integrated. The browser artifact [#47295201812](https://github.com/JM-Brun/llm-lab/actions/runs/47295201812) has been inspected: FR/EN desktop (1440 px) and mobile (390 px) captures load successfully; no console/page errors or page-level mobile overflow; 174/174 MathJax spans render; the Mermaid SVG is not clipped; the recall block is visible; desktop Axe reports zero violations; and keyboard focus is visible on both named scroll regions. The only remaining pilot checks are actual horizontal scrolling to the final table columns on touch and keyboard, plus print and JavaScript-disabled reading. Do not extend the component to other days before those checks pass. General menu/resource-map and Q/K/V accessibility reviews remain with #1928 and #1901.
6. **Subject-level synthesis sheets — #1109.** The source-level synthesis decision for the 62-page inventory is complete. Remaining work is a rendered FR/EN decision for the three existing candidates (`revision-information-theory`, `transformer-architectures`, `llm-overview`): keep as-is, revise, or justify no separate sheet. Do not count the calendar Skeleton View as a synthesis sheet or create a parallel inventory.

No external learner pilot, novice-review campaign, duplicate validation ledger or per-concept workflow is planned. CI and browser automation do not replace owner editorial decisions or manual accessibility checks.

The former [learner-validation pilot protocol](learner-validation-pilot.md) is retained as historical design material only; it is not an active task or acceptance gate.

The [PR #422 follow-up](pr-422-followup-2026-11-04.md) records the historical close-out and remaining review decisions.
