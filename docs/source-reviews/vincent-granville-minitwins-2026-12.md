# Source review: Vincent Granville — MiniTwins / Twins (December 2026)

## Scope and evidence boundary

This review concerns the LinkedIn Pulse source supplied by the project maintainer:

- https://www.linkedin.com/pulse/new-dnn-architecture-1m-dims-backpropagation-vincent-granville-dyc2e/

The LinkedIn article body could not be retrieved directly. The available technical description comes from the author/company-controlled BondingAI overview:

- https://bondingai.io/vincent-granville-minitwins

The overview describes MiniTwins as a deterministic, gradient-free optimizer and reports results up to one million dimensions. It separately presents Twins as a larger system intended for LLM pre-training without backpropagation and as an alternative to AdamW. These are claims made by the source publisher. No full paper, source code, raw benchmark logs, model checkpoint, training corpus, or independent reproduction was inspected.

The source is therefore registered as `partially-scanned`; its claims remain unverified. The extraction is not an endorsement of the reported results.

## Main technical distinction

The source is useful as a prompt to separate three components of training:

1. **Model and forward computation:** a parameterized function that produces predictions.
2. **Objective:** a scalar loss or other criterion evaluated for given parameters.
3. **Optimizer:** the algorithm that proposes parameter changes to improve the objective.

Backpropagation is reverse-mode differentiation applied to the computational graph. It computes derivatives efficiently; it is not itself the optimizer. SGD or AdamW then uses gradients (and, for AdamW, optimizer state) to construct parameter updates.

A gradient-free optimizer changes the information and search procedure used to propose updates. It does not remove the objective, the need to evaluate it, or the computational cost of finding good parameters. It is therefore inaccurate to equate "no backpropagation" with "no learning cost" or "no optimization."

## Claims and evidence status

| Item | What the source publisher says | Current status | What is missing |
|---|---|---|---|
| MiniTwins | Deterministic, gradient-free optimization over 2 to 1,000,000 dimensions | Unverified | Algorithm, update rule, code, evaluation count, convergence analysis |
| 1M benchmark | About 65 seconds on CPU | Unverified author-reported result | Objective, hardware, precision, stopping rule, raw logs, independent reproduction |
| 10k benchmark | 0.17 seconds and 90% loss reduction; Powell 164 seconds and 100% loss reduction | Unverified author-reported result | Full Table 5, identical budgets, tolerances, repeated runs and matched hardware |
| Twins | Proposed LLM pre-training system without backpropagation, positioned against AdamW | Unverified author claim | Architecture, model/data scale, training run, quality metrics, compute budget, checkpoint |
| Complexity claim | Avoids quadratic layer-to-layer cost of standard neural networks | Unverified and underspecified | Exact operation being counted, asymptotic derivation, model assumptions and measured cost |

The 10k comparison must not be summarized as a simple speedup: the reported loss reductions differ (90% versus 100%). Runtime without solution quality and a common evaluation budget is not a fair optimization comparison. The overview itself says AdamW comparisons are forthcoming; it does not supply them.

## Comparison with existing LLM Lab lessons

### Existing canonical coverage

- `site/fr/gradients.qmd` and `site/en/gradients.qmd` already explain the gradient as the derivative of the objective with respect to parameters, the chain rule, backpropagation, numerical checks and the role of the optimizer.
- `site/fr/training-loop.qmd` and `site/en/training-loop.qmd` already distinguish forward pass, loss, gradient and optimizer update; they explicitly identify the optimizer as the component that turns gradients (and possibly internal state) into parameter updates.
- The guided route places gradients before the training loop.

The source's main conceptual opening—an optimizer need not be gradient-based—is complementary to the existing core explanation, but it does not currently justify changing that core path. The current lessons explain the standard method accurately; the source has not yet supplied enough inspectable algorithmic detail to teach MiniTwins or Twins.

### Item-level disposition

- **MiniTwins method:** `defer`. Candidate for an optional contrast in the gradients lesson only after the actual algorithm is inspected.
- **1M and 10k benchmarks:** `defer`. Candidate for a reproducible optimization experiment, not for a headline performance claim.
- **Twins LLM-training proposal:** `defer`. Do not describe it as a demonstrated AdamW replacement.
- **Optimizer versus differentiation distinction:** retain as an editorial clarification candidate. Check whether the existing gradient and training-loop lessons already make this separation sufficiently explicit before changing either page.

No canonical concept, computational-graph node, relation, or mandatory route change is proposed in Phase A.

## Verification plan

1. Obtain the complete LinkedIn article or a stable author-controlled copy and record its exact version and access date.
2. Obtain the MiniTwins technical paper, appendices, code and exact benchmark configurations.
3. Reproduce the 10k benchmark with identical objective, hardware, precision, stopping criteria and explicit function-evaluation budgets.
4. Report both runtime and achieved objective value; repeat across multiple objective instances and initializations where applicable.
5. Inspect scaling at 100k and 1M dimensions and measure memory, function evaluations and wall-clock time.
6. Obtain Twins technical documentation and a reproducible LLM pre-training run. Compare with AdamW on the same architecture, data, token budget, compute budget and evaluation suite.
7. Define and derive the claimed layer-to-layer complexity reduction before using it pedagogically.

## Decision

**Keep as an optional research lead; defer learner-facing integration.**

The source's useful contribution at this stage is the question it raises, not a validated answer: which parts of neural-network learning require differentiation, and which are choices of optimization algorithm? LLM Lab should preserve the standard backpropagation path while making room for a carefully bounded comparison if the method and evidence become inspectable.

## Traceability

- Source ID: `vincent-granville-new-dnn-architecture-minitwins`
- Extraction: `data/extractions/vincent-granville-new-dnn-architecture-minitwins.yml`
- Source record: `data/sources.yml`
- Wiki Knowledge source note: `wiki/sources/granville-new-dnn-architecture-minitwins.md` in the companion repository
