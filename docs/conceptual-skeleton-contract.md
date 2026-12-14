# Conceptual skeletons — shared editorial and revision contract

**Status:** shared editorial contract; implemented through existing curriculum, lesson and collection-specific sources.  
**Scope:** compact conceptual representations used to plan, explain, synthesize and revise a topic, lesson, series or independent story.

This contract generalizes the skeleton principles already used by the Understand meta-skeleton review and the Calendar Skeleton View. It does not create a new curriculum, concept registry, graph family, revision registry or authoring format. Existing canonical sources remain authoritative.

## 1. Purpose

A conceptual skeleton is the **smallest faithful structure from which the subject's reasoning can be reconstructed**.

It has two complementary uses:

- **Learner-facing:** recover the central question, mental model, reasoning chain, key distinctions and limits without rereading the entire exposition.
- **Author-facing:** define the high-level intellectual architecture that the explanation or series must develop, in a defensible order, while exposing missing links and redundant sections.

A skeleton is not a short article, a generic abstract, a list of headings or a decorative concept map. It must expose the logic connecting ideas.

## 2. Canonical ownership and projections

The skeleton is a derived editorial representation, not a competing source of truth.

| Information | Canonical owner | Skeleton responsibility |
|---|---|---|
| Concept identity and semantic relations | `data/concepts.yml`, `data/domains.yml` | Reuse stable concepts and typed relations; do not redefine them |
| Computational operations and dataflow | `data/computational-graph.yml`, `docs/canonical-computational-spine.md` | Preserve operation order, data artifacts and typed operational branches; do not serialize sibling uses into one path |
| Curriculum module scope and pedagogical dependencies | `docs/learning-path.md` | Preserve module boundaries and genuine pedagogical prerequisites; do not infer them from dataflow |
| Understand stages and lesson membership | `data/guided-route.yml` | Show the reader-facing pedagogical progression without creating another route |
| Lesson outcomes and synthesis mapping | `lesson_contracts` in `data/guided-route.yml` | Preserve each lesson's intended outcome and its primary synthesis destination |
| Scientific explanation and evidence | Published lesson/story pages and validated source records | Point to the authoritative explanation and evidence |
| Review traversal and revision roles | Existing Review projection and revision contracts | Present a revision-oriented view of the same curriculum |
| Calendar/story membership and local order | Collection/edition-specific editorial source | Show one story's reasoning; editorial order is not a prerequisite chain |

A skeleton may be maintained as authored content where editorial judgement is required, or generated as a projection where its structure is already canonical. Do not copy route order, concept definitions or lesson contracts into a new YAML registry.

## 3. Minimum intellectual structure

Adapt the representation to the subject. Include only elements that materially help reconstruction; do not force every topic into a fixed diagram.

1. **Question and answer:** what problem is being addressed, and what is the concise resolution?
2. **Central mental model:** the governing idea, object or mathematical structure.
3. **Reasoning chain:** the transformations, causal links, proof steps or decisions that connect the starting point to the result.
4. **Concepts and relations:** the essential notions and the role each plays.
5. **Formal structure:** equations, variables, units, assumptions and interpretation where relevant.
6. **Distinctions and limits:** nearby notions not to conflate, validity conditions, counterexamples and scope boundaries.
7. **Minimal reconstruction anchor:** a worked example, key result, diagram or experiment sufficient to make the reasoning concrete.
8. **Retrieval cue:** a focused question or prompt that tests reconstruction rather than recognition.
9. **Connections:** links to the full explanation, prerequisites, subsequent ideas, relevant Build implementation or Practice activity.

The visual form should express the subject's actual structure: pipeline, dependency graph, comparison, proof map, state transition, tensor-shape map, timeline or another suitable representation. A flowchart is not the default when the relations are not sequential.

## 4. Boundaries between learning resources

These resources have distinct jobs and should complement rather than duplicate one another.

