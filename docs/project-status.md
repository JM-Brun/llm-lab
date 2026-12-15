# Project status

This is a high-level inventory; the [learning path](learning-path.md) owns curriculum order, module-level status, and evidence, while the [roadmap](roadmap.md) owns priorities. The [critical project evaluation (2026-12-03)](audits/critical-project-evaluation-2026-12-03.md) is a strategic diagnosis, not a status registry or parallel backlog. Update this summary when the underlying evidence or scope changes. A historical snapshot in either document is not a replacement for the current inventory.

## Current handoff — 2026-12-15

This is the current cross-project handoff. GitHub issues remain authoritative for scope, acceptance criteria, dependencies and task state; this document routes the remaining work and records the boundaries that prevent duplicate effort. The 2026-12-09 snapshot below is retained as history and must not be read as current status where this handoff supersedes it.

### Editorial invariant: distinct French and English narrative threads

The French and English versions are two authored pedagogical narratives, not translations that must share the same examples or exposition sequence. Their **fils rouges** include their own motivating situations, examples, explanatory order, transitions and local rhetorical choices. Preserve each thread as a coherent whole.

Audit them at three separate levels:
1. **Internal coherence per language:** each narrative's examples, quantities, notation, transitions and conclusions must agree with one another.
2. **Conceptual equivalence across languages:** both versions must teach the same essential concepts, mechanisms, assumptions, qualifications and learning outcomes, without requiring identical wording, examples or order.
3. **Local exercise/revision integrity:** revision sheets and exercises may use independent examples and sequences when those examples serve their own task; they need not repeat the lesson's running example.

Do not infer a defect from FR/EN example differences alone. Do not normalize a narrative to make examples match. A real defect is an unexplained inconsistency **inside one version**, such as a later paragraph silently switching to another example's sequence or dimensions. The correction in [PR #2343](https://github.com/JM-Brun/llm-lab/pull/2343) is the model: preserve the French five-token narrative and correct only its inconsistent dimension paragraph. The rejected normalization proposal [PR #2341](https://github.com/JM-Brun/llm-lab/pull/2341) is closed unmerged and must not be revived.

### 1. Understand, Review and editorial quality

