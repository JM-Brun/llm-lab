# Source review — [Author, “Title”]

**Source ID:** `stable-source-id`  
**Author/creator:** [Name or organization]  
**Publisher:** [Publisher]  
**Publication/version:** [Verified date/version or unknown]  
**Canonical URL:** [URL]  
**Review date:** YYYY-MM-DD  
**Source type / language / audience:** [Type] / [Language] / [Audience]

## 1. Scope, provenance and scan status

State exactly how the source was accessed. Distinguish direct inspection from indexed reconstruction, mirrors, APIs and repository snapshots.

| Component | Status | Coverage and evidence | Limitations |
|---|---|---|---|
| Author-authored text | not-inspected | | |
| Figures/media | not-inspected | | |
| Code/data | not-inspected | | |
| Comments/community | not-inspected | | |
| Linked resources | not-inspected | | |
| Metadata/version | unknown | | |
| Licence/reuse rights | unknown | | |

**Overall status:** [exact value from `scan_statuses` in `data/source-taxonomy.yml`]. Explain why. A citation or link alone is discovered/selected, not scanned. A complete text reconstruction does not make the whole source fully scanned if other in-scope components remain unresolved.

## 2. Atomic contribution inventory

Link the structured extraction. Summarize the strongest items and their disposition. Use `evidence_confidence_levels` for technical evidence and `item_dispositions` for each item; use `assessment_levels` for novelty and complementarity.

| Item ID | Contribution | Evidence confidence | Novelty | Complementarity | Item disposition and rationale |
|---|---|---|---|---|---|
| `source-id:item-id` | | | | | |

Include redundant, rejected and deferred contributions; do not report only the items integrated into the project.

### Three-level editorial reading

| Level | Review question | Source-grounded contribution to retain |
|---|---|---|
| Information | What does the source teach us? | Facts, definitions, results, mechanisms and evidence. |
| Understanding | What does it help us explain or reconstruct better? | Causal/dependency links, mathematical intuition, intermediate steps, examples and conceptual bridges. |
| Perspective | What does it make us see differently or notice for the first time? | Alternative framing, hidden assumption, counter-intuition, high-level connection or concise observation. |

Record the strongest contribution(s) and their exact locators. A level may legitimately have no distinct contribution. A perspective does not need a new page: it may be integrated as a sentence, contrast, optional note or link in an existing lesson. Distinguish a source's own claim from reviewer interpretation and retain its limitations.

## 3. Technical assessment

### Correct and useful
- [Claim + scope/assumptions + locator]

### Claims requiring qualification
- [Claim + issue + correction + evidence]

### Unsupported or incorrect
- [Claim + reason + independent evidence]

Distinguish source claims from reviewer interpretation. For important technical claims, prioritize primary literature, official documentation and reproducible implementations over repeated tutorial statements.

## 4. Source-local knowledge model

Summarize the source's own concepts, operations, intermediate objects and typed relations. Link a graph if useful.

Explicitly label inferred nodes/edges. Do not present the reconstruction as an ontology authored by the source.

## 5. Source teaching route

Reconstruct the actual order and function of sections. Identify explicit versus inferred prerequisites/outcomes, worked examples, practice, missing scaffolding and likely learner audience.

## 6. Differential comparison with LLM Lab

Compare against actual canonical pages, concept registry, routes, exercises, Build implementation and visual resources.

| Learner question | Source treatment | Existing project treatment | Gap or complementarity | Decision |
|---|---|---|---|---|

Separate:
- concept-level comparison;
- page-level comparison;
- curriculum/route comparison;
- implementation/experiment comparison.

## 7. Integration decision

List exact files/pages/concepts/routes changed, or state explicitly why no project change is warranted. Keep source graph, canonical concept graph, source teaching order and project learner route distinct.

## 8. Visual assets and rights

List each figure separately: locator, asset URL, actual-byte inspection, creator, caption, licence, attribution, accessibility, current-use context and reuse status. If only a placeholder/caption was seen, do not claim visual inspection.

**Preservation rule:** an audit is not a removal exercise. Never remove, replace, hide, disable or convert an existing embedded illustration to link-only as part of rights review. Record unknown/restrictive terms and escalate potential concerns to the project owner. Any exceptional change to an existing asset requires a separate explicit instruction. For a proposed new use, defer embedding/adaptation until the exact asset and permission are verified.

## 9. Validation evidence

Record exact commit/PR and actual CI, bilingual render, schema, link, accessibility and rights checks. Distinguish checks run from checks pending.

## 10. Open questions and next actions

Use bounded, verifiable follow-ups with evidence needed to close each one.
