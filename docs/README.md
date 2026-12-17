# Documentation index

This index is the **navigation layer** for the repository documentation. It helps readers find the smallest useful set of documents for a task; it does not define a second source of truth.

For the shared rules governing author-facing and learner-facing conceptual skeletons, see [Conceptual skeleton contract](conceptual-skeleton-contract.md). It complements, rather than replaces, the specialized Understand/Review and calendar contracts.

For a concise explanation of the project, start with [Project overview](project-overview.md). For canonical ownership and metadata rules, use [Information architecture](information-architecture.md). For the product-level relationship between learning spaces, shared knowledge and graph families, use [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md).

## Start by intent

| I want to… | Start here |
|---|---|
| Understand the project and its learning spaces | [Project overview](project-overview.md) · [Learning path](learning-path.md) |
| Contribute or change project structure | [Contributor guide](../CONTRIBUTING.md) · [Information architecture](information-architecture.md) |
| Write or revise a lesson, skeleton or review resource | [Conceptual skeleton contract](conceptual-skeleton-contract.md) · [Reader experience and editorial method](reader-experience-and-editorial-method.md) |
| Learn about LLMs | [Published learning site](https://jm-brun.github.io/llm-lab/) · [Learning path](learning-path.md) |
| Ingest, compare or synthesize sources | [Source-to-learning integration workflow](workflows/source-to-learning-system-integration.md) |
| Change canonical knowledge or computational models | [Information architecture](information-architecture.md) · [Canonical computational spine](canonical-computational-spine.md) |
| Understand provenance and extraction | [Source lineage architecture](source-lineage-architecture.md) · [Source catalogue schema](source-catalogue-schema.md) |
| Work on calendars or editorial collections | [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md#46-stories--editorial-collections-calendars-and-future-projects) |
| Inspect GPT-2 checkpoints or representation contracts | [Checkpoint embedding inspection](gpt2-checkpoint-embedding-inspection.md) · [Representation contracts](learning/representation-contracts-change-impact.md) |
| Query repository structure and coverage | [Project Intelligence Layer](project-intelligence-layer.md) |
| Audit pages or a learning path | [Audit skill routing](../.agents/skills/audit-skill-routing/SKILL.md) |
| Find a technical contract, schema or validator | [Information architecture — canonical documentation index](information-architecture.md#11-canonical-documentation-index) |
| Understand current status and remaining work | [Project status](project-status.md) · [GitHub open issues](https://github.com/JM-Brun/llm-lab/issues?q=is%3Aissue+is%3Aopen) |

Specialist audits, page reviews and visual-asset decisions are discoverable from their owning issue, workflow or local index. They are intentionally not promoted to this top-level entry point.

## Architecture at a glance

The repository has one shared knowledge foundation and several specialized models and reader experiences. Keep these distinctions intact:

- **Product and learning experience:** five top-level spaces — Main learning path (Understand, supported by Review), Build, Practice & experiment, Deepen, and Stories.
- **Canonical information:** page metadata, concepts/domains, non-page resources, source catalogue/extractions, curriculum, computational graph, historical model and editorial decisions each have their own owner.
- **Specialized relations:** concept semantics, page navigation, pedagogical progression, implementation dependencies, computational dataflow, source provenance, revision support and editorial membership are not interchangeable.
- **Tools and projections:** Python readers, validators, tests, Quarto generators, ProjectIndex and reports read canonical sources or derive projections; generated output is not an authoring source.
- **Workflows and skills:** workflows define procedures and gates; skills route and coordinate responsibilities; registries own canonical data; validators enforce invariants.

See [Project overview](project-overview.md) for the concise inventory and [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md) for the detailed model.

## Canonical owners and reference documents

| Subject | Canonical owner / reference |
|---|---|
| Page content and identity | `site/**/*.qmd`; `LLM-LAB-PAGE-MAP v1`; [page metadata schema](page-metadata-schema.md) |
| Concepts and domains | `data/concepts.yml`, `data/domains.yml`; [information architecture](information-architecture.md) |
| Non-page implementation resources | `data/resources.yml`; resource contract in [information architecture](information-architecture.md) |
| Understand route | `data/guided-route.yml`; [learning path](learning-path.md) |
| Build milestones and evidence | [Learning path](learning-path.md), implementation code/tests and `data/resources.yml` |
| Computational operations and dataflow | `data/computational-graph.yml`; [graph schema](computational-graph-schema.md), [canonical spine](canonical-computational-spine.md) |
| External sources and extraction | `data/sources.yml`, `data/extractions/`; [source catalogue schema](source-catalogue-schema.md) |
| Page-based revision relationships | Page metadata and [revision resource contract](revision-resource-contract.md) |
| Practice activities | Dedicated Practice pages and their page metadata; a complete canonical activity registry is not established |
| Stories and calendar editions | Editorial decisions and authored story pages; a generalized collection/edition registry is not established |
| Project Intelligence | [Project Intelligence Layer](project-intelligence-layer.md); `site/tools/project_index.py` and related query/report scripts |

The detailed ownership, relation semantics, validators and maintenance procedure are maintained in [Information architecture](information-architecture.md). Do not duplicate its contracts here.

## Agent and model entry points

- [Agent context-loading guide](agent-context-loading.md): minimum context profiles for common tasks, conditional references and hand-off expectations.
- [Audit skill routing](../.agents/skills/audit-skill-routing/SKILL.md): selects the smallest suitable audit skill set.
- [Source extraction skill](../.agents/skills/source-extraction/SKILL.md): Phase A source inspection and extraction.
- [Source-to-learning integration skill](../.agents/skills/source-to-learning-integration/SKILL.md): coordinates extraction and integration phases.
- [Knowledge change workflow skill](../.agents/skills/knowledge-change-workflow/SKILL.md): routes cross-cutting knowledge/page changes.

Do not load every linked document by default. Start from the task-specific entry point, follow its required references, and load additional contracts only when the task touches their domain.

## Work tracking boundary

GitHub Issues and Pull Requests are the sole operational backlog. Documentation describes canonical models, contracts, methods and durable evidence; it must not duplicate issue priorities, task checklists, assignees, dependencies or live status. See the [issue-governance contract](issue-governance.md) and [live issue filters](backlog-dashboard.md#live-issue-filters).

## Audit and historical evidence

Dated audit reports and review evidence are organized in [audits/](audits/). They preserve observations, decisions and validation limits; they are not current work queues.

Completed operational handoffs and dated backlog snapshots are retained in the [documentation archive](archive/README.md). Consult GitHub issues and pull requests for live status and follow-up ownership.

For the next focused pass after the December 2 curriculum/documentation batch, consult the [next-pass handoff](archive/operational-handoffs/documentation-rationalization-next-pass-2026-12-02.md). The [intermediate follow-up](archive/operational-handoffs/documentation-rationalization-follow-up-2026-12-02.md) and [initial handoff](archive/operational-handoffs/documentation-rationalization-next-session-2026-12-02.md) preserve the earlier review sequence. All are dated session aids, not backlogs.

## Maintenance rule

Update this index only when a canonical entry point, ownership boundary or task route changes. Keep detailed rules in their owning documents. Generated inventories and reports should be derived from canonical files; do not hand-maintain counts here. Review links and task routes when adding, renaming or retiring a major workflow, skill, schema or tool.
