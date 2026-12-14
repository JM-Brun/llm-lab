# Project overview

**Audience:** newcomers, contributors and AI agents needing a reliable high-level model of LLM Lab.  
**Purpose:** explain what the project is, what it contains and where to find authoritative details.

This is an orientation document, not a complete inventory, technical specification or source of truth. Use the [documentation index](README.md) to find the smallest useful reference for a task.

## 1. What LLM Lab is

LLM Lab is a bilingual (French/English), self-contained, code-first learning and experimentation project for understanding how large language models work, building and testing a small model, and investigating model behavior.

It connects intuition, mathematics, readable implementations, tests and controlled experiments—from text and tokens through prediction, generation and learning. The goal is to understand and reconstruct the mechanisms of an LLM, not to train a production-scale model.

- [Public learning site — French](https://jm-brun.github.io/llm-lab/) · [English](https://jm-brun.github.io/llm-lab/en/)
- [GitHub repository](https://github.com/JM-Brun/llm-lab)
- [Contributor guide](../CONTRIBUTING.md)

The public repository and site must remain independently understandable and buildable. Private repositories and external services are not reading or build dependencies.

### Design principles

LLM Lab is designed around a small set of complementary rules:

- **Understand the mechanism, then reconstruct it.** Connect intuition, mathematical formulation, readable code, tests and controlled experiments. The goal is to explain a small language model end to end, not to train a production-scale model.
- **Keep learning experiences distinct.** Understand builds the conceptual model; Build implements and verifies it; Practice applies and tests understanding; Deepen explores optional extensions; Stories provide independent editorial narratives. Review consolidates Understand and points back to its lessons; it is not another curriculum.
- **Use a learning graph, not one compulsory chain.** Make essential prerequisites explicit, distinguish useful background from optional depth, and preserve the difference between conceptual order, computational dataflow and implementation dependencies.
- **Give every page a clear learner purpose.** Use flexible page archetypes and progressive disclosure, not a mandatory template. Keep each page self-contained, synthesize rather than concatenate sources, and add a companion page, visual, exercise or interaction only when it answers a distinct question or improves understanding.
- **Make reasoning reconstructible.** Conceptual skeletons expose the central question, mental model, reasoning chain, concepts, formal structure, distinctions, limits and links without replacing the full explanation.
- **Use recurring examples with restraint.** A coherent narrative thread may reward recognition across lessons, but must remain implicit, independently understandable and subordinate to the scientific objective. French and English threads have their own source conventions.
- **Ground claims in inspectable evidence.** State assumptions and limits; distinguish intuition, derivation, implementation, tests and empirical results. Keep examples, code and experiments reproducible where applicable.
- **Build knowledge from sources rather than collect links.** Inspect and extract claims, compare and validate them, synthesize reusable knowledge, then integrate it into the appropriate learning space with provenance.
- **Preserve bilingual and public completeness.** French and English must remain substantively equivalent. Public learning content must not depend on private repositories or undocumented external context.

Detailed authoring and review rules: [Contributor guiding principles](contributor-guiding-principles.md) and [Reader experience and editorial method](reader-experience-and-editorial-method.md). The [Conceptual skeleton contract](conceptual-skeleton-contract.md) governs skeletons; the [source integration workflow](workflows/source-to-learning-system-integration.md) and [validation protocol](workflows/source-to-knowledge-validation.md) govern source-to-knowledge work.

## 2. What learners can explore

The site has **five top-level spaces over a shared knowledge foundation**. They serve different purposes and do not form one mandatory linear sequence.

| Space | Purpose |
|---|---|
| **Main learning path — Understand** | Build a coherent mental model through a curated conceptual progression |
| **Build from scratch — Build** | Inspect, implement, test and explain a small LLM |
| **Practice & experiment** | Solve problems, reconstruct mechanisms, code and test hypotheses |
| **Deepen** | Explore advanced mathematics, research, architectures and limitations |
| **Stories** | Read independent editorial stories and bounded collections, including year-specific calendars |

**Review is not a sixth space.** It is the consolidation/retrieval dimension supporting Understand: summaries, revision sheets, flashcards, visual recall and self-assessment. Review resources point back to the lessons they support; Practice focuses on application and transfer.

Detailed model: [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md).  
Authoritative curriculum and module evidence: [Learning path](learning-path.md).

## 3. What the repository contains

### Educational content and artifacts

- Bilingual Quarto lessons under `site/fr/` and `site/en/`.
- Understand lessons and the guided route; Build lessons, code modules and tests.
- Dedicated Practice pages; Deepen lessons and reference material.
- Story pages and edition-specific editorial material.
- Review resources and page-based lesson-support relationships.
- Notebooks, experiments, reports, diagrams and explanatory assets.

Not every intended resource type is complete or globally registered. In particular, do not infer a complete flashcard catalogue, universal activity registry or generalized calendar-edition system merely because the corresponding model is discussed.

### Canonical data and metadata

| Family | Canonical owner |
|---|---|
| Page identity, language, purpose, status and page relations | `LLM-LAB-PAGE-MAP v1` blocks in Quarto pages |
| Concepts and scientific domains | `data/concepts.yml`, `data/domains.yml` |
| Non-page implementation resources | `data/resources.yml` |
| Understand guided route | `data/guided-route.yml` |
| Curriculum, Build milestones and evidence | `docs/learning-path.md` plus implementation code/tests |
| Computational operations and dataflow | `data/computational-graph.yml` |
| External source catalogue and classification | `data/sources.yml`, `data/source-taxonomy.yml` |
| Atomic source extractions | `data/extractions/<source-id>.yml` |
| Historical events and relations | `data/history-pilot.yml` |
| Page-based revision support | Page metadata, interpreted by ProjectIndex and the revision audit |
| Stories and calendar membership | Edition-specific editorial decisions and story pages; no generalized canonical collection registry yet |

Project-level metadata also includes architecture contracts, schemas, provenance records, extraction comparisons, learning-path models, audit reports, inventories, backlogs, workflow and skill definitions, metric definitions and validation evidence. These meta-representations describe the project; they do not replace the canonical content or registries.

For authoritative ownership and relation rules, see [Information architecture](information-architecture.md).

## 4. Graphs are specialized, not universal

LLM Lab has several related but non-interchangeable graph families:

| Model | What it represents |
|---|---|
| Semantic knowledge | Concepts, domains and typed conceptual relations |
| Page/navigation | Hierarchy, suggested navigation and useful page relationships |
| Pedagogical route | Lesson progression and justified learning prerequisites |
| Revision support | Aids linked to lessons and separately assessed support sufficiency |
| Practice associations | Dedicated activities linked to lessons |
| Build dependencies | Implementation milestones, modules and verification dependencies |
| Computational graph | Operations, consumed/produced data and generation, scoring and training branches |
| Source/provenance | Sources, versions, extraction items, locators and evidence |
| Historical model | Dated events, sources and historical relations |
| Editorial collections | Story membership and order within an edition |

The computational graph, concept graph, page graph and pedagogical route must remain distinct. The [canonical computational spine](canonical-computational-spine.md) explains the shared prediction computation and its operational branches. See also [knowledge architecture interoperability](knowledge-architecture-interoperability.md).

## 5. Tools, Project Intelligence and validation

There are two main tool areas:

- **Learning implementation:** reusable Python code in `src/llm_lab/`, tests in `tests/`, experiments and reports in `experiments/` and `reports/`.
- **Site/knowledge maintenance:** scripts in `site/tools/` that validate canonical data, generate Quarto/site projections, build indexes and produce reports.

The implemented Project Intelligence subset is read-only. It indexes a bounded set of pages, concepts/domains, page relations, route memberships, implementation resources and page-based revision relations. It also provides a concept-centred coverage report and an opt-in cross-graph evidence query. It is not complete cross-family coverage, a recommendation engine or an authoring database.

**CLI status:** the current `pyproject.toml` has no `[project.scripts]` entry point. Individual Python scripts such as `report_project_index.py` and `cross_graph_query.py` are usable, but there is no unified installed project CLI. See the [site tooling guide](../site/tools/README.md).

Shared CI runs Python quality/tests, domain validators, Quarto and rendered-output checks. A unit test, Quarto render, browser inspection, accessibility review and learner validation are different kinds of evidence; report them separately. Do not add a workflow per concept, page or graph node.

## 6. Workflows and agent skills

The inspected `main` snapshot (2026-11-30) contains 9 workflow Markdown files under `docs/workflows/` and 19 specialist skills under `.agents/skills/`. These are orientation counts, not canonical metrics.

Keep responsibilities separate:
- **Workflows** define procedures, ordered steps, hand-offs and quality gates.
- **Skills** select and coordinate specialist responsibilities.
- **Registries** own canonical data.
- **Validators and tests** enforce invariants.

Common entry points:

| Task | Start here |
|---|---|
| Ingest an external source | [Source extraction skill](../.agents/skills/source-extraction/SKILL.md) and [normative source workflow](workflows/source-to-learning-system-integration.md) |
| Integrate extracted knowledge | [Source-to-learning integration skill](../.agents/skills/source-to-learning-integration/SKILL.md) |
| Audit pages or learning paths | [Audit skill routing](../.agents/skills/audit-skill-routing/SKILL.md) |
| Change canonical concepts or graph models | [Knowledge architecture audit](../.agents/skills/knowledge-architecture-audit/SKILL.md) |
| Add or revise learning content | [Knowledge change workflow](../.agents/skills/knowledge-change-workflow/SKILL.md) |
| Query project structure | [Project Intelligence documentation](project-intelligence-layer.md) and [site tooling guide](../site/tools/README.md) |

For nontrivial or multi-owner tasks, consult the [agent context-loading guide](agent-context-loading.md). Focused tasks should load only their specialist contract, canonical owner and validator.

## 7. Where to go next

- New to the documentation: [Documentation index](README.md).
- Need canonical ownership rules: [Information architecture](information-architecture.md).
- Need the full architecture model: [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md).
- Need canonical architecture owners: [Architecture implementation map](llm-lab-architecture-implementation-backlog.md) and [Information architecture](information-architecture.md).
- Need current implementation maturity: [Project status](project-status.md).
- Need strategic priorities and active tasks: [Roadmap](roadmap.md) and live GitHub Issues/PRs.
- Need to contribute: [CONTRIBUTING.md](../CONTRIBUTING.md).

## 8. Maintenance rule

Update this overview only when the product definition, top-level spaces, major data families, tool boundaries or workflow/skill entry points materially change. Do not update it for every new lesson, source, concept or exercise; those belong in their owning registries and inventories. Keep volatile counts and detailed rules in their canonical owners, and distinguish implemented, partial, proposed, deferred and unassessed capabilities.
