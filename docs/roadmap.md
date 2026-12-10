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


## Corrective focus — 2026-12-10

The next quality gain should come from **closing the evidence gaps in the existing learning system**, not from adding another architectural layer, registry, route or parallel backlog.

### 1. Close the current reader-facing verification loop

Finish the work already owned by the relevant issues, reusing completed source audits and avoiding blanket rewrites:

- [#2145](https://github.com/JM-Brun/llm-lab/issues/2145) owns the page-by-page Understand audit and its evidence reconciliation.
- [#2127](https://github.com/JM-Brun/llm-lab/issues/2127) owns the text-to-representations continuity review.
- [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) owns route-wide visual review and the MathJax investigation.
- [#337](https://github.com/JM-Brun/llm-lab/issues/337) owns the published curriculum/map/menu crosswalk.
- [#2188](https://github.com/JM-Brun/llm-lab/issues/2188) owns the published FR/EN Review route checks.

A source audit, generated-site build, automated browser check, visual inspection, accessibility review and learner-comprehension evidence are different gates. Record only the gate actually inspected; do not make deferred human-only checks block independent technical work.

### 2. Make the Build path demonstrate the full model lifecycle

Keep [#78](https://github.com/JM-Brun/llm-lab/issues/78) as the sole G0–G9 crosswalk; it is not a second implementation checklist.

- G1b corpus/tokenizer preparation and Build dependency reconciliation remain under #78.
- G8 remains exclusively owned by [#656](https://github.com/JM-Brun/llm-lab/issues/656). Its private prerequisite-review gate must be explicitly lifted before implementation begins; do not bypass it.
- G9 pinned GPT-2 checkpoint and tokenizer evidence remains under [#2143](https://github.com/JM-Brun/llm-lab/issues/2143). Complete it only in an environment able to retrieve and hash-verify the pinned artifacts.
- Keep task evaluation (E1) distinct from checkpoint parity (G9), and distinguish random-weight inference from trained language generation.

The target demonstration is a reproducible small-model lifecycle: inputs and targets, forward pass, target loss, verified parameter gradients, optimizer update, separate train/validation observations, checkpoint reload and before/after generation. Each claim requires its corresponding code, test or experiment evidence.

### 3. Preserve bounded parallel work without letting it displace the core

- The Advent Calendar remains under [#1513](https://github.com/JM-Brun/llm-lab/issues/1513); resolve collection-level distinct-contribution and destination decisions before declaring the 24-story set complete.
- Foundations Phase 2 remains under [#2178](https://github.com/JM-Brun/llm-lab/issues/2178), with Phase 3A acceptance under [#2183](https://github.com/JM-Brun/llm-lab/issues/2183). Respect their explicit gates; Foundations is not a prerequisite for Understand or Build.
- Source provenance reconciliation remains under [#1211](https://github.com/JM-Brun/llm-lab/issues/1211).

These tracks can progress independently, but they must not obscure the two core outcomes: a coherent conceptual route and a genuinely reconstructible, testable model.

### Operating decision

Until the evidence gaps above are closed, prefer correction, reconciliation and demonstration over expansion. Do not create a new project-wide issue, registry, graph, workflow, skill or experiment catalogue for this diagnosis. Existing owner issues remain authoritative for actionable scope, priority, dependencies and completion state; [project status](project-status.md) remains the current inventory.