| Resource | Primary job | Must not become |
|---|---|---|
| Main lesson / story | Develop the explanation, evidence and examples in full | A compressed cheat sheet |
| Conceptual skeleton | Expose the structure and reasoning needed to reconstruct the subject | A replacement for the explanation or a second curriculum |
| Synthesis | Recover the central question, mechanism, core result, distinctions and limits | A mere list of terms |
| Revision sheet | Provide a compact, organized reference for later review | A duplicate lesson |
| Flashcards | Prompt active retrieval of a precise fact, relation, equation or distinction, with a checkable answer | A miniature exposition or trivia deck |
| Visual recall | Reconstruct a relation, process, geometry or architecture from a visual cue | An illustration without a retrieval purpose |
| Practice activity | Apply, calculate, derive, debug, implement or transfer knowledge | A revision aid or passive recap |
| Deepen resource | Extend the model with derivations, alternatives, assumptions or research | A mandatory detour in the core route |

A single artifact may serve more than one role only when those functions are genuinely integrated and separately identifiable. Metadata must continue to declare one primary revision role under the existing revision contract.

## 5. Fidelity and scientific quality

- Every statement in a skeleton must be supported by its authoritative lesson/story or by validated evidence explicitly adopted by it.
- Preserve the direction and meaning of dependencies; association is not causation, and conceptual relation is not automatically a learning prerequisite.
- Preserve material assumptions, notation, units, conditions of validity and limitations.
- Distinguish definitions, hypotheses, derived results, empirical observations, examples and interpretations.
- Do not silently repair a gap by importing an unstated fact. Mark the gap for investigation or explanation.
- A simplification is acceptable only if it preserves the conclusion's scope.
- The skeleton must not cause the source exposition, examples, equations, references or caveats to be removed.
- French and English versions must preserve the same conceptual structure, mathematical content, assumptions and caveats; wording and cultural examples may be localized.

## 6. Use across LLM Lab

- **Understand:** the global skeleton must connect two complementary structures without conflating them. The **guided route** in `data/guided-route.yml` gives the pedagogical order (nine stages, including an early generation preview and later detailed treatment); the **computational spine** in `data/computational-graph.yml` and `docs/canonical-computational-spine.md` describes the actual input/forward computation and its typed branches. The shared path runs from text and token IDs through embedding lookup, positional information, Transformer-block operations, final states, logits and the conditional next-token distribution. Q/K/V are internal operations of each block, not a stage after final contextualized states. The distribution then supports distinct uses: generation selects and feeds back a generated token; observed-target scoring measures a target without updating parameters; evaluation applies scoring to held-out data and stops before updates; training aggregates target losses, differentiates and updates parameters. Context design is an application-level input operation performed before each model call, even though its lesson appears after the generation lesson in the pedagogical route. Keep the route order, computational dataflow and Build implementation dependencies distinct. Lesson-level skeletons align with canonical lesson outcomes.
- **Review:** the revision route is a projection of the same curriculum. Synthesis pages and retrieval aids preserve stage and lesson order; they do not define a second curriculum.
- **Build:** a skeleton may expose the implementation sequence and tensor/data contracts, but Build dependencies remain distinct from conceptual prerequisites.
- **Practice:** skeletons may link to exercises and experiments; they do not absorb exercise collections or solutions.
- **Deepen:** a skeleton can organize a non-linear topic or research extension without imposing a mandatory reading order.
- **Stories and calendars:** a local skeleton helps reconstruct one independent story. Collection order remains editorial and must not be interpreted as cumulative prerequisites.

The calendar-specific implementation remains governed by [Calendar Skeleton View](calendar-skeleton-view-contract.md). The Understand/Review relationship remains governed by [Parallel learning and review routes](parallel-review-route-contract.md) and [Revision resource contract](revision-resource-contract.md).

## 7. Acceptance criteria

A skeleton is ready when:

- its central question and answer are explicit;
- a reader can explain the reasoning chain in their own words;
- its concepts and relations are correctly typed and traceable;
- equations and diagrams are interpretable without guessing missing assumptions;
- important distinctions and limitations are visible;
- its links point to the authoritative lesson, source, Build or Practice destination;
- it does not duplicate or contradict canonical route, concept or revision metadata;
- the full explanation remains intact;
- FR/EN versions preserve semantic parity where both are published.

A skeleton that is visually attractive but cannot support reconstruction fails this contract. A skeleton that merely repeats headings also fails.

## 8. Maintenance

When the underlying lesson, concept relation, curriculum stage or scientific result changes, review the affected skeleton and its links. Do not create a dedicated workflow per skeleton: use the existing editorial review, source-validation and site-validation processes. Report structural validity separately from pedagogical sufficiency; the latter remains an editorial judgement and, where needed, requires learner evidence.
