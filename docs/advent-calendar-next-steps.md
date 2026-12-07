# Advent calendar — operational entry point

**Status snapshot:** 2026-12-07  
**Current focus:** editorial and technical completion of Days 01–10.  
**Live source of truth:** the canonical manifest and owning GitHub issues/PRs. This page routes work; it does not duplicate day-level checklists or maintain a second backlog.

## Canonical documents and ownership

- [Editorial specification](advent-calendar-editorial-redesign.md): independent-story promise, audience, slate and production principles.
- [Collection Content/Meta model](advent-calendar-model.md): shared model and 24-door index; it references, but does not replace, the canonical manifest and concept registry.
- [Canonical manifest](../data/calendars/advent-2026.yml): day order, questions, destinations, statuses and explicit crosswalk references.
- [Novice-review protocol](advent-calendar-novice-review.md): historical methodology only. No independent reader sessions, external pilot or campaign are planned.
- [Pilot content drafts](advent-calendar-pilot-content.md): editorial source material, not canonical lessons or a substitute for published pages.
- [Thematic landscape](advent-calendar-thematic-landscape.md): candidate reservoir only; it does not extend or modify the approved 2026 slate.

The superseded curriculum-summary design and earlier execution notes remain in the documentation archive.

## Current handoff — 2026-12-07

The immediate objective is **not to produce as many doors as possible**. It is to finish the first ten with defensible intellectual value, clear ownership, no duplicate lessons, and explicit separation between source correctness, technical availability, rendered review and editorial approval.

**Current validation baseline:** PR #2103 (merged 2026-12-07) passed CI, Quarto site and Secret Scanning on exact head `102e084615ad429288501ff187320c7502118762`; its merge commit is `6ddcebebd8e1f94c8a50770f25008bd909a6fcee`. The prior handoff refresh #2102 is also merged. This does not imply the open PRs are green.

### Priority 0 — close existing gates before expanding

1. **Day 02 Skeleton View pilot — #2072 / merged PR #2073.** The bilingual implementation is merged and the narrative bodies were preserved. The browser artifact [#47295201812](https://github.com/JM-Brun/llm-lab/actions/runs/47295201812) contains FR/EN desktop (1440 px) and mobile (390 px) captures of the canonical `surprisal-information-content.html` page; the earlier claim that Day 02 captures were absent was incorrect because it searched for a calendar alias rather than the canonical lesson slug. All four cases returned HTTP 200 with no console/page errors; mobile document width matches the 390 px viewport; desktop axe reports zero violations in both languages; all 174 MathJax spans render with no unrendered delimiters; the Mermaid SVG is not clipped; the recall block is visible; keyboard evidence records visible focus on both named scroll regions. The tables use focusable `overflow-x: auto` wrappers and a 34 rem mobile minimum width. Remaining: verify actual horizontal scrolling to the final columns on touch and keyboard, plus print and JavaScript-disabled reading. Do not start Skeleton View batch 1 until those interactions are checked.
2. **Day 03–04 tokenizer/geometry PR sequence — #1667, #1668, PRs #2093 and #2086.** The current `main` snapshot is `a8dda32ae4e6fc26a4774cc1f71682892012128e`. The three PRs are now arranged as dependent, non-divergent branches; all previous behind-main divergence has been reconciled without dropping the authored lesson changes.

   - **#2093 / Day 03:** head `da7e5112d215d19cbea3d14977d12b614b204576`, **19 ahead / 0 behind** `main`. It retains the tokenizer-density and compression distinctions, the bilingual compression revision updates, and tokenizer/Unicode cross-links. Its generated map payloads include the FR/EN causal-inference pages, the #2093 metadata relations, and source-derived section headings. Ranks follow the generator's breadth-first route/hierarchy traversal, with unvisited pages ordered by their source-path-derived `href`. CI [#47933985567](https://github.com/JM-Brun/llm-lab/actions/runs/47933985567) passed: **877 passed, 1 skipped**; Python quality/domain checks passed. Secret Scanning [#47933985502](https://github.com/JM-Brun/llm-lab/actions/runs/47933985502) passed. Quarto [#47933985621](https://github.com/JM-Brun/llm-lab/actions/runs/47933985621) is still rendering the full site.
   - **#2086 / Day 04:** head `3cd39d936f7b8d8c64d28cd96dbe05054ce7c4b1`, based on #2093, **8 ahead / 0 behind** that base. It retains the activation-vector clarification in FR/EN and the concise tokenizer-pipeline clarification in Day 03. The map projections include the source-ordered activation headings and the compression-revision headings from the base. The PR remains draft. Its current CI [#47934083658](https://github.com/JM-Brun/llm-lab/actions/runs/47934083658), Quarto [#47934083740](https://github.com/JM-Brun/llm-lab/actions/runs/47934083740), and Secret Scanning [#47934083998](https://github.com/JM-Brun/llm-lab/actions/runs/47934083998) were skipped because it is draft. Mark it ready after #2093's full Quarto render succeeds.
   - **#2110 / handoff:** before this handoff refresh, head `95821b3be6eebffb5266800102459776ef2f121c`, based on #2093, **7 ahead / 0 behind** that base. Its diff remains one documentation file. CI [#47934112995](https://github.com/JM-Brun/llm-lab/actions/runs/47934112995) passed: **877 passed, 1 skipped**; Secret Scanning [#47934112879](https://github.com/JM-Brun/llm-lab/actions/runs/47934112879) passed. Quarto [#47934112991](https://github.com/JM-Brun/llm-lab/actions/runs/47934112991) is still rendering. This handoff refresh will trigger another validation run on the updated documentation head.

   **Do not merge on partial checks.** Sequence: validate and merge #2093 first; then mark #2086 ready and validate its own exact head; #2110 can follow once its updated checks pass and #2093 is integrated. Day 2 remains unchanged. The canonical generator runs in the Quarto workflow; the test suite is the byte-for-byte authority for tracked map freshness.
