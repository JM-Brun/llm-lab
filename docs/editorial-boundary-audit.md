# Editorial boundary contract: general foundations and LLM applications

**Status:** durable maintainer boundary distilled from the first-pass audit of 2026-10-27. The complete historical inventory and its evidence are preserved in [the archived audit](audits/editorial-boundary-audit-2026-10-27.md).

## Decision rule

- General mathematical definitions, derivations, proofs and reusable examples belong canonically in `wiki-knowledge` as maintainer knowledge.
- LLM Lab owns the application of those ideas to token prediction, Transformer computation, training, generation and evaluation.
- LLM Lab remains a self-contained public learning environment: no private repository is a build-time or reading dependency. Public lessons must include every definition, assumption, derivation, example, caveat and exercise required for their LLM-specific learning objective. Cite accessible public sources.
- Do not expose private Wiki URLs or concept IDs in reader-facing content. Cross-repository traceability belongs in maintainer-facing records.
- Keep a page when its primary learner question concerns an LLM-specific mechanism, even if it uses general mathematics. Refactor only when its main explanatory value is a general treatment that belongs elsewhere.
- Page ownership is conceptual, not one-to-one: an applied page may use several general concepts, and one concept may support several applied pages.
- Preserve the minimum prerequisites needed to understand the local claim. Advanced general derivations may be optional, but do not remove essential mathematics merely to eliminate overlap.

## Canonical owners

- [Reader experience and editorial method](reader-experience-and-editorial-method.md) owns page roles, self-contained explanations, progressive disclosure and editorial quality.
- [Knowledge and learning ecosystem architecture](llm-lab-knowledge-learning-architecture.md) owns the boundaries between learning spaces and their shared knowledge foundation.
- [Content-section mapping](content-section-mapping.md) owns page-by-page content responsibilities.
- [Learning path](learning-path.md) owns the curriculum crosswalk and Build milestones.

This contract does not authorize moving content, creating new pages, or reducing public explanations without a specific, evidence-backed editorial decision.
