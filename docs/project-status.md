# Project status

This is a high-level inventory; the [learning path](learning-path.md) owns curriculum order, module-level status, and evidence, while the [roadmap](roadmap.md) owns priorities. The [critical project evaluation (2026-12-03)](audits/critical-project-evaluation-2026-12-03.md) is a strategic diagnosis, not a status registry or parallel backlog. Update this summary when the underlying evidence or scope changes. A historical snapshot in either document is not a replacement for the current inventory.

## Current handoff — 2026-12-15

This is the current cross-project handoff. GitHub issues remain authoritative for scope, acceptance criteria, dependencies and task state; this document routes the remaining work and records the boundaries that prevent duplicate effort. The 2026-12-09 snapshot below is retained as history and must not be read as current status where this handoff supersedes it.

### PR queue reconciliation — 2026-12-20 (updated)

The live open-PR queue was rechecked after the latest merges and validation runs. **Only one PR remains open**:

- **[#2428 — LLM evaluation deep dive](https://github.com/JM-Brun/llm-lab/pull/2428):** head `fbcd74a2eb0addfade8255755bf924311df6a433`. CI and secret scanning have succeeded. The generated bilingual map-data fragments were synchronized with the renderer's numbered section headings (six labels per language); the freshness tests now pass. The Quarto full-site/browser job is still running, so the PR is not yet fully validated and must not be merged until that check completes. The previous artifact-driven diagnosis is documented in the PR discussion.

Recently closed:
- **[#2432 — Understand source comparison](https://github.com/JM-Brun/llm-lab/pull/2432):** merged on 2026-12-20; exact-head CI, Quarto and secret scanning succeeded.
- **[#2433 — project-status reconciliation](https://github.com/JM-Brun/llm-lab/pull/2433):** merged on 2026-12-20; exact-head CI, Quarto and secret scanning succeeded.
- **[#2435 — educational byte-level BPE](https://github.com/JM-Brun/llm-lab/pull/2435):** closed unmerged. Although its checks passed, the proposed simplified tokenizer in the foundations package conflicted with #78's explicit decision to preserve the G1b gap rather than substitute a toy tokenizer. G1b remains open; passing CI does not override architectural scope.

The earlier PR references in the execution order below are historical and must not be treated as currently open. Re-query the live PR queue before selecting the next merge candidate.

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

## Historical handoffs

The superseded handoffs and dated progress snapshots have been moved to the [operational handoff archive](archive/operational-handoffs/project-status-history-2026-12-09-to-2026-12-04.md). They preserve past decisions and evidence; they are not current status or an execution queue.
