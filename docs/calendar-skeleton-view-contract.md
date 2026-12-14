# Calendar Skeleton View — synthesis and revision contract

**Status:** implementation contract for the Day 02 pilot, tracked by [#2072](https://github.com/JM-Brun/llm-lab/issues/2072)  
**Scope:** reader-facing synthesis/revision presentation for the 24 independent Advent Calendar 2026 stories.

## 1. Purpose

This document is the **calendar-specific specialization** of the shared [Conceptual skeleton contract](conceptual-skeleton-contract.md). It adds constraints for independent editorial stories and their page presentation; where the two documents overlap, the shared contract defines the general intellectual and scientific-fidelity principles, while this document governs the calendar implementation.

A Skeleton View is a compact, structured representation of a story that helps a reader reconstruct its reasoning after reading it. It is not a shortened replacement for the story, a second article, or an automatically generated abstract.

The reader should be able to move between two complementary modes on the same day page:

- **Read the story:** the complete narrative and scientific development.
- **Review the skeleton:** the question, conceptual structure, mechanism, equations, distinctions, limits and retrieval cue needed to reconstruct the story.

The story remains the authoritative source for its claims and explanations. The skeleton is a reader-facing projection of that content.

## 2. Boundaries with existing learning spaces

The calendar is a collection of 24 independent, story-led Deepen lessons. Its numerical order is editorial and seasonal; it does not define prerequisites or a cumulative curriculum.

The Skeleton View must remain distinct from:

| Existing space | Responsibility | Relationship to Skeleton View |
|---|---|---|
| Understand | Canonical conceptual learning route | Link to relevant canonical lessons; do not reproduce them |
| Review | Alternative revision traversal of the Understand curriculum, projected from `data/guided-route.yml` | Do not add calendar days to this route or duplicate its stage model |
| Deepen / calendar story | Full, independent scientific story | Authoritative content from which the skeleton is derived |
| Practice & experiment | Exercises, calculations and reproducible experiments | Link to relevant activities; do not embed exercise collections |
| Concept registry | Canonical concept identity and typed semantic relations | Reuse existing concept IDs and relations; do not create a parallel taxonomy |

A calendar Skeleton View is therefore a **local view of one story**, not a new curriculum, route, graph or revision-resource registry.

## 3. Reader experience

The page offers two complementary entry points in one document:

1. **Review first** — a compact skeleton near the top, directly reachable from the page and its table of contents.
2. **Read in depth** — the complete existing story follows, with its order, figures, examples, equations, references and editorial flow preserved.

The initial implementation is deliberately **not** a tabbed hide/show interface. Keeping both sections in the document avoids duplicating or hiding the authoritative explanation, preserves browser find and print behavior, and works without client-side state. The skeleton links to the full explanation; the story remains available immediately below it.

## 4. Editorial skeleton

Use the following as a content contract, not as a rigid sequence of mandatory headings. Omit a block when it genuinely does not apply; adapt the visual form to the subject.

1. **Guiding question and answer** — the problem the story addresses and its concise resolution.
2. **Central idea / mental model** — the one conceptual structure that makes the subject intelligible.
3. **Reasoning chain or mechanism** — the ordered steps, causal links or transformations.
4. **Concepts and relations** — essential terms and the role each plays.
5. **Equations and assumptions** — relevant formulae, variable definitions, units, hypotheses and interpretation.
6. **Distinctions and limits** — nearby concepts that must not be conflated, conditions of validity, counterexamples and scope boundaries.
7. **Minimal worked example or key result** — the smallest example that lets the reader reconstruct the argument.
8. **Active-recall prompt** — one focused question; its correction can be disclosed separately.
9. **Next connections** — links to the full story, canonical concepts, related lessons and the dedicated Practice page where applicable.

The visual structure is chosen for the subject: pipeline, typed graph, comparison, timeline, geometric diagram, equation map or another representation. Do not force every story into a single flowchart.

## 5. Fidelity and conservation rules

- The existing story is not shortened, paraphrased away or reorganized to make room for the skeleton.
- No paragraph, worked example, result, citation, qualification or scientific caveat is removed as part of this feature.
- Every skeleton claim must be supported by the story or by an explicitly validated source already used by the story.
- A simplification must preserve material assumptions, units, conditions of application and limitations.
- A skeleton may point to a longer derivation or example rather than copying it.
- A retrieval prompt tests understanding of the story; it must not introduce a new learning objective.
- The French and English versions must preserve the same concepts, relations, equations, assumptions and caveats, while allowing idiomatic wording.

## 6. Pilot: Calendar Day 02 — surprisal

Use Day 02 as the first pilot because its existing story already establishes a coherent set of distinctions and a useful mathematical spine. Preserve the narrative as-is; the pilot is a presentation addition, not an editorial rewrite.

The skeleton should be grounded in the actual page content, including:

- the predictive distribution at a fixed context, (p_\theta(\cdot\mid c));
- the surprisal of an observed target, (I_\theta(y\mid c)=-\log_b p_\theta(y\mid c));
- the distinction between one observed target (surprisal), an average over a distribution (entropy), and a continuation score (NLL);
- the distinction between scoring an observed continuation, generating a continuation and updating parameters during training;
- the logarithm base and its information unit (bits, nats or hartleys);
- the additivity property for independent events and the chain rule for dependent sequences;
- the limits of the toy distribution and the distinction between token labels and actual tokenizer IDs.

The skeleton should not attempt to compress every proof, derivation or example in the story into a single screen. It should expose the structure and link back to the exact sections for detail.

## 7. Implementation constraints

- Inspect the existing Quarto page structure, styles and interaction patterns before introducing a new component.
- Prefer a small reusable include/component and shared CSS over per-day bespoke implementations.
- Keep story content in `site/<lang>/**/*.qmd`; do not copy the full skeleton into a separate registry.
- Do not add a new calendar YAML registry for skeleton content. The calendar manifest continues to own door metadata and page destinations; the story page owns its explanation and its revision projection.
- Do not alter `data/guided-route.yml`, the Understand Review route, page hierarchy, or concept relations for this feature.
- Do not add automatic LLM generation, spaced-repetition state, analytics or learner accounts in the initial scope.

## 8. Acceptance criteria

### Content
- The skeleton answers the story's guiding question and reconstructs its central reasoning.
- All material claims and mathematical expressions are traceable to the story.
- Distinctions, assumptions, units and limitations are retained.
- It is concise enough for a short review but not so compressed that relations become ambiguous.

### Navigation and rendering
- The skeleton is visible near the beginning of the page and reachable from the table of contents.
- The complete story follows in its original order; no tabbed hide/show mode is required.
- Links from the skeleton resolve to the relevant sections of the full story and to existing canonical resources.
- The skeleton works at desktop and mobile widths and in a direct page load.
- Equations, diagrams, tables and callouts remain legible.
- The view is usable without client-side state and does not create inaccessible duplicate content.

### Bilingual and project integrity
- French and English have equivalent scientific coverage.
- Links resolve to the correct language counterpart and existing Practice destinations.
- No calendar prerequisite sequence or parallel knowledge graph is introduced.
- Quarto render, metadata checks, local-link checks and relevant tests pass.
- The owner inspects both language renders before extending the pattern to further days.

## 9. Rollout

1. Implement and inspect the Day 02 pilot in French and English.
2. Record owner feedback and adjust the reusable pattern.
3. Extend the pattern to the first five days, preserving each story's individual content and visual logic.
4. Inventory the remaining doors and add skeletons only from their accepted story content.
5. Keep the calendar landing page as a door index; do not turn it into a second revision index.

The collection issue and individual day issues remain the owners of implementation status and day-specific scientific/editorial decisions.
