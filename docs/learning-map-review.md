# Learning map — durable model and evidence boundaries

**Updated:** 2026-12-02  
**Purpose:** preserve the distinctions required to interpret the bilingual learning map. This document is a concise architecture/evidence note, not an execution checklist.

## Canonical sources

- [Narrative curriculum](learning-path.md) defines pedagogical intent and the conceptual progression.
- [Content-section mapping](content-section-mapping.md) maps pages and implementation evidence to learning spaces and Build milestones.
- `data/guided-route.yml` is the machine-readable projection of the reader-facing Understand route.
- Quarto navigation and page metadata define published destinations, suggested transitions, hierarchy and related links.
- `data/concepts.yml` defines language-independent concepts and typed semantic relations.

The [learning-map topology audit](learning-map-topology-audit.md) preserves the 2026-11-04 structural snapshot and its method. The [route reconciliation](audits/learning-route-reconciliation-2026-11-05.md) explains how the curriculum, guided route, Build path, navigation and graph projections correspond.

## Distinct structures — do not collapse them

1. **Guided curriculum:** a suggested conceptual progression, including an initial black-box generation preview and a later detailed inference treatment.
2. **Build dependencies:** the implementation order for the small GPT. Corpus preparation (G1b) and training-example construction (G2) form a separate training-data branch; they are not prerequisites for demonstrating inference.
3. **Suggested page route:** explicit reader transitions in page metadata. It is not a complete syllabus.
4. **Page hierarchy and related links:** conceptual organization and useful associations, not automatically prerequisites or reading order.
5. **Concept graph:** typed semantic relations between canonical concepts. Only explicitly justified `prerequisite` relations may express learning dependencies.
6. **Deepen and Practice:** Deepen is optional; Practice & experiment is transversal, not a mandatory final stage or a fourth learning depth.

## Generator and evidence caveats

- `site/tools/check_page_metadata.py` is the structural source of truth for page metadata, references, reciprocity, cycles and FR/EN parity. Do not introduce a duplicate validator.
- `site/tools/audit_page_metadata.py` reports route topology and hierarchy separately. The learning-map generator's BFS rank is a deterministic display-order heuristic only; it is not pedagogical order, prerequisite order or a topological ordering.
- A valid metadata graph does not establish that the curriculum is optimal or that the interface is usable.
- A successful Quarto render and local-link check establish rendering and destination integrity, not visual quality, accessibility or learner comprehension.

## Current follow-up ownership

Operational status belongs to GitHub; this section describes boundaries, not a second task list.

| Issue | Current responsibility |
|---|---|
| [#337](https://github.com/JM-Brun/llm-lab/issues/337) | Open: rendered curriculum crosswalk, map/resource/menu destinations and reproducible mismatches not owned by another issue. General manual accessibility checks are routed to #1928; concept-graph interaction remains #416. |
| [#416](https://github.com/JM-Brun/llm-lab/issues/416) | Open: human validation specific to the rendered concept graph and its typed-relation exploration. The 147-edge semantic review and relation contract are documented; do not reopen that completed source audit. |
| [#1928](https://github.com/JM-Brun/llm-lab/issues/1928) | Open: general keyboard, real-touch and screen-reader validation of the published navigation menu and resource map. It does not replace #416's concept-graph-specific scope. |
| [#447](https://github.com/JM-Brun/llm-lab/issues/447) | Open: independent learner pilot using the existing protocol. It is formative evidence, not a general usability or learning-efficacy claim. |
| [#78](https://github.com/JM-Brun/llm-lab/issues/78) | Open: concept-to-code / Build dependency evidence; the route reconciliation records only the crosswalk boundary. |

The source-level work represented by #225, #355, #415, #417, #514, #517, #422, #424 and #429 is closed. Their completed decisions and evidence remain in the canonical sources and linked audit records; their old checklists are not active work.

## Maintenance rule

Do not add replacement checklists here. When a new defect is found, record reproducible evidence in the owning GitHub issue. Change canonical sources only when an accepted design or implementation decision requires it. Preserve dated audit reports as evidence, but do not use their historical unchecked boxes as live status.
