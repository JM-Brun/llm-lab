# Advent calendar — operational entry point

**Status snapshot:** 2026-12-04  
**Live source of truth:** GitHub issues and pull requests. This page routes work; it does not duplicate day-level checklists or maintain a second backlog.

## Canonical documents and ownership

- [Editorial specification](advent-calendar-editorial-redesign.md): approved independent-story promise, audience, slate and production principles.
- [Collection Content/Meta model](advent-calendar-model.md): shared model and 24-door index; it references, but does not replace, the canonical manifest and concept registry.
- [Novice-review protocol](advent-calendar-novice-review.md): retained as historical methodology only. No independent reader sessions, external pilot or campaign are planned; collection issue #1926 is closed as `not_planned`.
- [Pilot content drafts](advent-calendar-pilot-content.md): retained editorial source material; not a canonical lesson or a substitute for published pages.
- [Thematic landscape](advent-calendar-thematic-landscape.md): candidate reservoir only; it does not extend or modify the approved 2026 slate.

The superseded curriculum-summary design is retained in the [documentation archive](archive/retired-designs/advent-calendar-design.md). Earlier session-by-session execution notes are preserved in [the archived handoff](archive/operational-handoffs/advent-calendar-next-steps-history-2026-12-02.md).

## Current handoff — 2026-12-04

**Collection availability:** 7/24 doors have accessible destinations in the bilingual site:
- Day 01: published story.
- Days 02, 19, 20, 21 and 22: previews, not editorial approvals.
- Day 03: existing Deepen lesson accessible while its reuse audit remains open.

[PR #2087](https://github.com/JM-Brun/llm-lab/pull/2087) is merged. It integrates Days 19, 20 and 22 as bilingual calendar stories, Day 21 as a bilingual Deepen lesson, their bounded source records/extractions and responsive figures, and fixes the missing Day 19/20 entries in the explicit Quarto render list. The validation run passed 875 tests (1 skipped), Python/domain and source/page/concept/resource checks, full Quarto rendering, local links, rendered bilingual browser review and secret scanning.

**Next executable work:**
1. **Owner editorial review of Days 19–22** (#1684–#1687). Review the scientific framing and narrative in the rendered FR/EN pages; record only concrete corrections. Optional device/assistive-technology observations remain manual and are not implied by CI.
2. **Collection integrity and crosswalk** (#1513). Reconcile all 24 manifest destinations and explicit concept/computational associations against canonical registries; preserve intentional empty relations and planned doors. Do not infer links from title or prose mentions.
3. **Continue the next authorized calendar batch** from the individual issues. Day 06 and Days 09–18, 23–24 still require their own scope/reuse decisions. In particular, a manifest `create` status is not authorization to draft; do not jump ahead of the owning issue.
4. **Keep shared visual/accessibility work with its existing owners:** #1729 (Understand route), #1901 (Q/K/V and computational spine), #1928 (menu/resource map), #156 (asset provenance). Do not reproduce their checklists here.

The calendar's technical availability, reuse decision, editorial approval and learner validation are separate states. No independent reader campaign or external learner pilot is planned.

## Live owners

| Concern | Owner | Current role |
|---|---|---|
| Collection coherence, manifest, crosswalk and publication coordination | [#1513](https://github.com/JM-Brun/llm-lab/issues/1513) | Collection-level owner; no duplicate day-level checklists |
| First-five story-led quality and reuse coordination | [#1664](https://github.com/JM-Brun/llm-lab/issues/1664) | Cross-day editorial decisions; page owners retain local changes |
| Day 01 — Zipf | [#1653](https://github.com/JM-Brun/llm-lab/issues/1653) | Preserve current content; owner-led status decision and targeted rendered checks |
| Day 02 — surprisal | [#1666](https://github.com/JM-Brun/llm-lab/issues/1666) | Editorial freeze; fix only reproducible scientific/render/navigation defects |
| Day 03 — tokenizer | [#1667](https://github.com/JM-Brun/llm-lab/issues/1667) | Existing lesson under reuse audit; no duplicate story |
| Day 04 — representation geometry | [#1668](https://github.com/JM-Brun/llm-lab/issues/1668) | Preserve canonical content; responsive XOR fix integrated; owner decides reuse |
| Day 05 — contextual representations | [#1669](https://github.com/JM-Brun/llm-lab/issues/1669) | Controlled fixed-continuation contrast integrated; owner decides reuse |
| Day 06 — positional encoding | [#1671](https://github.com/JM-Brun/llm-lab/issues/1671) | Story and scientific/rendered acceptance; page remains planned |
| Day 07 — Q/K/V | [#1672](https://github.com/JM-Brun/llm-lab/issues/1672) | Story/experiment; canonical destination is core Q/K/V, advanced page optional |
| Day 08 — attention-score scaling | [#1673](https://github.com/JM-Brun/llm-lab/issues/1673) | Story and scientific/rendered acceptance |
| Day 09 — softmax and statistical physics | [#1674](https://github.com/JM-Brun/llm-lab/issues/1674) | Approve the distinctive Boltzmann/Gibbs and partition-function scope before drafting |
| Source/media rights | [#156](https://github.com/JM-Brun/llm-lab/issues/156) | Canonical owner for asset provenance and permissions |
| Understand visual route | [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) | Route-wide visual audit; do not duplicate page-level checks |

## Current collection-level evidence

- The canonical manifest contains 24 doors, each with a tracking issue and a page status. Calendar order is editorial/production order, not a reader prerequisite chain.
- Seven doors are currently accessible: Day 01 published; Days 02, 19, 20, 21 and 22 previews; Day 03 existing Deepen lesson under reuse audit. Availability does not imply editorial approval.
- The collection model indexes all 24 doors. Individual page models and crosswalks are maintained by their owning issues; use the current manifest and canonical registries rather than historical crosswalk counts in older comments.
- Day 01's full content and 20-minute indicative duration are accepted by the owner; do not shorten it to meet a uniform target.
- Day 02 is intentionally preserved. Day 03's existing Deepen lesson is accessible while reuse as a standalone door remains under review. Day 04's responsive XOR correction is integrated; reuse remains an owner decision.
- Days 19, 20 and 22 have bilingual calendar story pages; Day 21 has a bilingual Deepen lesson. PR #2087 integrates these destinations and fixes the explicit Quarto render list. Their current status is preview, not editorial approval.
- Day 06 remains planned and outside the render list. Day 09 and other later candidates remain subject to their own scope issues; a proposed `page_status: create` is not authorization to draft.

## Operating rules

1. Read the latest state of the owning issue before acting; this snapshot is a navigation aid, not a live status mirror.
2. Keep the 24 stories independent for readers. Chronological production does not create prerequisite edges.
3. Reuse canonical lessons and dedicated Practice pages. Do not create duplicate concept pages, exercise hubs, registries or per-concept workflows.
4. Keep scientific correctness, technical checks, rendered/accessibility review and owner-led editorial approval as separate evidence.
5. No independent novice review, external reader pilot or collection-wide human-validation campaign is planned. The owner performs editorial reading and approval progressively.
6. Update the collection model and manifest only when an owning issue provides a verified decision; do not infer concept IDs or fill crosswalks by title matching.