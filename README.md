# LLM Lab

LLM Lab is a bilingual, code-first learning and experimentation project for people who want to understand how language models work, build their components, and investigate their behavior. It connects intuition, mathematics, readable implementations, tests, and controlled experiments—from text and tokenization through attention and generation, with training, adaptation, evaluation, and efficiency as longer-term goals.

The aim is to learn from small, inspectable models and evidence, not to train a production-scale LLM from scratch.

## Position in the project ecosystem

LLM Lab owns its LLM-specific learning material, implementations, tests, and experimental evidence. It is complementary to [Society Lab](https://github.com/JM-Brun/society-lab) (documentary analysis of societal issues), [J-DriftX](https://github.com/JM-Brun/J-DriftX) (scientific modelling research), and [Knowledge Stories](https://github.com/JM-Brun/knowledge-stories) (public educational publishing). It is not a general-purpose ML curriculum or a dependency of those projects. This repository and its public site remain self-contained; private knowledge bases are not required to read, build, or validate it.

**[Explore LLM Lab in French](https://jm-brun.github.io/llm-lab/) · [Explore in English](https://jm-brun.github.io/llm-lab/en/)**

## How the lab is designed

- **Understand before scaling.** Follow inference through a small model before studying how its parameters learn. The guided build, pretrained-model adaptation, and cross-cutting evaluation have distinct dependencies; advanced mathematics is available when needed, not a blanket prerequisite.
- **Learn at different depths.** The site connects conceptual explanations, a guided build, optional deep dives, exercises, and experiments. It supports non-linear navigation and progressive disclosure while keeping necessary definitions and caveats visible.
- **Test the mathematics and code.** Use worked examples, explicit shapes and conventions, numerical edge cases, invariants, gradients, and reference comparisons where appropriate. Readable teaching implementations take priority over optimized kernels.
- **Measure and challenge claims.** Define questions and baselines; record data provenance, configurations, seeds, metrics, compute costs, and limitations. Use counterexamples and failure analysis, and distinguish an illustration, a passing test, and an experimental result.
- **Keep the public material complete and bilingual.** French and English should preserve the same claims and qualifications. The public lab must stand on its own even when general concepts are also developed in a separate private knowledge base; no private repository is a reading or build dependency.
- **Respect provenance and reuse.** Cite the work that supports a claim, check rights for code, data, and figures, and avoid committing secrets, raw datasets, or model weights.
- **Find the project doctrine.** The concise principles and canonical references are collected in the [Project overview](docs/project-overview.md); detailed authoring rules live in the [contributor guiding principles](docs/contributor-guiding-principles.md).

## Start here

New to the repository? Read the concise [project overview](docs/project-overview.md), then use the [documentation index](docs/README.md) to find information by task. Contributors should start with [CONTRIBUTING.md](CONTRIBUTING.md).

## Learning architecture

The site has five top-level spaces over a shared knowledge foundation: Main learning path (Understand, supported by Review), Build, Practice & experiment, Deepen, and Stories. They have distinct pedagogical purposes and progression semantics; they are not one mandatory linear route. See the [knowledge and learning ecosystem architecture](docs/llm-lab-knowledge-learning-architecture.md) for the model and [learning path](docs/learning-path.md) for authoritative curriculum objectives, prerequisites and evidence.

## Architecture and maintenance

[Information architecture](docs/information-architecture.md) owns canonical data, metadata and relation semantics. The [documentation index](docs/README.md) routes readers to the relevant schema, validator, workflow or specialist skill. The [architecture implementation backlog](docs/llm-lab-architecture-implementation-backlog.md) records bounded gaps; the [project status](docs/project-status.md) records implementation evidence. Do not treat overview documents or dated audits as replacements for canonical owners.
 
## Inspiration and sources

Sebastian Raschka's [*Build a Large Language Model (From Scratch)*](https://github.com/rasbt/LLMs-from-scratch) provides a major implementation and scope reference, not a mandatory table of contents. The lab also draws on visual explanations such as [Jay Alammar's Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/) and the practical perspective of the [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/). The [annotated references](docs/references.md) describe these and other sources, their roles, and reuse boundaries; the [source lineage architecture](docs/source-lineage-architecture.md) defines how source identity, inspection history and evidence-linked provenance are maintained. Primary papers and official documentation remain important for checking technical claims.

For how this lab positions itself against comparable public learning projects, see the [comparable-projects landscape](docs/comparable-projects-landscape.md).

## Current state

The NumPy reference implements inference with a small, randomly initialized decoder-only GPT, plus loss, training-window, and decoding helpers. Its output demonstrates generation mechanics, not learned language quality. A complete tokenizer/corpus pipeline, training loop, and trained-model evaluation are still planned. See [project status](docs/project-status.md) for evidence and limitations.

## Run locally

You need Python 3.12 or later and [uv](https://docs.astral.sh/uv/). Core exercises use small inputs and run on CPU.

```bash
uv sync --locked --dev
uv pip install --python .venv/bin/python -r docs/requirements-tokenizer-example.txt
uv pip install --python .venv/bin/python -r docs/requirements-history-validation.txt
uv run --locked pytest
uv run --locked python experiments/decoding-distribution/run.py
```

The two documentation requirements files supply dependencies used by site checks and tests; reinstall them after a fresh `uv sync --locked --dev`. The last command compares decoding distributions for fixed synthetic logits. Its [report](reports/decoding-distribution.md) explains the baseline, results, and limits; it does not measure language quality.

The core implementation uses NumPy. The lockfile records the resolved Python dependencies; optional PyTorch support can be installed with `uv sync --locked --dev --extra ml`. Reusable code lives in `src/llm_lab/`, tests in `tests/`, and experiment definitions and evidence in `experiments/` and `reports/`. Notebooks are explanatory rather than the sole home of reusable logic.

## Render the site

Install [Quarto](https://quarto.org/docs/get-started/) separately; CI uses version 1.11.9. From the repository root:

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/build_learning_map.py
uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/render_history_pilot.py
quarto render site
```

The first command validates the canonical page/concept metadata and generates the bilingual learning-map data and guided-route Markdown partials. The route is maintained in [`data/guided-route.yml`](data/guided-route.yml); the generated partials are tracked because Quarto expands their includes before project pre-render hooks run. The second command generates the bilingual history timeline includes. The site is written to `site/_site/`.

## Contribute

**Architecture and maintenance entry point:** [Information architecture and metadata governance](docs/information-architecture.md). It is the index for the canonical sources, their ownership boundaries, the generated projections, and the maintenance workflow. Use the [contributor guide](CONTRIBUTING.md) for the practical change workflow; detailed rules remain in their owning documents.

- Ownership, cross-document references, and update rules: [information architecture](docs/information-architecture.md). The map above is an index; the linked documents remain authoritative for their own subject.
- External-source ingestion, extraction, synthesis, provenance and quality gates: [normative integration workflow](docs/workflows/source-to-learning-system-integration.md), [validation protocol](docs/workflows/source-to-knowledge-validation.md), and [current process audit](docs/source-process-audit.md).

For pedagogical reviews, the project includes two focused agent skills under `.agents/skills/`: [Understand Path Audit](.agents/skills/understand-path-audit/SKILL.md) reviews the conceptual reader journey, page-to-page transitions, readability and editorial harmonization; [Build Path Audit](.agents/skills/build-path-audit/SKILL.md) reviews implementation dependencies, milestone handoffs, code, tests and reproducibility. They preserve the distinction between the two pathways in [the learning path](docs/learning-path.md); neither treats one as a prerequisite for the other.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution modes, setup, Git hooks, and checks. The toolchain uses pytest for tests, Ruff for linting and formatting, mypy for type checking, pre-commit hooks, and GitHub Actions for Python and site checks. Passing these checks or rendering the site does not by itself establish scientific correctness, learner understanding, or visual quality.

The [roadmap](docs/roadmap.md) records priorities; the [information architecture](docs/information-architecture.md) indexes the metadata, page composition, and audit contracts. Site sources are in `site/`; project guidance and research notes are in `docs/`.

## License

Project code is released under the MIT License. CC BY-SA 4.0 applies only to original project-authored prose in Quarto pages and documentation. All non-text assets (including local SVGs, diagrams, images, screenshots and fonts) are excluded from these project grants unless a separate asset-level licence is explicitly recorded. Third-party materials retain their own terms. See [LICENSE.md](LICENSE.md), [licensing scope](docs/licensing-scope.md), and the [visual asset register](docs/visual-assets-register.md).
