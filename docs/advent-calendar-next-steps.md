# Advent calendar — operational entry point

**Status snapshot:** 2026-12-02  
**Live source of truth:** GitHub issues and pull requests. This page routes work; it does not duplicate day-level checklists or maintain a second backlog.

## Canonical documents and ownership

- [Editorial specification](advent-calendar-editorial-redesign.md): approved independent-story promise, audience, slate, production order and acceptance principles.
- [Collection Content/Meta model](advent-calendar-model.md): shared model and 24-door index; it references, but does not replace, the canonical manifest and concept registry.
- [Novice-review protocol](advent-calendar-novice-review.md): detailed method for formative reader observations. Execution and collection-level human evidence are owned by [#1926](https://github.com/JM-Brun/llm-lab/issues/1926).
- [Pilot content drafts](advent-calendar-pilot-content.md): retained editorial source material; not a canonical lesson or a substitute for the published pages.
- [Thematic landscape](advent-calendar-thematic-landscape.md): candidate reservoir only; it does not extend or modify the approved 2026 slate.

The superseded curriculum-summary design is retained in the [documentation archive](archive/retired-designs/advent-calendar-design.md). Earlier session-by-session execution notes are preserved in [the archived handoff](archive/operational-handoffs/advent-calendar-next-steps-history-2026-12-02.md).

## Live owners

| Concern | Owner | Current role |
|---|---|---|
| Collection coherence, manifest, crosswalk and publication coordination | [#1513](https://github.com/JM-Brun/llm-lab/issues/1513) | Collection-level owner; P2 as of its 2026-12-01 reconciliation |
| First-five story-led quality review | [#1664](https://github.com/JM-Brun/llm-lab/issues/1664) | Cross-day editorial review; page owners retain local changes |
| Collection-level learner and accessibility evidence | [#1926](https://github.com/JM-Brun/llm-lab/issues/1926) | Human validation owner; not duplicated in #1513 |
| Day 06 — positional encoding | [#1671](https://github.com/JM-Brun/llm-lab/issues/1671) | Story and scientific/rendered acceptance |
| Day 07 — Q/K/V | [#1672](https://github.com/JM-Brun/llm-lab/issues/1672) | Story/experiment and learner review; [PR #1887](https://github.com/JM-Brun/llm-lab/pull/1887) is merged |
| Day 08 — attention-score scaling | [#1673](https://github.com/JM-Brun/llm-lab/issues/1673) | Story and scientific/rendered acceptance; [PR #1879](https://github.com/JM-Brun/llm-lab/pull/1879) is merged |
| Day 09 — softmax and statistical physics | [#1674](https://github.com/JM-Brun/llm-lab/issues/1674) | Approve the distinctive Boltzmann/Gibbs and partition-function scope before creating a page model or story |

## Current collection-level evidence

The 2026-12-01 reconciliation in [#1513](https://github.com/JM-Brun/llm-lab/issues/1513) records:

- The manifest contains 24 doors, each with a tracking issue and a page status.
- The collection model indexes all 24 doors.
- Six concept crosswalks are explicit; 18 remain to be reconciled against the individual models, canonical concepts and owning issues. A missing explicit link is not proof that a concept is absent.
- The collection model and the first individual models for Days 01–03 were integrated in [PR #1859](https://github.com/JM-Brun/llm-lab/pull/1859).
- Day 07's canonical destination is the core `queries-keys-values` lesson; the advanced page remains optional.
- Day 08's variance-assumption correction was merged, but the day issue remains the owner of the remaining story acceptance.
- Day 09 must not be drafted until its distinct statistical-mechanics contribution is approved in #1674.

## Operating rules

1. Read the latest state of the owning issue before acting; this snapshot is a navigation aid, not a live status mirror.
2. Keep the 24 stories independent for readers. Chronological production does not create prerequisite edges.
3. Reuse canonical lessons and dedicated Practice pages. Do not create duplicate concept pages, exercise hubs, registries or per-concept workflows.
4. Keep scientific correctness, technical checks, rendered/accessibility review and learner evidence as separate acceptance claims.
5. Update the collection model and manifest only when an owning issue provides a verified decision; do not infer concept IDs or fill crosswalks by title matching.
