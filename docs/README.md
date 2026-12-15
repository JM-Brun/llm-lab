# Documentation index

This index is the **navigation layer** for the repository documentation. It helps readers find the smallest useful set of documents for a task; it does not define a second source of truth.

For the shared rules governing author-facing and learner-facing conceptual skeletons, see [Conceptual skeleton contract](conceptual-skeleton-contract.md). It complements, rather than replaces, the specialized Understand/Review and calendar contracts.

For a concise explanation of the project, start with [Project overview](project-overview.md). For canonical ownership and metadata rules, use [Information architecture](information-architecture.md). For the product-level relationship between learning spaces, shared knowledge and graph families, use [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md).

## Start by intent

| I want to… | Start here | Then consult |
|---|---|---|
| Design a conceptual skeleton or revision view | [Conceptual skeleton contract](conceptual-skeleton-contract.md) | [Parallel learning and review routes](parallel-review-route-contract.md), [Calendar Skeleton View](calendar-skeleton-view-contract.md) |
| Understand what LLM Lab is and contains | [Project overview](project-overview.md) | [README](../README.md) |
| Apply the project design principles to content or contributions | [Contributor guiding principles](contributor-guiding-principles.md) | [Reader experience and editorial method](reader-experience-and-editorial-method.md), [Conceptual skeleton contract](conceptual-skeleton-contract.md) |
| Start learning about LLMs | [Published learning site](https://jm-brun.github.io/llm-lab/) | [Learning path](learning-path.md) |
| Understand the learning spaces and their boundaries | [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md) | [Architecture implementation map](llm-lab-architecture-implementation-backlog.md) |
| Contribute code, content or documentation | [Contributor guide](../CONTRIBUTING.md) | [Information architecture](information-architecture.md) |
| Apply the independent French and English narrative threads | [Reader experience and editorial method — language-specific narrative guidance](reader-experience-and-editorial-method.md#a-discreet-recurring-narrative-thread) | [Contributor guiding principles](contributor-guiding-principles.md) |
| Ingest an external source | [Source-to-learning integration workflow](workflows/source-to-learning-system-integration.md) | [Source validation protocol](workflows/source-to-knowledge-validation.md), [source catalogue schema](source-catalogue-schema.md) |
| Compare sources and synthesize a topic | [Source-to-learning integration workflow](workflows/source-to-learning-system-integration.md) | [Source comparison templates](templates/) and source records in `data/` |
| Research visual resources for a concept lesson | [Embedding-space visual research and pedagogical allocation](audits/embedding-space-visual-research-2026-12-08.md) | [Pedagogical visual design process](pedagogical-visual-design-process.md), [visual asset register](visual-assets-register.md) |\n| Audit pages or a learning path | [Audit skill routing](../.agents/skills/audit-skill-routing/SKILL.md) | The selected specialist skill and its owning workflow |
| Improve the readability of Understand lessons | [Understand reading-experience audit](audits/understand-reading-experience-review-2026-12-15.md) | [Reader experience and editorial method](reader-experience-and-editorial-method.md), then the existing page/visual/navigation audit owners |
| Audit or change canonical knowledge models | [Information architecture](information-architecture.md) | [Knowledge architecture audit skill](../.agents/skills/knowledge-architecture-audit/SKILL.md) |
| Understand the computation/dataflow model | [Canonical computational spine](canonical-computational-spine.md) | [Computational graph schema](computational-graph-schema.md) |
| Understand representation dimensions and change impact | [Representation contracts and change propagation](learning/representation-contracts-change-impact.md) | [Canonical computational spine](canonical-computational-spine.md), [computational graph schema](computational-graph-schema.md), [tensor lesson](../site/en/tensors.qmd) |
| Inspect GPT-2's published input embedding table | [Checkpoint embedding inspection](gpt2-checkpoint-embedding-inspection.md) | [Exact tokenizer mapping validation](gpt2-tokenizer-mapping-validation.md), [embedding inspection helpers](../src/llm_lab/foundations/embedding_inspection.py), [checkpoint loader](../src/llm_lab/foundations/checkpoint_inspection.py) |
| Understand causal inference and causal analysis of LLMs | [Causal reasoning and causal analysis](causal-reasoning-and-llms.md) | [Causal-inference source review](source-reviews/causal-inference-foundations-2026-12.md), [canonical computational spine](canonical-computational-spine.md) |
| Query project structure and coverage | [Project Intelligence Layer](project-intelligence-layer.md) | [Site tooling guide](../site/tools/README.md), [metric registry](project-metric-registry.md) |
| Understand sources, provenance and extraction records | [Source lineage architecture](source-lineage-architecture.md) | [Source catalogue schema](source-catalogue-schema.md), [source process audit](source-process-audit.md) |
| Understand calendars and editorial collections | [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md#46-stories--editorial-collections-calendars-and-future-projects) | [2026 calendar redesign](advent-calendar-editorial-redesign.md), [Skeleton View contract](calendar-skeleton-view-contract.md), [next steps](advent-calendar-next-steps.md) |
| Find a technical contract, schema or validator | [Information architecture — canonical documentation index](information-architecture.md#11-canonical-documentation-index) | The named schema, validator and tests |
| Understand current status and remaining work | [Project status](project-status.md) | [Architecture implementation map](llm-lab-architecture-implementation-backlog.md), [long-range roadmap](roadmap.md) |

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
