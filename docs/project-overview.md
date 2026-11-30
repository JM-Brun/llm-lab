# Project overview

**Audience:** newcomers, contributors and AI agents that need a reliable high-level model of LLM Lab.  
**Purpose:** explain what the repository is, what it contains, how its parts relate, and where to go next without requiring a full documentation read.

This is an orientation document, not a canonical data registry, technical specification, complete inventory or project-status dashboard. Follow links to the owning documents for details.

## 1. What LLM Lab is

LLM Lab is a bilingual (French/English), self-contained, code-first learning and experimentation project for understanding how large language models work, building and testing a small model, and investigating model behavior.

Its educational thread connects intuition, mathematics, readable implementations, tests and controlled experiments. It is designed to help readers understand and reconstruct the mechanisms of an LLM—from text and tokens through prediction, generation and learning—rather than to train a production-scale model.

- Public learning site: [French](https://jm-brun.github.io/llm-lab/) · [English](https://jm-brun.github.io/llm-lab/en/)
- Repository: [JM-Brun/llm-lab](https://github.com/JM-Brun/llm-lab)
- Main contributor entry: [CONTRIBUTING.md](../CONTRIBUTING.md)

The public repository and site must remain independently understandable and buildable. Private repositories and external services are not reading or build dependencies.

## 2. What learners can explore

The site has **five top-level spaces over a shared knowledge foundation**. They serve different purposes and must not be forced into one universal sequence.

| Space | Purpose | Typical material |
|---|---|---|
| **Main learning path — Understand** | Build a coherent mental model of LLMs through a curated conceptual progression | Core lessons, explanations, mathematics, worked examples and guided route |
| **Build from scratch — Build** | Inspect, implement, test and explain a small LLM | Implementation milestones, Python modules, code, tests, tensor contracts and reproducibility evidence |
| **Practice & experiment** | Apply knowledge, solve problems and test hypotheses | Dedicated question/exercise pages, coding tasks, derivations, numerical experiments and mini-projects |
| **Deepen** | Explore advanced or adjacent topics without making them mandatory prerequisites | Research, mathematical derivations, alternative architectures, limitations and comparisons |
| **Stories** | Discover ideas through independent editorial stories and bounded collections | Advent-calendar editions by year, individual stories and thematic series |

**Review is not a sixth space.** It is the consolidation and retrieval dimension supporting the Main learning path: summaries, revision sheets, flashcards, visual recall and self-assessment. Its resources should point back to the lessons they support. Review does not replace Practice, whose purpose is application and transfer.

The distinction between the spaces is editorial and pedagogical, not merely navigational. A concept may appear in several spaces, but each occurrence serves a different learning task.

Detailed model: [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md).  
Authoritative curriculum and module evidence: [Learning path](learning-path.md).

## 3. What the repository contains

The repository contains more than published lesson pages. Its principal content and artifact families are:

### Learner-facing and educational content

- Bilingual Quarto pages under `site/fr/` and `site/en/`.
- Core Understand lessons and their guided route.
- Build lessons, implementation modules and supporting tests.
- Dedicated Practice pages and activity collections.
- Deepen lessons and reference material.
- Story pages and edition-specific editorial material, including advent calendars.
- Review resources and page-based lesson-support relationships.
- Notebooks, small experiments, reports, diagrams and other explanatory artifacts.

Not every intended resource type is complete or represented by a global registry. In particular, do not infer a complete flashcard catalogue, universal activity registry or generalized annual-calendar system merely because the corresponding editorial or pedagogical model is documented.

### Canonical data and metadata

| Data family | What it describes | Current owner |
|---|---|---|
| Page identity and navigation metadata | Stable page IDs, language, purpose, destination, status and typed page relationships | `LLM-LAB-PAGE-MAP v1` blocks in Quarto pages |
| Concepts and domains | Language-independent concepts, classifications and typed semantic relations | `data/concepts.yml`, `data/domains.yml` |
| Non-page implementation resources | Reusable implementation artifacts and their associations | `data/resources.yml` |
| Understand route | The nine-stage guided conceptual route | `data/guided-route.yml` |
| Curriculum and Build milestones | Module order, prerequisites, evidence and implementation status | `docs/learning-path.md` and implementation code/tests |
| Computational model | Operations, data artifacts, typed dataflow, branches and graph views | `data/computational-graph.yml` |
| External source catalogue | Source identity, versions, classification, access and scan/integration status | `data/sources.yml` |
| Source extractions | Atomic source-located claims, ideas, explanations, visuals, experiments and proposals | `data/extractions/<source-id>.yml` |
| Source taxonomy | Controlled source facets and status vocabularies | `data/source-taxonomy.yml` |
| Historical model | Events, sources and historical relations | `data/history-pilot.yml` |
| Revision support | Page-based aid-to-lesson declarations and support assessments | Page metadata, interpreted by ProjectIndex and the revision audit |
| Editorial collections | Story membership and edition decisions | Edition-specific editorial documents and story pages; no generalized canonical collection registry yet |

These are separate owners because they represent different entities and relation semantics. A source is not an extraction; an extraction is not a concept; a page is not a concept; a computational edge is not a learning prerequisite.

For authoritative ownership and relation rules, see [Information architecture](information-architecture.md).

### Metadata about the project itself

The project also maintains documentation and structured records describing its own organization:

- Architecture and ownership contracts.
- Page, concept, resource, source and computational schemas.
- Source provenance, extraction records and comparison/synthesis material.
- Learning-path and editorial models.
- Audit reports, inventories, implementation backlogs and dated handoffs.
- Skill and workflow definitions.
- Metric definitions, validation rules and test evidence.

These meta-representations describe the project; they do not replace the canonical content or registries they describe. Dated reports are evidence snapshots, not automatically current state.

## 4. Graphs and relationships

LLM Lab uses **multiple specialized graph families**, not one universal graph. Their identities may be connected, but their edges answer different questions.

| Model | Question it answers |
|---|---|
| Semantic knowledge graph | Which concepts exist and what typed conceptual relations connect them? |
| Page/navigation graph | Which pages are hierarchically related, recommended before/after, or useful together? |
| Pedagogical route | In what justified progression should a learner encounter the core lessons? |
| Revision relations | Which aids support which lessons, and what support sufficiency has been assessed? |
| Practice associations | Which dedicated activities are linked to which lessons? |
| Build dependencies | What implementation milestones, modules and verification evidence depend on one another? |
| Computational graph | What operations are performed, what data is consumed/produced, and how do generation, scoring and training branches relate? |
| Source/provenance model | Which source/version supports an extracted item or an integration decision? |
| Historical model | Which dated events, sources and historical relations are represented? |
| Editorial collection model | Which independent stories belong to a particular edition or collection, and in what editorial order? |

The computational graph, concept graph, page graph and pedagogical route must remain distinct. The attached conceptual-spine work and [canonical computational spine](canonical-computational-spine.md) explain the shared prediction computation and its generation, scoring and training branches.

See [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md) and [Knowledge architecture interoperability](knowledge-architecture-interoperability.md).

## 5. Tools, validation and automation

The repository has two related but distinct code/tool areas:

- **Learning implementation:** reusable Python code under `src/llm_lab/`, tests under `tests/`, and experiments/reports under `experiments/` and `reports/`.
- **Site and knowledge maintenance:** scripts under `site/tools/` that read canonical data, validate contracts, generate Quarto/site projections, build indexes and produce reports.

Examples of maintenance tools include page/concept/resource/source/computational validators, learning-map and graph generators, `ProjectIndex`, `report_project_index.py` and `cross_graph_query.py`.

### Project Intelligence status

The implemented Project Intelligence subset is a **read-only query and analysis layer**, not a new database or source of truth. It can index published pages, concepts/domains, page relations, route memberships, implementation resources and page-based revision relations. It also provides a concept-centred coverage report and an opt-in cross-graph evidence query.

Important limits remain: the coverage matrix does not yet represent complete Build/computation/source/Practice mappings; cross-graph querying is concept-centred and does not traverse every graph family; a complete diagnostic suite and recommendation engine are not implemented.

### CLI status — important distinction

The repository has runnable Python command-line scripts, including `report_project_index.py` and `cross_graph_query.py`. The current `pyproject.toml` does **not** declare a unified installed CLI entry point under `[project.scripts]`. The Project Intelligence documentation explicitly treats a shared dispatcher as a possible future interface, not an implemented command.

Do not describe the project as having a unified CLI unless the packaging and implementation are subsequently changed and verified.

Tool usage: [Site tooling guide](../site/tools/README.md).  
Project Intelligence: [Project Intelligence Layer](project-intelligence-layer.md).

### Validation and CI

Python quality checks, tests, metadata/registry validators, Quarto rendering and rendered-output checks are orchestrated through existing shared CI workflows. Preserve the principle of shared validation entry points; do not create one GitHub Actions workflow per concept, page or graph node.

A passing unit test, a successful Quarto render, a browser inspection, an accessibility review and learner validation are different kinds of evidence. Report them separately.

## 6. Workflows and agent skills

The repository contains **9 documented workflow files** under `docs/workflows/` and **19 specialist skills** under `.agents/skills/` on the inspected `main` snapshot (2026-11-30). These counts are an orientation snapshot, not canonical project metrics.

Their responsibilities differ:

- **Workflows** define ordered procedures, hand-offs, quality gates and expected deliverables.
- **Skills** select, distribute and coordinate specialist responsibilities for an agent task.
- **Canonical registries** own the data.
- **Validators and tests** enforce structural and semantic invariants.

Typical tasks have dedicated entry points:

| Task | Entry point |
|---|---|
| Ingest an external source | `.agents/skills/source-extraction/SKILL.md` and the [normative source workflow](workflows/source-to-learning-system-integration.md) |
| Coordinate extraction and integration | `.agents/skills/source-to-learning-integration/SKILL.md` |
| Audit pages or learning paths | `.agents/skills/audit-skill-routing/SKILL.md` then the smallest suitable specialist skill |
| Change concepts, metadata or graph models | `.agents/skills/knowledge-architecture-audit/SKILL.md` |
| Add or revise learning content | `.agents/skills/knowledge-change-workflow/SKILL.md` |
| Contribute generally | [Contributor guide](../CONTRIBUTING.md) |

For efficient model context loading, use [Agent context-loading guide](agent-context-loading.md). Do not read all workflows, skills or architecture documents for every task.

## 7. How to navigate the documentation

- New to the project: [Documentation index](README.md), then this overview.
- Want the authoritative architecture: [Information architecture](information-architecture.md).
- Want to understand the learning ecosystem: [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md).
- Want current implementation gaps: [Architecture implementation backlog](llm-lab-architecture-implementation-backlog.md) and [Project status](project-status.md).
- Want to contribute: [CONTRIBUTING.md](../CONTRIBUTING.md).
- Want to perform a specific operation: [Documentation index by task](README.md#start-by-intent).

## 8. Maintenance contract for this overview

Update this document when the product definition, top-level learning spaces, major content families, canonical data families, tool boundaries or workflow/skill entry points materially change.

Do not update it for every new lesson, source, concept or exercise. Those belong in their owning registries and inventories. Do not copy volatile counts, full page lists, detailed schemas or audit findings here.

When an implementation status is stated, keep it evidence-based and link to the owner that records the details. In particular, distinguish:
- implemented and tested;
- implemented but only partially covered;
- documented target or proposal;
- explicitly deferred;
- not assessed.

For routine maintenance, start from the [documentation index](README.md) and follow the owning contract.