- **Understand source audit:** 21/21 bilingual page pairs have received the source-level audit. [#2145](https://github.com/JM-Brun/llm-lab/issues/2145) remains open for evidence-based follow-through and specific residual corrections, not a second full audit.
- **Narrative continuity:** [#2127](https://github.com/JM-Brun/llm-lab/issues/2127) owns the published continuity check across language representation, text/data, embedding space and positional/contextual representations. Preserve distinct FR/EN narrative threads under the invariant above.
- **Embedding example correction:** [PR #2343](https://github.com/JM-Brun/llm-lab/pull/2343) is the narrow corrective proposal; verify its exact-head checks and review before merge. Do not align the FR and EN toy examples.
- **Information-theory revision table:** [PR #2338](https://github.com/JM-Brun/llm-lab/pull/2338) is merged after the rendered math check. [PR #2342](https://github.com/JM-Brun/llm-lab/pull/2342) addresses the remaining mobile readability of the five-formula comparison; inspect its FR/EN captures and keyboard-scroll behavior before merge.
- **MathJax regression guard:** [PR #2339](https://github.com/JM-Brun/llm-lab/pull/2339) remains open; its Quarto/browser failure needs exact diagnosis before merge. Do not treat an artifact upload or nonzero math count alone as proof that the visual result is acceptable.
- **Route-wide visual audit:** [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) owns the remaining FR/EN rendered visual review and MathJax 4 investigation. Reuse existing audits and artifacts; do not repeat source-level reviews.
- **Published navigation crosswalk:** [#337](https://github.com/JM-Brun/llm-lab/issues/337) owns the remaining live-site check between curriculum entry points, resource map, menu/sidebar and destinations. Reuse #988, #2136 and #2141 evidence.
- **Review route:** implementation is closed under #1541 and the published-route verification [#2188](https://github.com/JM-Brun/llm-lab/issues/2188) is closed. Do not reopen its completed inventory or repeat its checks without a concrete regression.
- **Synthesis sheets:** [#1109](https://github.com/JM-Brun/llm-lab/issues/1109) has a bounded three-candidate pilot. The current decisions are to retain the existing information-theory sheet, keep the Transformer comparison in Deepen, and keep the overview recap inside the overview. Remaining work is the bounded rendered/accessibility pass and reconciliation with #280/#756; there is no quota to create new sheets.
- **Page archetypes:** [#280](https://github.com/JM-Brun/llm-lab/issues/280) owns gradual, evidence-led convergence. Preserve justified page-specific forms; do not impose one template or re-audit pages already covered.

### 2. Build and empirical validation

- [#78](https://github.com/JM-Brun/llm-lab/issues/78) remains the sole owner of the G0–G9 implementation route. G1b corpus/tokenizer preparation and full G2 packing/batching/masking remain incomplete; G3–G7 provide the tested NumPy forward/inference path with random weights.
- G8 training remains unimplemented and exclusively owned by [#656](https://github.com/JM-Brun/llm-lab/issues/656), behind its private prerequisite-review gate. Do not start implementation or bypass the gate.
- G9 tooling is integrated, but pinned GPT-2 checkpoint/tokenizer parity evidence remains outstanding under [#2143](https://github.com/JM-Brun/llm-lab/issues/2143). The previous attempt was blocked by network/DNS access; rerun only in an environment able to retrieve and hash-verify the pinned artifacts.
- Keep E1 task evaluation distinct from G9 checkpoint parity and from G8 parameter training. Do not claim useful language generation from random-weight inference.

### 3. Calendar — 24 independent stories

- [#1513](https://github.com/JM-Brun/llm-lab/issues/1513) owns the collection-level contract and destination decisions. The calendar is a collection of independent stories, not a prerequisite route.
- Doors 07 and 13–18 remain unresolved at collection level. Resolve the distinct contribution or revise the collection slate/contract; do not change the manifest merely to make the count appear complete.
- Days 19–22 are technically integrated but still require explicit owner editorial decisions. Reuse each day issue's existing audit and validation evidence.
- The Day 02 Skeleton View pilot remains bounded by [#2072](https://github.com/JM-Brun/llm-lab/issues/2072). The pilot's technical success does not authorize rollout. The owner must decide whether to retain Day 02 only or authorize the limited first batch; do not extend to other days before that decision.
- Continue the individual day issues as the owners of scientific/editorial validation. Do not create a second calendar backlog or infer completion from shared-page reuse.

### 4. Foundations and specialist routes

- Foundations Phase 1 is closed. Phase 2 remains undelivered under [#2178](https://github.com/JM-Brun/llm-lab/issues/2178): regenerate the stale bilingual learning-map fragments on the [PR #2182](https://github.com/JM-Brun/llm-lab/pull/2182) branch with the canonical generator, then rerun the checks.
- Phase 3A's curriculum/navigation proposal is integrated, but its acceptance and owner sign-off remain under [#2183](https://github.com/JM-Brun/llm-lab/issues/2183). Phase 3B remains blocked until Phase 2 is delivered and 3A is accepted; Phase 4 follows 3B.
- Foundations remains a reusable destination, not a third mandatory path or prerequisite for Understand/Build.
- Specialist work such as causal inference (#2088), interpretability/circuits (#1239, #1240, #1241), specialization (#1579–#1583) and typed-decision readouts (#2310) remains in its existing owner issues. Integrate only where it improves a defined learner outcome and preserve the core-route boundary.

### 5. Sources, comparable projects and knowledge provenance

- [#1211](https://github.com/JM-Brun/llm-lab/issues/1211) owns provenance and locator reconciliation. The 196 canonical-source count is a 2026-12-14 recount; extraction-file/item totals, locator distributions and destination coverage still need a fresh complete recount before new corpus-wide figures are quoted.
- [#756](https://github.com/JM-Brun/llm-lab/issues/756) coordinates the comparable-project portfolio. Existing project-specific owners include ByteByteGo [#764](https://github.com/JM-Brun/llm-lab/issues/764), OpenClassrooms [#2309](https://github.com/JM-Brun/llm-lab/issues/2309), Hugging Face [#765](https://github.com/JM-Brun/llm-lab/issues/765), Vizuara [#763](https://github.com/JM-Brun/llm-lab/issues/763), Jay Alammar [#758](https://github.com/JM-Brun/llm-lab/issues/758), 3Blue1Brown [#759](https://github.com/JM-Brun/llm-lab/issues/759), Raschka [#757/#2018] and Cameron Wolfe [#742]. Reuse those owners; do not create duplicates or treat a registered link as an audit.
- Continue selective source/project audits only where there is a concrete route contribution. Preserve distinctions between discovered, inspected, extracted, compared, integrated and validated.
- [#86](https://github.com/JM-Brun/llm-lab/issues/86) and the project-specific audits own resource curation; [#156](https://github.com/JM-Brun/llm-lab/issues/156) owns visual asset provenance/licensing; [#163](https://github.com/JM-Brun/llm-lab/issues/163) owns project-authored code and visual-asset licensing.
- The source-to-learning-system workflows and canonical registries remain authoritative. Do not introduce a parallel ingestion workflow, source format, concept graph or source archive.

### 6. Deferred human validation and maintenance

These tasks require a human, assistive technology, real device, owner decision or empirical observation; they must remain visible but must not block independent technical work:

- Q/K/V and computational-spine manual accessibility: [#1901](https://github.com/JM-Brun/llm-lab/issues/1901).
- Practice companion accessibility: [#1906](https://github.com/JM-Brun/llm-lab/issues/1906).
- Build walkthrough figure accessibility: [#1920](https://github.com/JM-Brun/llm-lab/issues/1920).
- Exercise hub accessibility: [#329](https://github.com/JM-Brun/llm-lab/issues/329).
- Homepage accessibility: [#341](https://github.com/JM-Brun/llm-lab/issues/341).
- Shared design-system accessibility: [#1927](https://github.com/JM-Brun/llm-lab/issues/1927).
- Menu/resource-map accessibility: [#1928](https://github.com/JM-Brun/llm-lab/issues/1928).
- Concept-graph real-touch interaction: [#416](https://github.com/JM-Brun/llm-lab/issues/416).
- Reading-time calibration: [#1914](https://github.com/JM-Brun/llm-lab/issues/1914).
- Owner editorial sign-off of the Understand contribution matrix: [#1905](https://github.com/JM-Brun/llm-lab/issues/1905).
- Progressive owner review of TR-A/B/C answer keys: [#220](https://github.com/JM-Brun/llm-lab/issues/220).

External learner studies #447 and #1902 are closed as not planned. Do not present them as active commitments or claim learning effectiveness without evidence.

### 7. Cross-cutting engineering and governance

- Test/CI latency and reliability: [#1637](https://github.com/JM-Brun/llm-lab/issues/1637).
- Machine-readable maintenance manifest: [#1828](https://github.com/JM-Brun/llm-lab/issues/1828).
- Registry/pipeline scalability handoff: [#1257](https://github.com/JM-Brun/llm-lab/issues/1257).
- Holonic interoperability mapping: [#512](https://github.com/JM-Brun/llm-lab/issues/512).
- Evidence-aware cross-domain discovery and decision traceability: [#1233](https://github.com/JM-Brun/llm-lab/issues/1233).
- In-browser executable micro-code is a deferred optional capability under [#268](https://github.com/JM-Brun/llm-lab/issues/268), not a prerequisite for the learning route.

### Execution order

1. Resolve the bounded open PRs #2339, #2342 and #2343 from exact-head evidence; do not merge on a stale or partial check.
2. Finish the Understand published continuity/visual/navigation checks (#2127, #1729, #337) and close only evidence-backed residuals under #2145.
3. Complete the Foundations Phase 2 dependency before advancing Phase 3B; obtain the explicit 3A decision.
4. Resolve calendar collection-level doors and Day 02 Skeleton View scope before expanding the calendar.
5. Advance G9 only with the pinned checkpoint available; leave G8 blocked until its private gate is explicitly lifted.
6. Continue source provenance, comparable-project audits and maintenance tasks through their existing owners.
7. Schedule deferred human validations when the relevant human/device/accessibility context is available; do not misreport automated checks as human evidence.

**Evidence rule:** source inspection, static tests, generated-page checks, browser rendering, manual accessibility, owner approval and learner outcomes are distinct evidence classes. Report only the class actually observed.

---

## Historical handoff snapshot — 2026-12-09

This handoff supersedes the 2026-12-08 snapshot below. It is a routing summary, not a second backlog: GitHub issues remain authoritative for scope, acceptance criteria, dependencies and task state. The operational entry points for Understand and the calendar were reconciled in merged PRs [#2187](https://github.com/JM-Brun/llm-lab/pull/2187) and [#2191](https://github.com/JM-Brun/llm-lab/pull/2191).

### 1. Understand and Review

- **Understand:** nine conceptual stages, 20 canonical lessons and the `language-representation` bridge. The source-level audit covers 21/21 bilingual page pairs. The current ownership map and completion criteria are documented in [`curriculum-main-route-remaining-work.md`](curriculum-main-route-remaining-work.md).
- **Remaining owners:** [#2145](https://github.com/JM-Brun/llm-lab/issues/2145) for page-level audit follow-through; [#2127](https://github.com/JM-Brun/llm-lab/issues/2127) for the published text-to-representations continuity check; [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) for route-wide visual review and the MathJax investigation; [#337](https://github.com/JM-Brun/llm-lab/issues/337) for the rendered curriculum/map/menu crosswalk.
- **Review:** the structural projection is implemented under closed #1541. [PR #2190](https://github.com/JM-Brun/llm-lab/pull/2190) is merged. Its first Quarto/browser run failed at the existing Day 02 Skeleton View mobile touch-scroll probe (`surprisal-information-content.html/fr/mobile/light`), but an isolated rerun of that job passed; CI, Quarto and Secret Scanning are now green. This indicates an intermittent probe result, not a confirmed site regression. [PR #2195](https://github.com/JM-Brun/llm-lab/pull/2195) has been retargeted to `main`; its earlier full checks passed before retargeting, so confirm checks against the updated base before merge. [#2188](https://github.com/JM-Brun/llm-lab/issues/2188) still owns the published FR/EN Review rendering and Review-specific keyboard checks; automated rendering does not replace that manual review.
- **Deferred owner-led evidence:** [#1905](https://github.com/JM-Brun/llm-lab/issues/1905) editorial sign-off; [#1901](https://github.com/JM-Brun/llm-lab/issues/1901) manual Q/K/V and computational-spine accessibility; [#1928](https://github.com/JM-Brun/llm-lab/issues/1928) menu/resource-map accessibility; [#1914](https://github.com/JM-Brun/llm-lab/issues/1914) timed reading calibration. External learner studies #447 and #1902 are not planned. Do not claim learner mastery or measured learning effects.

### 2. Build

[#78](https://github.com/JM-Brun/llm-lab/issues/78) remains the sole G0–G9 crosswalk. The five reader-facing Build visits are not equivalent to completion of all implementation milestones.

- G1 text-to-ID inference adapter is integrated; G1b corpus/tokenizer preparation remains incomplete.
- G2 shifted input/target windows are implemented; full corpus packing, padding, batching and masking remain incomplete.
- G3–G7 provide the tested NumPy forward/inference path with random weights; this is not trained language generation.
- G8 remains unimplemented and exclusively owned by [#656](https://github.com/JM-Brun/llm-lab/issues/656), behind its private prerequisite-review gate. Do not start implementation or bypass that gate.
- G9 validation tooling is integrated, but published GPT-2 checkpoint and tokenizer evidence remains outstanding under [#2143](https://github.com/JM-Brun/llm-lab/issues/2143); the previous attempt was blocked by network/DNS access to Hugging Face. E1 task evaluation remains distinct from checkpoint parity.

### 3. Advent Calendar

[#1513](https://github.com/JM-Brun/llm-lab/issues/1513) remains the collection owner. The operational sequence and destination invariant are in [`advent-calendar-next-steps.md`](advent-calendar-next-steps.md); PR #2191 is merged.

The collection contract still requires 24 distinct, autonomous Deepen stories and effective destinations. Doors 07 and 13–18 remain unresolved at collection level; the new Days 14–16 arbitration explicitly rejects duplicate pages or automatic completion by shared-page reuse. The owner must decide whether to reframe a door around a distinct contribution or revise the collection slate/contract. Do not change the manifest merely to make the count appear complete.

Days 19–22 are technically integrated but still require their owner editorial decisions. The Day 02 Skeleton View pilot remains limited to its current scope under [#2072](https://github.com/JM-Brun/llm-lab/issues/2072); technical checks do not authorize extension to other days.

### 4. Foundations

- **Phase 1:** coverage audit accepted and closed in [#1732](https://github.com/JM-Brun/llm-lab/issues/1732); this was a static inspection, not a full manual accessibility or rendered-MathJax certification.
- **Phase 2:** [PR #2182](https://github.com/JM-Brun/llm-lab/pull/2182) contains the approved minimal concept delta but is not delivered. Its CI failure is limited to stale generated FR/EN map fragments; regenerate them with the canonical `site/tools/build_learning_map.py` generator, then rerun CI. Keep [#2178](https://github.com/JM-Brun/llm-lab/issues/2178) open until merge.
- **Phase 3A:** the curriculum/navigation proposal is integrated by [PR #2189](https://github.com/JM-Brun/llm-lab/pull/2189), including Path C, two parallel mathematical foundations pilots and two LLM application tracks. However, the canonical owner issue [#2183](https://github.com/JM-Brun/llm-lab/issues/2183) remains open with explicit acceptance deliverables; merge of the proposal is not evidence that those deliverables or owner sign-off are complete. **Phase 3B remains blocked** until Phase 2 is delivered through #2182 and #2178 is closed, and 3A acceptance is explicit. Phase 4 pilot lessons follow 3B. Foundations is not a prerequisite for Understand or Build.

### 5. Sources and supporting work

- [#1211](https://github.com/JM-Brun/llm-lab/issues/1211) owns provenance and locator reconciliation. The 193-source / 143-extraction-file / 677-item inventory is the verified 2026-12-04 baseline, not a current total. A fresh count of `data/sources.yml` on 2026-12-14 finds **196 canonical source records**. Extraction-file and extraction-item totals, locator distributions and destination coverage have not yet been recounted at this snapshot; refresh them before quoting current corpus-wide figures. The MiniTwins extraction added after the 2026-12-04 baseline is one known increment, not a substitute for the full recount. Preserve unknown dates/licences where evidence is absent.
- [#1109](https://github.com/JM-Brun/llm-lab/issues/1109) owns decisions on the three existing synthesis-sheet candidates; [#280](https://github.com/JM-Brun/llm-lab/issues/280) owns incremental page-archetype convergence. Neither warrants a parallel inventory or a blanket template.
- [#86](https://github.com/JM-Brun/llm-lab/issues/86), [#156](https://github.com/JM-Brun/llm-lab/issues/156) and [#163](https://github.com/JM-Brun/llm-lab/issues/163) retain source/resource curation, visual-asset rights and project-content licensing respectively.

### Recommended next execution order

1. Let the updated #2190 CI run finish; merge only if all required checks pass.
2. Regenerate the two canonical Foundations map fragments on the #2182 branch and deliver Phase 2; do not hand-edit generated fragments.
3. Continue the owner issues for Understand's published visual/crosswalk checks and Review rendering, reusing already completed source and browser evidence.
4. Resolve the calendar's collection-level destination decisions before creating or remapping stories; continue independent doors in parallel.
5. Advance G9 only in an environment able to retrieve and hash-verify the pinned checkpoint; keep G8 blocked until its private gate is explicitly lifted.
6. Refresh source locator evidence and continue the bounded synthesis/archetype decisions without creating duplicate tracking systems.

### Architecture constraints

Keep the concept graph, computational graph, Understand route, Build implementation path and calendar collection distinct. They may cross-reference shared concepts and evidence, but none substitutes for another. Reuse existing registries, validators and issue owners; do not create a parallel backlog, generic route registry or per-concept automation.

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


## Current handoff — 2026-12-08

**Supersedes the 2026-12-04 “Remaining work by canonical owner” snapshot below for current state.** This is a routing and sequencing summary, not a second backlog: GitHub issues remain authoritative for scope, acceptance criteria, owners and task state. Historical dated notes are retained as an audit trail.

**Snapshot:** `main` at `9c85ba77e8c13b1d1b6ac9f21c1a09afa324e73a`. At the time of this update, CI and Secret Scanning had succeeded; the Pages publication workflow was still running. Do not treat deployment as complete until that workflow succeeds.

### Integrated since the previous handoff

- **G1 text-to-ID inference boundary:** [PR #2120](https://github.com/JM-Brun/llm-lab/pull/2120) is merged. The optional pinned `tiktoken` adapter now connects ordinary text to the existing ID-based GPT generation API. It does not implement corpus preparation, tokenizer training or a general tokenizer pipeline; G1b remains a separate gap under [#78](https://github.com/JM-Brun/llm-lab/issues/78).
- **CI dependency correction:** [PR #2126](https://github.com/JM-Brun/llm-lab/pull/2126) is merged; the optional tokenizer dependency is installed in test CI without becoming a mandatory runtime dependency.
- **Representation lessons:** [PR #2122](https://github.com/JM-Brun/llm-lab/pull/2122) refocused the French embedding lesson on the learning path; [PR #2124](https://github.com/JM-Brun/llm-lab/pull/2124) clarified the boundary between the conceptual bridge, specialist lessons, review sheets and applied exercises. Both are merged.
- **Parameter synthesis:** [PR #2125](https://github.com/JM-Brun/llm-lab/pull/2125) is merged. The bilingual revision sheets and flashcards connect the embedding matrix and Q/K/V projection parameters to runtime activations and their dimensions.
- **Calendar:** [PR #2086](https://github.com/JM-Brun/llm-lab/pull/2086) is merged. The earlier #1513 note that it remained open is superseded.

These changes improve the text → IDs → representations → Transformer explanation and its revision supports. They do **not** close the separate Build training gap or prove that every page has received owner editorial approval.

### Remaining work, grouped by outcome

#### 1. Complete the Build path without overstating model capability

**Canonical owner: [#78 — concept-to-code roadmap](https://github.com/JM-Brun/llm-lab/issues/78).**

- **G1:** the optional text-to-ID inference adapter is now integrated and tested.
- **G1b:** a maintained corpus/tokenizer preparation pipeline (provenance, deduplication, splits and tokenizer handling) remains incomplete. Keep it as a data-preparation branch, not an artificial prerequisite for inference.
- **G2:** shifted input/target windows exist and are tested; a complete corpus packing, padding, batching and masking pipeline is not established.
- **G3–G7:** the reference GPT forward path and generation are implemented and tested. This demonstrates mechanics with random weights, not useful language generation.
- **G8:** end-to-end parameter training remains unimplemented. [#656](https://github.com/JM-Brun/llm-lab/issues/656) is its sole owner and is explicitly gated by a private prerequisite review. Do not start backward/optimizer/training-loop implementation, bypass the gate or create a parallel training issue before the required review and authorization.
- **G9:** reference mapping and parity checks with compatible random weights exist; loading and comparing a published pretrained checkpoint remains distinct work.
- **E1:** task evaluation is distinct from G9 parity. Do not claim end-to-end evaluation of a trained model until a trained checkpoint and reproducible evaluation run exist.

**Sequence:** maintain the G0–G9 evidence crosswalk in #78; resolve the #656 gate through its owner; only then implement the bounded G8 stages. Keep G1b, G8, G9 and E1 as distinct claims.

#### 2. Finish source provenance and claim traceability

**Canonical owner: [#1211 — provenance coverage and knowledge-graph reconciliation](https://github.com/JM-Brun/llm-lab/issues/1211) (P1).**

The last verified inventory recorded on 2026-12-04 was 193 source records, 143 extraction files and 677 extraction items. The locator/destination inventory and source-revision coverage still need a full refresh against the current default branch. Recount before publishing updated totals; do not reuse the older 671-item / 571-section-locator distribution. Preserve unknown dates and licence states rather than inferring them.

Use the existing source and concept registries and their validators. This work is about evidence coverage and traceability, not adding sources or relations for their own sake.

#### 3. Improve the learning experience through bounded page and visual reviews

- **Understand visuals — [#1729](https://github.com/JM-Brun/llm-lab/issues/1729):** continue the route-wide visual review using the existing visual design process and asset register. Prioritize visuals that explain scoring, loss/masking, gradients and context construction. A source inventory is not proof of rendered quality; verify the exact bilingual rendered pages and responsive behavior before claiming completion.
- **Page archetypes — [#280](https://github.com/JM-Brun/llm-lab/issues/280):** continue incremental convergence using existing pilot evidence. Do not impose one template on every page, create a second page inventory, or repeat the completed five-page pilot.
- **Representation sequence:** the recent #2122/#2124/#2125 changes establish the current content boundaries. Reopen them only for a reproducible scientific, pedagogical, bilingual or rendered defect; do not restart a broad rewrite or remove material without preserving its learning outcome elsewhere.

#### 4. Keep navigation and accessibility evidence with its actual owner

These are separate, mostly owner-led manual observations; automated checks do not substitute for them:

- [#1901](https://github.com/JM-Brun/llm-lab/issues/1901): manual screen-reader review of Q/K/V and the computational spine, plus native breadcrumb semantics.
- [#1928](https://github.com/JM-Brun/llm-lab/issues/1928): real keyboard, touch-device and screen-reader use of the global menu and resource map.
- [#416](https://github.com/JM-Brun/llm-lab/issues/416): manual interaction review specific to the concept graph.
- [#337](https://github.com/JM-Brun/llm-lab/issues/337): rendered crosswalk defects between panorama, resource map, navigation and published destinations.

Reuse existing CI, DOM, Axe, screenshots and browser evidence. Do not create another automated suite or mark real-device/assistive-technology checks complete based on simulation.

#### 5. Continue the calendar as a collection, not a competing curriculum

**Canonical owner: [#1513](https://github.com/JM-Brun/llm-lab/issues/1513).**

PR #2086 is merged; its former “open PR” status in the 2026-12-04 snapshot is stale. The Day 02 Skeleton View pilot remains governed by [#2072](https://github.com/JM-Brun/llm-lab/issues/2072): its outstanding evidence concerns actual horizontal table scrolling on touch/keyboard, print/PDF and JavaScript-disabled reading. Do not extend the component to other days until the pilot's own acceptance checks are satisfied. For each later story, reuse canonical lessons where they meet the learning objective; do not force a new page or publication status.

#### 6. Keep curation and rights work proportional

- [#86](https://github.com/JM-Brun/llm-lab/issues/86) owns the cross-concept source/resource map. Reuse project-specific audits and retain only resources with a defined contribution to a canonical concept or learning outcome.
- [#156](https://github.com/JM-Brun/llm-lab/issues/156) owns the inventory and rights evidence for embedded visual assets. Its preservation rule remains in force: an uncertain rights status is documented and investigated, not silently “fixed” by removing or replacing an illustration.
- [#163](https://github.com/JM-Brun/llm-lab/issues/163) owns the explicit licensing decision for project-authored material. Do not select or apply a new licence without owner approval.

These are important maintenance and publication tasks, but they should not displace correctness work on the core learning path.

### Recommended execution order

1. Confirm the current Pages publication run for the 2026-12-08 main commit; inspect the published FR/EN representation and revision pages only after deployment succeeds.
2. Keep #78 as the single Build crosswalk and clarify the status/evidence of G1b, G2, G8, G9 and E1. Respect the #656 gate.
3. Advance the P1 provenance/locator refresh in #1211 from the current source files, recording fresh counts and uncertainty.
4. Continue bounded Understand visual and content reviews through #1729 and #280, prioritizing high-impact transitions rather than broad mechanical refactors.
5. Record manual accessibility and navigation observations in their existing owner issues when they occur; do not block unrelated source-level work on deferred manual sessions.
6. Continue calendar, source curation and rights work through #1513, #86, #156 and #163 without creating parallel inventories or duplicate issues.

### Architecture and scope constraints

- The computational spine is already implemented. [#575](https://github.com/JM-Brun/llm-lab/issues/575) and [#584](https://github.com/JM-Brun/llm-lab/issues/584) are closed; do not reopen them or create a second computational graph, validator or route registry.
- Keep the concept graph, computational graph, Understand guided route and Build implementation path distinct. They answer different questions and are not interchangeable.
- Understand and Build remain independent learning paths; Practice supports both, Deepen is optional, and Stories remain independent.
- [#447](https://github.com/JM-Brun/llm-lab/issues/447) is closed as not planned. No external learner pilot or novice-review campaign is currently scheduled; do not claim learner-outcome evidence.
- Prefer reuse, targeted changes and existing validation workflows. Do not add per-concept automation, a parallel backlog or a new general-purpose visualization framework without a demonstrated need.