3. **First-five collection review — #1664.** Reuse the page-specific evidence; do not repeat the audits. Remaining collection work is targeted rendered FR/EN inspection and explicit owner decisions on Day 03 and Day 04 reuse. Day 01 remains intact; Day 02 remains editorially frozen.

### Priority 1 — finish the first ten in coherent order

| Day | Owner | Current decision / next useful action |
|---|---|---|
| 01 — Zipf | [#1653](https://github.com/JM-Brun/llm-lab/issues/1653) | Preserve the complete story and its accepted 20-minute indicative duration. PR #1896 is merged. Remaining: targeted published FR/EN desktop/mobile inspection, route media rights to #156, and record the owner's explicit status decision. Do not shorten or redistribute content. |
| 02 — Surprisal | [#1666](https://github.com/JM-Brun/llm-lab/issues/1666) | Narrative is frozen. PRs #1932 and #2010 are integrated; Skeleton View #2073 is merged. Only fix reproducible scientific, calculation, rendering, navigation or accessibility defects. Complete the #2072 pilot gate first. |
| 03 — Tokenizer | [#1667](https://github.com/JM-Brun/llm-lab/issues/1667) | Reuse the existing tokenizer-design-evaluation lesson; no duplicate lesson. The #2060 artifact has now been inspected: six FR/EN mobile cases load without console/page errors or page-level overflow; wide tables (up to 604 px) still need direct touch/keyboard horizontal-scroll confirmation. Detailed evidence is in #1667. Finish #2093 generated-map freshness checks, then reconcile #2086. Preserve all six multilingual studies and methodological caveats. Owner decision on standalone reuse remains separate. |
| 04 — Geometry of representations | [#1668](https://github.com/JM-Brun/llm-lab/issues/1668) | Preserve the mathematics and the distinctions representation / decodability / functional use. XOR responsive correction #2049 is integrated and inspected. Resolve #2086 after Day 03 sequencing; owner decides reuse of the existing lesson. Do not rewrite for symmetry. |
| 05 — Contextual representations | [#1669](https://github.com/JM-Brun/llm-lab/issues/1669) | Preserve the fixed-continuation controlled contrast and explicitly conceptual figure. PRs #1817 and #1831 are integrated; the FR/EN desktop/mobile browser artifact is inspected. Remaining: owner decision on autonomous reuse. Do not imply measured activations or create novice-review work; any owner-led manual accessibility observations belong to #1901. |
| 06 — Positional encoding as signal | [#1671](https://github.com/JM-Brun/llm-lab/issues/1671) | Story remains unpublished: QMD front matter says `status: planned`, manifest says `page_status: in-progress`; do not reconcile until owner approval. The bilingual source already contains the two-frequency worked example, aligned value/phase table, explicit cycles-vs-radians conversion and frequency-scale SVG. PR #1826 moved the transfer exercise to existing Practice pages. Remaining: verify references/claims, reproduce and resolve the prior MathJax 4 keyboard/Tab issue, inspect the rendered page, then obtain owner publication approval. |
| 07 — Q/K/V | [#1672](https://github.com/JM-Brun/llm-lab/issues/1672) | Reuse the core queries-keys-values lesson; advanced page remains optional. Q/K/V interventions and q-vector lab change are integrated (#1887); Practice navigation is reused. Existing FR/EN desktop/mobile browser evidence is recorded in #1901. Remaining: owner reuse/acceptance decision; any manual keyboard, touch or screen-reader observations are deferred to the shared #1901 record. Do not create a duplicate story. |
| 08 — Attention scaling | [#1673](https://github.com/JM-Brun/llm-lab/issues/1673) | Keep reuse-audit. Source-level audit is now complete: under zero means, unit variances, within-dimension independence and independence across dimensions, the dot-product variance is `d_k`; Gaussianity is used only for the reproducible simulation. Do not rewrite the derivation again. Remaining: inspect published FR/EN rendering and record the owner's reuse/acceptance decision. |
| 09 — Softmax and statistical physics | [#1674](https://github.com/JM-Brun/llm-lab/issues/1674) | The comparison with `probabilites` / `probabilities`, `entropy` and `decoding-strategies` is complete. Retain a distinct Deepen story only for the missing Gibbs/Boltzmann interpretation: formal energy mapping, inverse temperature, partition function, entropy identity and limits of the physical analogy. The numerical bridge and temperature table are already recorded in #1674; do not create another softmax/temperature example. Owner approval is the remaining gate; manifest stays `create`. |
| 10 — Causal information barrier | [#1675](https://github.com/JM-Brun/llm-lab/issues/1675) | Existing bilingual `causal-masking` remains the canonical explanation of the `j ≤ i` rule, additive mask, shifted targets and autoregressive factorization. Retain a distinct story only for the controlled one-entry mask-removal intervention with Q/K/V fixed; the exact toy calculation is recorded in #1675. Do not duplicate CA-A prefix invariance or the mask explanation. This is computational information leakage, not statistical causal inference (see separate #2088). Owner approval is the remaining gate; manifest stays `create`. |

### Priority 2 — collection reconciliation after day-level decisions

- **#1513 owns collection coherence:** reconcile the 24-door manifest, page destinations, publication state and explicit concept/computational associations from the day owners. Do not infer a relation from a title or prose mention.
- Resolve observed manifest/handoff status drift (notably Days 01–02) from the actual published destinations and owner decisions; do not change statuses merely because a file exists or a PR merged.
- Keep the 24 stories independent. Calendar order is editorial/seasonal, not a prerequisite chain.
- Reconcile old crosswalk snapshots from the current manifest and canonical registries; preserve intentional empty relations and planned doors.
- Consume, but do not copy, the results of #1729 (Understand route), #1901 (Q/K/V), #1928 (menu/resource map) and #156 (asset provenance).

### Skeleton View rollout — one owner, one gate

[#2072](https://github.com/JM-Brun/llm-lab/issues/2072) is the sole owner of the shared Skeleton View contract and rollout. Day 02 is the pilot. Only after its rendered/accessibility gate passes should batch 1 (Days 01, 03, 04 and 05) be considered. Each skeleton must be derived from its actual story, preserve every narrative paragraph/result/source/qualification, and adapt its visual form to the subject. Later days 06–24 should be grouped by genuinely similar reasoning structures, not processed mechanically. No generator, flashcard system, new registry or per-day issue is authorized.

## Operating rules

1. Read the latest owning issue and relevant PR before acting; this page is a routing aid, not a live mirror.
2. Preserve useful content. Move or specialize material only when there is a clear destination and no information loss.
3. Reuse canonical lessons and dedicated Practice pages. Do not create duplicate concept pages, exercise hubs, registries, crosswalks or per-concept workflows.
4. Keep scientific correctness, technical checks, rendered/accessibility review and owner-led editorial approval as separate evidence.
5. No independent novice review, external reader pilot or collection-wide human-validation campaign is planned. The owner performs editorial reading and approval progressively.
6. A manifest create status is not authorization to draft; a successful CI or merged PR is not editorial approval.
7. Update the manifest and collection model only when an owning issue provides a verified decision. Never fill crosswalks by title matching.
