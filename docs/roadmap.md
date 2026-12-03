# Learning and project roadmap

**Role:** long-horizon learning strategy and project principles.  
**Not a backlog:** GitHub Issues and Pull Requests are the only place to track actionable work, priorities, owners, dependencies and completion state.

For current maturity, see [project status](project-status.md). The [critical project evaluation (2026-12-03)](audits/critical-project-evaluation-2026-12-03.md) records a strategic diagnosis and maps recommendations to existing issue owners; it is not a parallel backlog. For current work, use the [live issue filters](backlog-dashboard.md#live-issue-filters) and the [issue-governance contract](issue-governance.md). The former detailed roadmap, including dated audit snapshots and timeboxed task sequences, is preserved in the [archive](archive/roadmaps/repository-roadmap-history-2026-12-02.md).

## Strategic direction

LLM Lab aims to provide a coherent, bilingual path from the first token to understanding, reconstructing and experimenting with a small language model:

1. **Understand:** explain the scientific and mathematical foundations, from text and tokenization through representations, Transformer computation, prediction and generation.
2. **Build:** implement a small GPT through inspectable data preparation, forward computation, loss, gradients, optimization, validation and generation.
3. **Practice and experiment:** make reasoning testable through exercises, controlled experiments and reproducible evidence.
4. **Deepen:** provide optional mathematical, architectural and research extensions without turning them into prerequisites for the core path.
5. **Stories:** use independent, self-contained narratives to illuminate selected ideas without creating a competing curriculum.

Understand and Build are distinct learning paths. They share canonical concepts and code references but do not form one mandatory sequence. Practice supports either path; Deepen is optional; Stories remain independently readable.

## Quality gates

- Improve existing explanations before adding pages, modules or experiments.
- Distinguish structural presence, scientific correctness, rendered usability, implementation tests and learner mastery. Evidence for one does not imply the others.
- Preserve explicit assumptions, counterexamples, limitations, source provenance and bilingual equivalence.
- Keep code and experiments reproducible, inspectable and proportionate to the learning question.
- Do not claim training, checkpoint parity, model quality or learner outcomes without the corresponding evidence.
- Keep the project maintainable: reuse canonical registries, validators and workflows; do not create per-concept automation or parallel metadata systems.

## Expansion principle

New capabilities should follow demonstrated learning needs and validated prerequisites. A useful progression is:

- establish reliable conceptual and numerical foundations;
- build and test a small autoregressive model;
- run a reproducible training experiment with held-out evaluation;
- extend to fine-tuning, efficient adaptation and evaluation only when the earlier model and evidence path support meaningful comparisons.

This is a strategic dependency model, not an execution schedule. GitHub issues define the actual bounded work and its order.
