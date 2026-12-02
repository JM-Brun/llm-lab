# Architecture implementation map

**Role:** stable navigation to LLM Lab's canonical architecture and data owners.  
**Not a backlog:** implementation tasks, priorities, assignees, dependencies and current status belong exclusively to GitHub Issues and Pull Requests.

The former implementation backlog and its dated execution snapshots are preserved in the [archive](archive/architecture/architecture-implementation-audit-history-2026-12-02.md). Its checklists and status tables are historical evidence, not current work.

## Canonical owners

| Concern | Canonical source | Contract / interpretation |
|---|---|---|
| Concepts and domains | `data/concepts.yml`, `data/domains.yml` | Semantic entities and typed conceptual relations; see [information architecture](information-architecture.md) |
| Page identity and authored content | `site/**/*.qmd`, PAGE-MAP metadata | Page identity, destination and editorial role; see [page metadata schema](page-metadata-schema.md) |
| Understand route | `data/guided-route.yml` | Ordered pedagogical route; see [learning path](learning-path.md) |
| Build path | `docs/learning-path.md`, `data/resources.yml`, implementation code and tests | Implementation milestones and evidence; distinct from Understand prerequisites |
| Practice | Dedicated Practice pages and their page metadata | Activities and experiments; no parallel global activity registry is implied |
| Computational dataflow | `data/computational-graph.yml` | Operations, tensors, dependencies and named views; see [graph schema](computational-graph-schema.md) and [canonical spine](canonical-computational-spine.md) |
| Sources and extractions | `data/sources.yml`, `data/extractions/` | Source identity, extraction records and provenance; see [source catalogue schema](source-catalogue-schema.md) and [source lineage](source-lineage-architecture.md) |
| Historical model | `data/history-pilot.yml` | Historical events and relations; chronology is not causal influence |
| Stories and editions | Authored story pages and the edition-specific calendar manifest | Editorial membership is distinct from concept and curriculum relations |
| Project Intelligence | `site/tools/project_index.py` and derived reports | Read-only projections over canonical owners; not an authoring registry |

## Relation families remain distinct

- **Concept relations** express semantic or explanatory relationships.
- **Pedagogical routes** express a recommended learning progression.
- **Computational edges** express operation/data dependencies.
- **Build dependencies** express implementation order and evidence gates.
- **Source lineage** connects sources, extractions, claims and destinations.
- **Revision relations** connect learning aids to lessons.
- **Editorial membership** groups independent stories into a collection or edition.

Do not infer one relation family from another. In particular, computational edges are not automatically pedagogical prerequisites, chronological story order is not a prerequisite graph, and source association is not claim-level evidence.

## Operational ownership

The cross-registry reconciliation boundary is [issue #1554](https://github.com/JM-Brun/llm-lab/issues/1554), coordinated with the high-level learning-design issue [#130](https://github.com/JM-Brun/llm-lab/issues/130). Specialist issues own their bounded domains. Follow the links and current state in GitHub; do not copy their task lists or status into this document.

For current implementation maturity, consult the concise [project status](project-status.md). For active work, use the [live issue filters](backlog-dashboard.md#live-issue-filters).

## Maintenance rule

Change this map only when a canonical owner, source or architectural boundary changes. Do not add priorities, checkboxes, execution sequences, issue-state snapshots or a second task register here.
