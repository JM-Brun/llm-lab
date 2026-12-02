# Editorial boundary audit — core Understand route (2026-11-04)

The full source-level audit, including its scope, page evidence, findings and preservation decisions, is preserved in [docs/audits/editorial-boundary-audit-2026-11-04.md](audits/editorial-boundary-audit-2026-11-04.md).

## Follow-up against current source — 2026-12-02

The original findings are retained as a dated snapshot. A focused source check confirms:

- **F1 — logits / probabilities:** the logits pages retain score-vector interpretation and the mathematical consequences of score differences, but delegate the full softmax/distribution explanation to the canonical probabilities pages. Temperature's decoding treatment is linked rather than duplicated as a second full tutorial.
- **F2 — text-data learning outcome:** the text-data pages no longer promise whitespace-only splitting as an outcome. The bilingual tokenization-strategies pages now explicitly teach why a whitespace-only split is insufficient and show concrete counterexamples.
- **F3 — embedding lookup / contextualization:** the complementary ownership decision remains valid; no merge or content deletion is indicated.
- **F4 — text-data / tokenization strategies:** the complementary page roles remain valid.

This was a source-level comparison only. It is not a new scientific reference audit or a fresh browser review. #320's four-page browser review is closed and does not establish scientific correctness. The report's original recommendations and checkboxes are historical; there is no separate remediation queue here.
