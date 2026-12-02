# Advent calendar — remaining work and session handoff

## Current correction — Day 08 PR state — 2026-12-01

This update supersedes the earlier statement below that PR #1879 was “not mergeable”. The current GitHub PR metadata reports `mergeable: true`, but the PR is **not ready to merge**:

- PR #1879 remains open at head `5e7b79b43b0416d1a17d4618bb8da6ccc654d964`.
- Its recorded base SHA is `d13920a78ee0ca175d5777d36c538ae825967ea0`, which predates the merge of #1882 (`4e0d92521a71410635eba8b246d18473cf666e1f`). The branch still needs synchronization with current `main`.
- Quarto and secret scanning passed; Python quality/domain checks passed. The test suite failed only on the two generated FR/EN learning-map freshness checks (845 passed, 2 failed, 1 skipped).
- The correction in the FR/EN page source now distinguishes the moment/independence assumptions from the Gaussian simulation. The derivation is mathematically coherent under the stated assumptions, but the page/story review is not complete.
- The canonical map generator still needs to run from a working checkout. Do not hand-edit generated fragments or merge while the required CI test suite fails.

PR #1884, which records the earlier handoff, was merged as `e5dae992a05f415cc56ddbc32f20dae63bbc68c8`; CI, Quarto and secret scanning all passed on its head.


## Session handoff — Day 07 merge and Day 08 blocker — 2026-11-30

This entry supersedes the earlier status notes below where Day 07 PR #1882 was described as open. The merge and the current default-branch state were verified directly.

### Day 07 — canonical destination corrected and merged

[PR #1882](https://github.com/JM-Brun/llm-lab/pull/1882) was squash-merged as `4e0d92521a71410635eba8b246d18473cf666e1f`. The current `main` manifest was re-read after merge and now points to:

- FR: `fr/queries-keys-values`
- EN: `en/queries-keys-values`

The advanced FR/EN pages remain optional deepening resources; no new Q/K/V lesson was created. All three PR checks on the head completed successfully: CI, Quarto site and secret scanning. The merge commit itself did not yet expose separate workflow runs at the time of this check.

**Still open for Day 07:** the story-level outcome and experiment have not been validated. Verify the analogy's boundary against the exact matrix computation; do not imply that attention weights encode semantic relevance or causal explanations; check the controlled Q/K/V perturbation against the Practice companion; then review FR/EN, accessibility/mobile and novice transfer. Keep `page_status: reuse-audit` until these checks justify a different status. See [#1672](https://github.com/JM-Brun/llm-lab/issues/1672).

### Day 08 — PR #1879 remains blocked

[PR #1879](https://github.com/JM-Brun/llm-lab/pull/1879) is still open and not mergeable. On head `5e7b79b43b0416d1a17d4618bb8da6ccc654d964`, Quarto and secret scanning passed, but CI failed on the two generated-map freshness tests. The failure is not resolved by the Day 07 merge.

Required action from a working checkout:

1. Run `uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/build_learning_map.py`.
2. Synchronize the #1879 branch with current `main` (which now includes the Day 07 manifest correction), resolving any conflicts before regenerating if necessary.
3. Inspect the generated FR and EN map fragments; commit only generator-produced outputs to the #1879 branch.
4. Rerun the full CI and verify all checks on the updated PR head.
5. Separately review the variance derivation, FR/EN rendered pages and the claim boundaries; green CI alone does not close the scientific/learner review.

The current execution environment has not produced a repository checkout on which the canonical generator can be run. Do not hand-edit generated files or merge #1879 before the freshness tests pass.

### Day 09 — decision still required before authoring

The reuse audit remains valid: the existing probability, entropy and decoding lessons already cover softmax, entropy and temperature. A distinct story may be justified by the Boltzmann/Gibbs distribution and partition function, including the identity relating entropy to the log-partition function and expected logit. The correspondence `E_i=-z_i`, `k_B=1`, `β=1/T` must be explicitly framed as mathematical, not physical identity.

**Do not create** `day-09-model.md` or the proposed FR/EN story pages until the distinctive outcome and boundary with Day 14 are approved in [#1674](https://github.com/JM-Brun/llm-lab/issues/1674). Parameter sweeps remain in Practice; Day 14 retains the operational temperature/sampling treatment. The proposed page_status `create` is not authorization to draft or publish.

### Immediate execution order

1. From a working checkout, regenerate the FR/EN learning-map fragments for #1879 and rerun CI.
2. Complete Day 08 scientific and rendered review before merge.
3. Continue Day 07 story/experiment review without duplicating the canonical Q/K/V lesson.
4. Resolve Day 09's distinct-scope decision before creating its Content/Meta model or page.
5. Keep #1513 as collection-level owner; do not infer learner validation from merged PRs or green CI.

---

## Session handoff — Day 09 scope audit and PR #1879 — 2026-11-30 23:12 CET

This entry supersedes the immediately preceding conversational handoff where Day 09 was incorrectly described as Q/K/V. The canonical manifest confirms:

- Day 07 = `attention-as-retrieval`, Q/K/V, issue #1672.
- Day 08 = `attention-score-scaling`, issue #1673.
- Day 09 = `softmax-and-statistical-physics`, “Softmax et physique d’une foule”, issue #1674.
- Day 14 = `temperature-and-sampling`, issue #1679.

### Day 07 — canonical destination correction in progress

The source-level audit in [issue #1672](https://github.com/JM-Brun/llm-lab/issues/1672) confirms that the story's primary destination should be the existing core lesson `queries-keys-values`, not the advanced deep dive. The core FR/EN pages carry `type:concept-lesson`, `destination:understand`, `level:core` and explain the search/index/content mental model. The advanced FR/EN pages carry `type:deep-dive`, `destination:deepen`, `level:advanced` and explicitly assume that the Q/K/V roles and general attention computation are already known.

[PR #1882](https://github.com/JM-Brun/llm-lab/pull/1882) updates the Day 07 manifest destinations to the core lesson in both languages; the advanced page remains optional deepening. The issue's stale canonical-owner wording has been corrected. Until PR #1882 merges, the manifest on `main` still points to the advanced page. Remaining gates: validate the manifest and rendered calendar links, then verify the story experiment, analogy limits, FR/EN parity, accessibility/mobile and novice transfer. Keep `page_status: reuse-audit`; no duplicate story lesson is authorized by this correction.

### Day 09 — reuse audit

The bilingual canonical lessons were inspected directly:

- `site/{fr}/probabilites.qmd` / `site/{en}/probabilities.qmd`: softmax definition, normalization, calibration, truth, and distinction between attention and vocabulary softmax.
- `site/{fr,en}/entropy.qmd`: predictive entropy, a worked four-outcome example, and the effect of temperature on entropy.
- `site/{fr,en}/decoding-strategies.qmd`: temperature scaling, limits, numerical examples and an interactive explorer.

The proposed Day 09 destination files and `docs/advent-calendar-pilots/day-09-model.md` do not exist on current `main`. The manifest's `page_status: create` is a proposal, not proof of implementation or approval to draft.

The audit is recorded in [issue #1674](https://github.com/JM-Brun/llm-lab/issues/1674). A distinct story is potentially justified by the Boltzmann/Gibbs distribution and partition function, not by repeating softmax or the operational temperature treatment:

- (p_i=e^{-\beta E_i}/Z), (Z=\sum_i e^{-\beta E_i}).
- For dimensionless logits, the formal mapping is (E_i=-z_i), (k_B=1), (eta=1/T). This is a mathematical correspondence, not a claim that logits are physical energies or that token sampling is thermodynamic equilibrium.
- Reuse (z=(\ln6,\ln2,0,0)), for which (Z=10) and (p=(0.6,0.2,0.1,0.1)), to derive (H(p)=\ln Z-\mathbb E_p[z]) at (T=1). This adds a partition-function/entropy connection without duplicating the existing example.
- Keep temperature-based sampling sweeps with Day 14 and Practice. The “crowd” metaphor must not be presented as a universal model of human decision-making.

**Next gate:** approve the distinct partition-function story scope before creating the Day 09 Content/Meta model or writing its FR/EN page. Then build a source-to-claim dossier and separate Practice experiment. Do not publish or change the manifest status until scientific, rendered, accessibility and novice gates are met.

### PR #1879 — generated-map freshness blocker

[PR #1879](https://github.com/JM-Brun/llm-lab/pull/1879) corrects the variance assumptions for scaled dot-product attention in FR/EN. On head `5e7b79b43b0416d1a17d4618bb8da6ccc654d964`:

- Quarto site: passed.
- Secret scanning: passed.
- Python quality/domain checks: passed.
- Test suite: 845 passed, 2 failed, 1 skipped (98.27% coverage).

The two failures are only the FR/EN generated learning-map freshness checks. The page metadata changed but the generated map fragments have not yet been regenerated. The prescribed command is:

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/build_learning_map.py
```

The current session could not execute this command because the working runtime could not resolve github.com to obtain a repository checkout. Generated files were deliberately not hand-edited. A contributor with a working checkout must run the canonical generator, commit both generated map fragments to the PR branch, and rerun CI. Do not merge before CI passes. Scientific review, rendered inspection and novice comprehension remain separate gates.

### Corrected execution order

1. Regenerate the map fragments and rerun CI for PR #1879; then complete scientific and rendered FR/EN review.
2. Resolve the Day 09 distinct-scope decision in #1674 before creating a page model or story draft.
3. Continue the calendar doors in numerical production order, consuming page-level issue decisions and preserving independent-reader semantics.
4. Keep #1513 as collection-level owner; do not duplicate individual issue checklists or infer learner acceptance from CI/publication.

---


## Documentation ownership — Content / Meta model separation — 2026-11-30

PR #1859 proposes an explicit two-level modeling contract:

- Collection-level model: `docs/advent-calendar-model.md` — shared editorial content and metadata, plus the 24-door/page/issue index and concept crosswalk status.
- Page-level model: one dedicated `docs/advent-calendar-pilots/day-NN-model.md` per story, with separate Content and Meta sections and a link to its day-specific issue.
- Canonical manifest: `data/calendars/advent-2026.yml` remains the source of truth for door identity, title, question, issue, page IDs, editorial status and destinations.
- Canonical concept registry: `data/concepts.yml` remains the source of truth for concept IDs, definitions and typed relations.
- Existing consolidated source dossiers remain source-synthesis records; they are not substitutes for individual page models.

Days 01–03 are the first individual-model pilots: `docs/advent-calendar-pilots/day-01-model.md`, `day-02-model.md` and `day-03-model.md`. Their FR/EN page metadata comments link to both the individual model and the collection model. The conceptual sections for Days 01–03 have been extracted from the old three-day synthesis document while its source reconstructions and page–source comparisons are preserved.

The proposed collection index has explicit resource-to-concept links for only a subset of doors. A missing explicit link is **not** evidence that a concept is absent. Complete the crosswalk by reviewing each individual story and the canonical registry; do not infer IDs from titles or create duplicate concepts. Days 01–03 now have individual models; Days 04–24 need an existence audit before any new model is created.

The ownership/documentation work does not change any story's scientific, visual, accessibility or learner-validation status.

## Current operational snapshot — 2026-11-30

The calendar remains **in production, but not collection-validated or learner-validated**. Do not infer acceptance from public availability, merged content PRs or green CI.

### Changes since 2026-11-28

- [PR #1822](https://github.com/JM-Brun/llm-lab/pull/1822) merged the corrected first-five handoff. Its 2026-11-28 status remains the baseline for the first-five page owners and the collection-level gate.
- [PR #1823](https://github.com/JM-Brun/llm-lab/pull/1823) merged the immutable GPT-2 tokenizer revision and printed `transformers` version in the bilingual Practice probe. Day 03's tokenizer reproducibility placeholder is therefore resolved; do not repeat this edit.
- [PR #1824](https://github.com/JM-Brun/llm-lab/pull/1824) is open for the separate `language-representation` Practice bridge. It is not calendar-specific and must not be counted as a Day 03 calendar completion.
- [PR #1826](https://github.com/JM-Brun/llm-lab/pull/1826) moves the Day 06 Fourier-feature transfer question and worked answer from the bilingual story drafts into the existing bilingual sinusoidal positional-encoding Practice companion. The active manifest now records both `practice_page` destinations. No new exercise page or workflow is introduced. CI, Quarto/browser and secret-scanning checks are pending on the current head.
- Day 06 remains `in-progress` in the editorial manifest and `planned` in the page front matter. The story is not added to the public render list; the public Practice page does not link back to an unpublished story.

### PR #1826 validation and scientific review update — 2026-11-30

The initial CI attempt failed the two bilingual generated-map freshness tests because the Practice page's map-facing `summary`, `scope` and `purpose` had been changed without regenerating the map. Those metadata values were restored.

A subsequent run on PR head `e2d4df05fdfff0d18916c4bb78577700dbc78e91` completed with **843 passed, 2 failed, 1 skipped**. The remaining failures are again the two generated-map freshness tests. This time the generator's expected payload includes the new Day 06 Practice section heading and the related-page projection. The earlier conclusion that map regeneration was unnecessary was incorrect. Regenerate the bilingual map artifacts with the repository's canonical command (`uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/build_learning_map.py`); do not hand-edit generated files. Then rerun the full CI suite.

The same head has a successful Quarto site workflow and successful secret scanning. The full CI workflow is failed due to the two map freshness assertions; it is not green. GitHub currently reports `mergeable: true` but `mergeable_state: unstable`; the required CI suite is not green, so do not merge.

The Day 06 scientific review also records:
- the numerical one-cycle/eight-cycle comparison is consistent with the stated zero-phase sine functions;
- the generic Fourier-feature mapping is distinguished from the original Transformer's fixed sinusoidal encoding;
- the story explicitly notes learned absolute embeddings, relative score biases and RoPE as alternatives, and links to the canonical overview;
- Rahaman et al.'s frequency-dependent learning-speed result is described as a learning bias, not a representational impossibility; Tancik et al.'s result is bounded to coordinate-based MLPs and low-dimensional function-learning tasks.

The successful Quarto run's browser artifact ([run 46384804945](https://github.com/JM-Brun/llm-lab/actions/runs/46384804945)) was also inspected manually. It contains only the existing FR/EN Practice companion pages, not the unpublished story. At desktop (1440 px) and mobile (390 px), all four cases returned HTTP 200, showed all 19 MathJax expressions rendered, and had no horizontal overflow. The Day 06 heading is present in the page TOC, its anchor is keyboard-focusable, and the native solution disclosure is keyboard-operable. However, the EN mobile breadcrumb crowds/overlaps the page title. The desktop keyboard audit also records MathJax 4 TypeErrors in `addSpeech`/`tabKey` when focusing math (8 EN, 4 FR); keyboard traversal stops after 11 of 75 expected focusable elements. Axe reports zero violations but one incomplete check. Treat these as unresolved responsive/accessibility anomalies, not as a pass. A baseline comparison is needed before attributing the MathJax errors to this change.

On the latest inspected head (`e8b7c98d818fb121114e93a62b66870181274737`), CI again completed with **843 passed, 2 failed, 1 skipped**. The only failures remain the FR/EN generated-map freshness assertions: the expected payload contains the new Day 06 Practice section heading and the related-page link. Quarto site/browser and secret scanning passed. The canonical generator command is documented above; generated artifacts must be produced by `site/tools/build_learning_map.py`, not edited manually.

The new Quarto browser artifact ([run 46392931134](https://github.com/JM-Brun/llm-lab/actions/runs/46392931134)) confirms HTTP 200 in all four FR/EN desktop/mobile Practice cases, all 20 MathJax expressions rendered, and no horizontal overflow. Replacing decimal `0.2` with exact `1/5` did not resolve the keyboard problem: traversal still reaches only 11 of 76 expected focusable elements in both desktop languages; FR reports 8 MathJax page errors, EN reports none. Axe has zero violations and one incomplete check. Treat keyboard/screen-reader accessibility as unresolved.

The same screenshots do not reproduce the previously suspected EN mobile breadcrumb/title collision: the breadcrumb wraps in its own region. Speculative CSS PR #1832 was closed without merge. The artifact does not render the unpublished Day 06 story pages.

A further source review against the canonical sinusoidal-encoding deep dive identified a units distinction worth making explicit. The generic Fourier-feature expression uses $2\\pi b_j x$ with $b_j$ in cycles per coordinate unit, whereas the original Transformer's formula uses angular frequency $\\omega_i=10000^{-2i/d_{\\text{model}}}$ in radians per position. The FR/EN drafts now state the conversion $b_i=\\omega_i/(2\\pi)$ when $x=p$ is the integer position index. This is a scientific-precision improvement, not a change to the story's scope.

Still not completed: rendered inspection of the story (it remains unpublished), keyboard/screen-reader review, manual mobile/desktop inspection, and non-specialist comprehension evidence. No manifest publication-state change is justified.

### Current execution order

1. Check all required validations for PR #1826. Do not merge on source checks alone.
2. Continue Day 06's scientific review and the checks in #1671: exact scope of Fourier features vs the original Transformer sinusoidal encoding, frequency/phase example, claims and sources, then rendered FR/EN, accessibility and novice evidence before publication.
3. Preserve the first-five gate in #1664 and page-level issues #1653, #1666–#1669. In particular, manual responsive/accessibility review and actual novice observations remain outstanding; do not generalize one reader's evidence.
4. Continue the 24-day canonical crosswalk in #1513 only after consuming page-owner decisions. Keep generation, observed-target scoring/evaluation and training distinct; Q/K/V remains inside Transformer blocks.

The Practice destination change in #1826 closes only a content-placement/navigation subtask. It does not accept Day 06, close #1671, change the public calendar count, or make the collection release-ready.

---

## Current operational snapshot — 2026-11-28

The calendar remains **implemented but not collection-validated or learner-validated**. Published pages and green CI are not acceptance evidence.

### Changes since 2026-11-27

- [PR #1815](https://github.com/JM-Brun/llm-lab/pull/1815) merged. Day 02's bilingual manifest question now distinguishes observed-token surprisal from predictive uncertainty. All required checks, including Quarto/browser, passed. This is metadata-only; #1666 remains open.
- The first-five FR/EN source comparison is documented in a new comment on [#1664](https://github.com/JM-Brun/llm-lab/issues/1664). It is explicitly source-level, not a rendered or learner review.
- [PR #1816](https://github.com/JM-Brun/llm-lab/pull/1816) is merged. The canonical Day 04 FR/EN pages now include the XOR visual and four-case worked calculation. All required checks, including Quarto/browser, passed.
- [PR #1817](https://github.com/JM-Brun/llm-lab/pull/1817) is merged. It brings the controlled *bank* contrast to the opening of the canonical Day 05 FR/EN pages and adds a conceptual diagram. All required checks, including Quarto/browser, passed.
- [PR #1831](https://github.com/JM-Brun/llm-lab/pull/1831) is merged (squash commit `5a2815bf8115f486cbbe7772408e9acf6c483115`). The Day 05 *bank* example now holds the continuation fixed (`collapsed`) and varies only the left context. FR/EN CI, Quarto/browser and secret scanning passed; browser artifacts show no overflow, no page errors, zero Axe violations and complete desktop keyboard focus traversal.
- [PR #1819](https://github.com/JM-Brun/llm-lab/pull/1819) is merged (squash commit `a75b1a0f9ba4bf48ddf2c884f54cded4a1432db2`). Day 03 now points to the existing published bilingual `exercises-text-data` collection through `practice_page` and exposes its tokenizer-inspection anchor in a dedicated Practice section; no new exercise page was created. CI, Quarto site and secret scanning all passed.
- Days 04–05 reuse their canonical Deepen pages. No duplicate calendar pages, concepts, computational nodes, prerequisite edges or per-concept workflows were introduced.

### Updated first-five state

| Day | Current decision | Remaining evidence |
|---|---|---|
| 01 — Zipf | Strong source-level story; not accepted | FR 217/125 and EN 196/127 counts, top ranks and hapax counts reproduced from the two language-specific sample passages; obtain non-specialist read in #1653 |
| 02 — Surprisal | Quantitative core and manifest wording aligned; not accepted | Scientific/rendered/novice review in #1666 |
| 03 — Tokenizer | Narrative and cost boundaries implemented; reuse audit open | Mobile/browser, anchors, rights, reproducibility and novice review in #1667 |
| 04 — Geometry | XOR visual and worked calculation merged via #1816 | Mobile/accessibility, sources and novice review in #1668 |
| 05 — Contextualization | Story-led opening, conceptual diagram and fixed-continuation minimal pair merged via #1817 and #1831 | Independent novice review and remaining manual acceptance evidence in #1669 |

Days 01–03 remain complementary statistical perspectives, **not prerequisites**: marginal lexical frequency, conditional surprisal and tokenizer segmentation answer different questions. Days 04–05 need distinct concrete contrasts but must not duplicate canonical explanations.

### Next execution order

1. Manually inspect the merged Day 03–05 FR/EN pages at desktop/mobile widths, including figures, equations, Practice links and accessibility.
2. Obtain novice evidence for Days 01–05 through the individual page issues; keep observations and accept/revise decisions page-specific, and do not generalize one reader's evidence.
4. Complete #1664's shared editorial gate after the individual owners record their results.
5. Continue the 24-day canonical crosswalk in #1513, preserving the distinct uses of the conditional distribution (generation, observed-target scoring/evaluation, training) and keeping Q/K/V inside Transformer blocks.

The manifest's `page_status` values remain editorial workflow states, not proof of learner acceptance. Do not mark the first five doors accepted or the collection release-ready from source review or CI alone.

---

## Current operational snapshot — 2026-11-27 (supersedes earlier status paragraphs)

The 24-story calendar remains **implemented but not collection-validated or learner-validated**. Do not infer acceptance from merged implementation PRs, a published page, or green CI.

### Confirmed changes since the previous snapshot

- [PR #1695](https://github.com/JM-Brun/llm-lab/pull/1695) is merged: the first three stories were redistributed around the 15-minute editorial target. The Day 01 Zipf deep dive, Day 02 quantitative surprisal narrative, and Day 03 tokenizer trade-off narrative now have their intended ownership boundaries; exercises and guided experiments remain in Practice.
- [PR #1703](https://github.com/JM-Brun/llm-lab/pull/1703) is merged: Day 01's title/description and LLM caveats were aligned with its actual scope, all 24 bilingual door titles match the canonical manifest, and Practice ownership is explicit on the landing pages.
- [PR #1709](https://github.com/JM-Brun/llm-lab/pull/1709) is merged: the tokenizer story now distinguishes prompt/KV-cache cost, output-projection cost, and downstream quality; its numerical ratios are explicitly scoped to the constructed example.
- [PR #1663](https://github.com/JM-Brun/llm-lab/pull/1663) is merged: the text → position → contextualized-representation cluster and its synthesis sheets were refined. This is a prerequisite/context change for Day 05, not evidence that Day 05's reuse audit or learner review is complete.
- [PR #1691](https://github.com/JM-Brun/llm-lab/pull/1691) and the Day 01/03 editorial corrections #1692/#1693 are merged. The first-three-days pedagogical model exists; it does not replace the current rendered-page and learner checks.
- The 24 manifest entries have individual tracking issues (#1653 and #1666–#1689). Their ownership is deliberate: collection coherence stays here; page-level scientific and editorial changes stay with the day issues.

### Current page-level acceptance state

- **Day 01 — Zipf:** public FR/EN reading version; not accepted. The non-specialist timed read-through, comprehension evidence, and explicit accept/revise decision are still missing. #1653 also tracks source-by-source provenance follow-up and a decision on whether Heaps/hapax or lexical-diversity measures add value to the existing deep dive.
- **Day 02 — surprisal:** story implemented, but not accepted. Verify the final calculations and distinctions (observed surprisal vs predictive entropy; bits/nats; conditional vs marginal probability; sequence sum vs average), then perform the rendered and novice review in #1666.
- **Day 03 — tokenizer:** the narrative and cost boundaries are implemented, but the reuse/acceptance audit remains open. #1667 still requires current FR/EN desktop/mobile inspection, anchor/link and rights checks, reproducibility of the multilingual comparison protocol, and an independent novice reading focused on why shorter tokenization is not by itself better.
- **Days 04–05:** both remain reuse-audit, not accepted. #1668 must test whether the canonical linearity/embedding page supports the XOR-led story without overclaiming probing or feature use. #1669 must test the same-token/different-context contrast against the revised contextualized-representation page, distinguishing contextual change from complete disambiguation and probing from causal evidence.
- **Day 06:** the bilingual source draft/template/dossier exist, but the manifest remains in-progress; it is not an accepted or published story. The current issue #1671 still requires a complete bilingual draft, worked frequency/phase example, explicit distinction from learned/relative/RoPE methods, and scientific/render/learner validation.
- **Days 07–08:** reuse audits remain open. Day 07 must preserve the limits of the Q/K/V retrieval analogy; Day 08 must audit the variance derivation's assumptions rather than generalize from a Gaussian simulation.
- **Days 09–24:** each has an individual P2 issue and an explicit reuse/create decision. A manifest value create is a proposal, not proof that a page exists or is validated. Do not mass-create these pages. In particular, Day 09 (#1674) and Day 21 (#1686) are candidates for the deliberately varied content pilots, but require distinct-scope/source decisions and controlled examples before implementation.

### Execution order for the next session

1. Finish the **first-five cross-day quality review** in #1664 using the ten shared criteria, with a per-story pass / revise / not-applicable record and exact page evidence. Do not duplicate page-level edits already owned by #1653 and #1666–#1669.
2. Close the highest-value page-level evidence gaps in chronological order: Day 01 non-specialist read; Day 02 final scientific/render review; Day 03 reproducibility and mobile/novice review; then the explicit reuse decisions for Days 04–05.
3. Continue the varied scientific pilots only after the relevant page owner has established a distinct learner outcome and source basis. Day 03 is part of the existing tokenizer story; Day 09 and Day 21 remain candidates, not approved parallel production tracks.
4. Complete the collection crosswalk against canonical concepts and computational nodes. Preserve the three distinct uses of the conditional distribution (generation, observed-target scoring/evaluation, training); Q/K/V remains inside Transformer blocks. Do not infer prerequisites from calendar order.
5. Inspect the published archive/navigation, FR/EN responsive output, keyboard/screen-reader behavior, reduced motion, colour contrast, figure alternatives, source provenance and evergreen access. Record automated checks, manual rendered review, scientific review and learner evidence separately.

### Release gate

The collection cannot be called learner-validated or release-ready until (a) all 24 manifest references resolve to the intended canonical resources or an explicitly approved new story, (b) the first-five shared editorial bar and varied pilots have evidence, (c) the scientific crosswalk and boundaries are checked, (d) rendered accessibility/navigation is reviewed, and (e) actual novice observations are recorded for the stories claimed as learner-tested. One reader's evidence must not be generalized to all 24 stories.


> **Mise à jour de migration — 24 novembre 2026.** La PR [#1574](https://github.com/JM-Brun/llm-lab/pull/1574) est fusionnée et le rendu complet ainsi que le déploiement GitHub Pages post-fusion ont réussi. Les pages principales FR/EN pointent maintenant vers le calendrier scientifique. La PR de nettoyage remplace les huit anciennes pages du prototype par des redirections vers la nouvelle collection, retire leurs mini-leçons du graphe pédagogique et supprime le CSS spécifique devenu inutilisé. Les histoires indépendantes `advent-calendar-story-day-01` et `day-06` sont conservées. Cette mise à jour supersède les consignes de transition antérieures qui demandaient d'attendre le déploiement.

**Last updated:** 2026-11-26  
**Status:** PRs #1593 (Day 01 public reading release), #1594 (Zipf practice pages), #1596 (Day 02 preview) and #1695 (15-minute redistribution of the first three stories) are merged. Day 01 is public as a reading version, but its editorial acceptance remains pending a real non-specialist read-through. Day 02 remains a public preview, not an accepted story. PR #1703 is the current follow-up for Day 01 wording and bilingual calendar consistency. Production order is chronological; reader navigation remains non-linear.  
**Parent decision:** PR [#1551](https://github.com/JM-Brun/llm-lab/pull/1551) — merged into `main`.

This document is an operational handoff for future sessions. It records what is complete, what remains, the order of work, and the conditions for considering the calendar ready. The editorial rationale and approved 24-story slate remain in [advent-calendar-editorial-redesign.md](../../advent-calendar-editorial-redesign.md); this file should not duplicate that specification.

## Current snapshot — 2026-11-26

- **Day 01:** published in FR/EN for reading; the post-redistribution story targets about 15 minutes. The corpus counts and worked rank–frequency example remain intact. Its non-specialist review, observed reading time, comprehension record and explicit accept/revise decision are still missing.
- **Day 02:** the surprisal story is accessible as a preview. Its scientific and pedagogical acceptance remains pending; do not present the preview as a finished calendar story.
- **Day 03:** the tokenizer story has been redistributed around the vocabulary-size / sequence-length / cost trade-off. Its reuse audit and acceptance remain separate work.
- **PR #1695:** merged the first-three-story redistribution, the two companion deep dives, Practice ownership and related bilingual metadata/navigation updates.
- **PR #1703:** follow-up wording and collection-consistency pass. It aligns Day 01 metadata and LLM implications, clarifies that guided practice lives on dedicated pages, and synchronizes all 24 bilingual door titles with the canonical manifest. Its CI and rendered-page audit must pass before merge.

**Next actions:** validate PR #1703; then obtain a real non-specialist Day 01 read-through and record time, comprehension evidence and confusion points. Revise and retest only where observations warrant it. Do not treat source review, author self-review or CI as a substitute for learner validation.



## 2026-11-26 — first-three-story duration and redistribution pass

The editorial contract now targets **about 15 minutes per story**, with 10–20 minutes accepted only when the subject justifies the deviation. A story below 10 minutes triggers a structural diagnosis, not an automatic instruction to add words: determine whether the topic is too narrow or weak for an independent story, or whether the treatment omits reasoning steps, worked examples, explanatory visuals, or a meaningful conclusion. Restructure and deepen where the topic has real potential; combine closely related ideas only when they form one coherent investigation. Replace or fold in a topic that cannot sustain a substantive story. Any sub-10-minute exception requires explicit editorial justification. For stories above 20 minutes, redistribute secondary material. Keep exercises on dedicated practice pages and prefer redistribution to deletion, preserving citations, figures, anchors, and navigation.

A follow-up implementation is being prepared in the [PR #1695](https://github.com/JM-Brun/llm-lab/pull/1695). It redistributes the first three stories in FR/EN:

- **Day 01 — Zipf:** the main story is approximately 2,600 words in French (about 15 minutes including figures/tables). Detailed Zipf–Mandelbrot material, cross-linguistic data, history, and extended applications move to zipf-law-deep-dive.qmd; exercises remain in the existing Zipf exercise page.
- **Day 02 — Surprisal:** adds a context-sensitive worked example, the logits → softmax → probability → surprisal chain, sequence sum/average distinctions, an explicit entropy calculation, and guided experiments. The existing information-theory experiment remains the practical companion.
- **Day 03 — Tokenizer:** keeps the core vocabulary/sequence/cost decision in the story and adds a worked cost comparison. Research tables, multilingual metrics, and external resources move to tokenizer-multilingual-evaluation.qmd. Detailed WordPiece/Unigram mechanisms are integrated into the existing tokenization-strategies.qmd rather than duplicated.

The concept registry, computational graph, guided-route optional pages, page maps, calendar manifest, landing pages, and novice-review protocol have been updated to reflect the new ownership and 15-minute target.

**Validation status (2026-11-26):**
- The branch has been merged with the latest `main` history (#1696 and #1697); it is now up to date and GitHub reports the PR as mergeable.
- Python quality, page metadata, concept registry, and domain checks pass. The complete suite passed **834 tests, with 1 skipped and 1 warning** in [run #45817756001](https://github.com/JM-Brun/llm-lab/actions/runs/45817756001). The warning lists existing core lessons outside their 10–15 minute target; none of the three calendar stories is listed.
- The full Quarto render, interactive learning-map checks, computational-graph export, timeline parity, and local-link audit passed. The FR/EN browser audit reviewed 138 cases with no blocking failures in [run #45817755969](https://github.com/JM-Brun/llm-lab/actions/runs/45817755969). It nevertheless exposed one critical Axe `image-alt` issue on the surprisal distribution figure in both languages: Quarto had dropped the Markdown alt text from the rendered `img`. The source now sets `fig-alt` explicitly; the latest Quarto audit must confirm the rendered HTML has the alternative text.
- A scientific review of the tokenizer cost example identified a missing term: the output projection's training computation scales as `T × V × d`. The bilingual example now shows the factor `8/3` for the constructed A/B comparison and distinguishes tied parameter storage from the computation that remains necessary. The latest CI and Quarto runs must validate these final edits.
- The generated learning-map data now combines the revised bilingual page records with the latest 125 tokenization concepts and 147 typed relations from `main`; the two new calendar deep dives remain in the page map and navigation.
- No novice-reader timing or comprehension review has yet been performed. The advertised 15-minute durations remain editorial estimates, not observed measurements.
- [PR #1695](https://github.com/JM-Brun/llm-lab/pull/1695) remains open and mergeable. Do not merge until the latest CI and Quarto/browser runs pass and the novice review has an explicit acceptance decision.

The tracked generated fragments are committed. If a later source edit changes page-map metadata or section headings, regenerate the bilingual outputs with `uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/build_learning_map.py`.
## Historical state snapshot — 2026-11-24 (superseded by the current snapshot above)

### Completed

- [x] The editorial direction, anti-duplication rules, proposed 24-story slate, source standards, rendering requirements and per-day acceptance gates are documented.
- [x] The former curriculum-summary design and manifest are marked historical/superseded.
- [x] The bilingual scientific-calendar landing pages are the current calendar entry points.
- [x] PR [#1565](https://github.com/JM-Brun/llm-lab/pull/1565) merged Day 01's French and English drafts, source dossier, original SVG, novice-review protocol and supporting language-switch/browser-review changes into `main`.
- [x] Day 01's PR-only Quarto preview and FR/EN desktop/mobile browser review passed (run [#45219428295](https://github.com/JM-Brun/llm-lab/actions/runs/45219428295)); at that stage, the pages were `status:planned` and excluded from the public render list.
- [x] PR [#1574](https://github.com/JM-Brun/llm-lab/pull/1574) corrected the bilingual homepage page maps to point to the scientific calendar.
- [x] PR [#1576](https://github.com/JM-Brun/llm-lab/pull/1576) retired the eight legacy prototype routes with redirects to the new calendar, retained no-JavaScript fallback links on old lesson routes, removed obsolete page-map entries and deleted the unused prototype CSS.
- [x] The cleanup PR's secret scan and Python quality/domain checks passed. Its test-suite and Quarto render checks were still running at the last status inspection; verify the completed results before treating the migration as fully validated.
- [x] The old Day 01–03 mini-lessons are no longer the calendar's content model. The new collection is intended to contain independent scientific stories, not a second curriculum sequence.

### Not completed

- [ ] No novice-reader review has been performed for Day 01.
- [ ] No observed reading time, comprehension record or final editorial acceptance has been recorded for Day 01.
- [x] PR #1593 prepares Day 01 for public reading; the release is not live until the PR is merged and deployed. Final editorial acceptance remains pending.
- [ ] Day 02 is not accepted for publication. A preview exists in stacked PR #1596; do not merge or publish it before the Day 01 acceptance gate.
- [ ] The story-oriented manifest and thematic-shelf redesign remain deferred until a small set of accepted stories establishes their actual metadata needs.
- [ ] The parked Day 06 draft remains unaccepted and must not cause the production sequence to skip ahead.

**Current blocker:** Day 01's public-reading release is prepared in PR #1593 but is not live until merge and deployment; editorial acceptance remains pending. A real non-specialist reader must complete [the review protocol](../../advent-calendar-pilots/day-01-novice-review.md). Record actual reading time, comprehension evidence and points of confusion; revise if needed and make an explicit accept/revise decision. Author self-review, source review and passing CI do not satisfy this gate. Keep the Day 02 preview in PR #1596 unmerged until this decision is recorded.

## 2. Execution order

Work in the following order. Do not start all 24 articles in parallel.

### Phase A — inventory and transition audit

- [x] Inspect the current Quarto project configuration, navigation, calendar landing page, day-page sources, and existing styles.
- [x] Identify the exact source and rendered paths: the landing page exists in FR/EN; only days 01–03 have dedicated rendered pages in each language; days 04–24 are cards linking to canonical lesson/exercise pages, not calendar story pages.
- [x] Inspect the PR-only rendered pages in French and English, including formulas, spacing, responsive layout and navigation. Desktop/mobile screenshots and accessibility review are recorded in the Day 01 source dossier; this was a preview-only render, not publication.
- [x] Classify existing content: days 01–03 are the old prototype mini-lessons; days 04–24 are canonical curriculum pointers; the old manifest is superseded historical input; canonical lessons remain in the main curriculum.
- [x] Decide the transition label: the old landing page is explicitly marked as an archived prototype in PR #1560. Preserve its content until the replacement experience is accepted.
- [x] Record the native Quarto article pattern in the reusable story template draft in PR #1560. Day 01 provides the first bilingual rendering validation of the article pattern.

**Deliverable:** source inventory, migration boundary and Day 01 rendering review completed; no mass rewrite or new story manifest.
### Phase B — article template and rendering proof

- [x] Implement a reusable story template using native Quarto/Markdown and standard MathJax delimiters in docs/templates/advent-story-template.qmd.
- [x] Keep the new article pages on the site's standard typography and layout; use clear headings, a worked example, a figure with alternative text, sources, a challenge/solution and optional further reading.
- [x] Avoid custom nested HTML/CSS wrappers and bespoke layout systems.
- [x] Validate the source structure with representative content containing equations, lists, a figure, a table and a solution disclosure.
- [x] Rendered Day 01 in French and English; inspected desktop (1440 px) and mobile (390 px), including formulas, figure, caption, links and overflow.
- [x] Captured browser-review screenshots; fixed the missing figure alt text and added page-aware bilingual language switching.

**Deliverable:** the source template and a bilingual Day 01 rendering proof exist. The PR-only preview passed; novice acceptance remains a separate gate.

### Phase C — Chronological story production (current: Day 01)

The production sequence is Day 01, Day 02, Day 03, and so on. The previously drafted Day 06 story is retained as an unaccepted draft; it is not the active production target and must not cause work to skip ahead.

For each day:
- [x] Confirm the day's distinct editorial question and boundary against the main curriculum.
- [x] Prepare a source dossier and claim-to-source ledger before finalizing the story.
- [x] Draft French and English versions with equivalent reasoning, examples, equations and caveats.
- [x] Include a worked example, one limitation or counterexample, and a short challenge with a worked solution.
- [x] Check mathematical derivations and numerical values independently.
- [x] Render both language versions in Quarto and inspect desktop/mobile output.
- [x] Verify figure provenance, alt text, captions, internal/external links and keyboard accessibility.
- [ ] Obtain a novice read-through and record observed reading time and points of confusion.
- [x] Record defects and fixes in the handoff document.
- [ ] Do not start the next numbered day until the current day passes its acceptance gates.

**Current Day 01:** Zipf's rank-frequency relation and lexical frequency imbalance. PR #1565 merged the FR/EN drafts, source dossier, original SVG, novice-review protocol and bilingual language mapping into `main`. PR #1593 changes both story pages to `status:published`, adds them to the public render list and links them from the calendar landing pages. The release is not live until PR #1593 is merged and deployed. Fresh CI, Quarto and browser checks on the current PR head are required; novice review and editorial acceptance remain pending.

### Phase D — Next days after acceptance

After Day 01 is accepted, continue with Day 02, then Day 03, following the approved story slate. Do not jump to the former non-adjacent pilots (Days 17 and 23) as a production shortcut. Reuse their proposed angles only when their calendar days are reached and the source review supports them.

### Phase E — collection architecture and landing page

- [ ] Only after a small chronological set of stories has passed acceptance and its metadata needs are understood, design a new story manifest. It should describe story metadata, language variants, themes, sources, and optional canonical links.
- [ ] Do not create a parallel concept ontology, prerequisite graph, or second guided curriculum.
- [ ] Rework the calendar landing page as a collection of thematic shelves. The shelves are browsing groupings, not a sequence or prerequisite structure.
- [ ] Make independence explicit: any day can be read first; previous/next links are browsing aids only.
- [ ] Keep the calendar distinct from the main LLM Lab learning path and from the dedicated exercise area.
- [ ] Decide migration/reuse for old pages only after the inventory; preserve useful sources and unique content, but do not carry duplicate summaries forward automatically.
- [ ] Verify that FR/EN switching and all day links work.

### Phase F — controlled expansion and release

- [ ] Expand in small batches, not all 24 at once.
- [ ] For every story, require a source dossier, mathematical/scientific review, distinct editorial angle, worked example, challenge with solution, FR/EN parity, and rendered visual QA.
- [ ] Re-check the collection's balance across mathematics, statistics, information theory, numerical methods, optimization, and LLM systems.
- [ ] Treat the 24-title slate as a proposal: replace weak or duplicative topics rather than forcing them into the calendar.
- [ ] Publish only entries that have passed the acceptance criteria.
- [ ] Keep a short release checklist and record unresolved issues explicitly.

## 3. Cross-cutting quality gates

A story is not ready merely because it renders or the CI passes.

| Dimension | Required evidence |
|---|---|
| Independence | Understandable without prerequisite days or canonical lessons |
| Editorial distinctness | Answers a different question from the corresponding main-path lesson |
| Scientific quality | Equations, assumptions, terminology, and claims checked |
| Sources | Primary/authoritative references for central claims; provenance/licence notes for reused visuals |
| Pedagogy | Narrative hook, one central question, worked example, limitation/counterexample, challenge and solution |
| Timing | Approximately 15 minutes, checked with a reader rather than estimated from word count alone |
| Language parity | FR and EN carry the same ideas, equations, caveats, and examples |
| Rendering | Actual Quarto output inspected on desktop and mobile |
| Accessibility | Semantic structure, keyboard operation, visible focus, contrast, alt text, no horizontal overflow |
| Navigation | Links resolve; previous/next are not presented as prerequisites |

For empirical topics (for example double descent and scaling laws), explicitly distinguish mathematical results, observations on particular datasets/models, hypotheses, and open questions.

## 4. Explicitly deferred

Do not do these before the relevant decision gate:

- Rewrite all 24 pages in one batch.
- Create a new manifest or generator before the first chronological stories establish the necessary metadata.
- Build custom interactive widgets or bespoke diagrams for every article.
- Add prerequisite edges between days.
- Change the main LLM Lab curriculum to accommodate the calendar.
- Delete the old prototype pages before their content has been inventoried and the replacement experience is ready.
- Treat the proposed titles as immutable.

## 5. Suggested next session

Continue with **Day 01 only**:

1. Obtain a novice read-through of the French or English story; record actual reading time and points of confusion.
2. Ask the reader to explain the rank-frequency relation and solve the challenge without assistance.
3. Review whether the LLM-training implication is clear and appropriately qualified.
4. Revise from that feedback and obtain explicit editorial acceptance.
5. Draft Day 02 only after Day 01 is accepted.

The Quarto preview, source metadata, bilingual mapping, links, MathJax, desktop/mobile layout and desktop Axe checks have already passed. Do not repeat those checks unless the relevant source changes.

## 6. Session completion log

Append a dated entry here at the end of each substantial work session:

- **Date:**
- **Branch / PR:**
- **Files changed:**
- **Work completed:**
- **Validation performed and results:**
- **Open defects / decisions:**
- **Exact next action:**

This log should record outcomes, not merely activity.

## 7. Session completion log

- **Date:** 2026-11-23
- **Branch / PR:** calendar/day06-independent-story-pilot — PR #1560
- **Files changed:** bilingual calendar landing pages, Quarto render list, bilingual Day 06 story drafts, language-switch mapping, reusable story template, Day 06 source dossier, original frequency-scale SVG, editorial redesign and this handoff.
- **Work completed:** verified the old 24-card prototype structure; marked it as an archive; drafted a distinct Day 06 story focused on Fourier features and spectral bias rather than repeating the canonical positional-encoding derivation.
- **Validation performed and results:** source paths and bilingual canonical lesson content inspected; primary references checked. No Quarto render of the Day 06 draft, browser screenshot, numerical-table verification or novice review has yet been performed. The first CI run also exposed the explicit language-switch mapping requirement for planned source pages; the bilingual mapping entry is now included.
- **Open defects / decisions:** PR checks and visual rendering; verify the page metadata and the PR-only published preview status; run FR/EN desktop/mobile and accessibility review; verify the numerical table and SVG in the rendered pages; obtain novice feedback.
- **Exact next action:** inspect the PR render and metadata checks, revise the Day 06 draft, then decide whether to proceed with Days 17 and 23. Do not create the story manifest yet.

## 8. Session completion log

- **Date:** 2026-11-23
- **Branch / PR:** `calendar/day06-spectral-bias-revision` — PR #1562 merged; follow-up math-render correction in PR #1563
- **Files changed:** French and English Day 06 drafts; Day 06 source dossier; this handoff.
- **Work completed:** strengthened the distinction between expressivity and learning dynamics; added a qualified account of spectral bias grounded in Rahaman et al. (2019); clarified the frequency-bandwidth trade-off from Tancik et al. (2020); replaced the recall-style challenge with a two-frequency transfer example; defined frequency units and the ReLU scope; repaired FR math delimiters and dossier display equations; aligned the source dossier with the revised claims.
- **Validation performed and results:** primary-source abstracts and paper descriptions checked; numerical examples and the linear-readout argument checked analytically; QMD math delimiters and dossier display blocks inspected at source level. No Quarto render, screenshot review, accessibility audit or novice review was performed in this session.
- **Open defects / decisions:** the draft still needs word-count/timing validation with readers, rendered FR/EN desktop/mobile review, SVG verification, and scientific/editorial acceptance. It remains `status:planned` and outside the render list.
- **Exact next action:** run the repository's Quarto and metadata checks on the revision branch; if they pass, inspect rendered FR/EN previews at desktop and mobile widths before deciding whether to publish Pilot A. Do not start Pilots B and C until this gate passes.
 
## 9. Chronological production decision — Day 01

- **Date:** 2026-11-23
- **Branch:** `calendar/day01-zipfs-law`
- **Files added:** French and English Day 01 story drafts; Day 01 source dossier; original synthetic rank-frequency SVG.
- **Editorial subject:** “Why does the word ‘the’ appear everywhere?” / “Pourquoi le mot « de » revient-il si souvent ?”
- **Angle:** Zipf's rank-frequency regularity, long-tailed lexical frequencies, the limits of power-law claims, and a carefully qualified implication for language-model training data.
- **Anti-duplication:** this is a statistical-linguistics story, not a tokenization lesson. It distinguishes lexical word types/tokens from tokenizer tokens and links to canonical pages only as optional further reading.
- **Validation performed:** arithmetic and source claims checked; canonical QMD paths, metadata, relative image path and bilingual page mapping verified. PR-only Quarto render and browser audit run #45219428295 passed: FR/EN pages returned HTTP 200 at desktop (1440 px) and mobile (390 px); MathJax rendered 2/2 expressions on each page; no console/page errors or horizontal overflow; the SVG loaded with its descriptive fig-alt; desktop Axe reported zero violations; local links and the full site render passed.
- **Defects found and fixed during review:** the first browser audit exposed missing figure alternative text (image-alt); added fig-alt. The test suite exposed a missing language-switch mapping; added the FR/EN slug mapping. Added generic browser cases for changed Quarto pages, limited to pages present in project.render.
- **Preview-only configuration:** the two pages were temporarily marked published and added to the PR render list to exercise metadata validation and browser review. They have now been restored to status:planned and removed from the render list; they are not part of the public build.
- **Status at the time of this entry:** technical review passed; novice read-through and editorial acceptance remained pending. PR #1565 was subsequently merged; this did not publish the story or waive its novice-review gate.
- **Production rule:** proceed chronologically by day number. Do not draft Day 02 until Day 01 has passed scientific, editorial, bilingual, rendered-layout, accessibility, and novice-review gates. Chronological production does not imply prerequisite reading; stories remain independently understandable.
- **Next action:** obtain novice feedback and accept Day 01 before beginning Day 02.

## 10. Session completion log

- **Date:** 2026-11-23
- **Branch / PR:** `calendar/day01-zipfs-law` — PR #1565
- **Files changed:** bilingual Day 01 stories (including bibliography formatting correction), source dossier, original SVG, novice-reader review protocol, bilingual language-switch mapping, generic browser-review support for newly rendered pages, editorial/handoff documentation.
- **Work completed:** corrected page-map domain and canonical relation IDs; disambiguated lexical occurrences from tokenizer tokens; corrected the 2017 source attribution to Sander Lestrade; added Pilgrim and Hills (2021) on residual estimator bias; constrained the synthetic figure to integer counts; added descriptive figure alt text and local FR/EN links; added the slug to the global language-switch mapping; made the browser audit cover newly added pages only when they are included in Quarto rendering; restored Day 01 to planned status and removed it from the render list after preview.
- **Validation performed and results:** PR-only Quarto render and browser audit run [#45219428295](https://github.com/JM-Brun/llm-lab/actions/runs/45219428295) passed. Both pages returned HTTP 200 at desktop (1440 px) and mobile (390 px); MathJax rendered 2/2 expressions per page; the SVG loaded with its language-specific fig-alt; no horizontal overflow, console errors or page errors; desktop Axe reported zero violations in both languages. Final CI run [#45221807466](https://github.com/JM-Brun/llm-lab/actions/runs/45221807466) passed (812 tests, 1 skipped); Python quality/domain checks passed. Final Quarto run [#45221806910](https://github.com/JM-Brun/llm-lab/actions/runs/45221806910) passed, including full-site rendering, learning-map controls, knowledge-graph export, history timeline parity, local-link checks and browser review. Secret scanning [#45221807289](https://github.com/JM-Brun/llm-lab/actions/runs/45221807289) passed.
- **Open defects / decisions:** the literal escaped newline before the Pilgrim and Hills bibliography entry in both language versions has been corrected; the latest PR preview is running. A novice read-through, actual reading-time observation and final editorial acceptance are still required.
- **Exact next action:** re-run the PR preview after the bibliography correction; then conduct the novice review using [day-01-novice-review.md](../../advent-calendar-pilots/day-01-novice-review.md), revise if needed, and accept Day 01 before beginning Day 02.


## 11. Session completion log — pedagogical refinement

- **Date:** 2026-11-23
- **Branch / PR:** `calendar/day01-zipfs-law` — PR #1565
- **Files changed:** French and English Day 01 stories; French and English original rank-frequency SVGs; source dossier; novice-reader protocol.
- **Work completed:** added a small fictional count table in each language to make the construction of rank explicit before introducing Zipf's approximation; clarified that rank is corpus- and convention-dependent; updated the novice protocol to test whether a reader can explain why a form has rank 1; localized the French figure itself rather than leaving English axis labels in the French article.
- **Scientific boundary:** the count table is explicitly a constructed illustration, not an empirical corpus and not a fitted Zipf distribution. The separate (f(r)=C/r^\alpha) example remains the idealized model used for the arithmetic and log-log derivation.
- **Validation:** source edits committed; fresh Quarto, CI and secret-scanning checks are required for this new head. The previous browser preview does not validate these changes.
- **Open work:** inspect the new FR/EN render, especially the SVG labels and formula rendering; obtain novice feedback; record actual reading time; decide editorial acceptance.
- **Exact next action:** validate the latest PR head and inspect the bilingual preview before requesting the novice read-through. Do not start Day 02.

## 12. Session completion log — landing-page migration follow-up

- **Date:** 2026-11-24
- **Branch / PR:** `calendar/fix-primary-page-graph` — PR #1574
- **Files changed:** French and English homepage page-map declarations; this handoff.
- **Work completed:** verified that PR #1572 is merged and that the new bilingual `scientific-calendar.qmd` landing pages and navigation entries are present on `main`. Found that both homepage page maps still listed the archived `advent-calendar` as a child alongside `scientific-calendar`; removed the archived calendar from those two child lists in PR #1574. Confirmed that the new Day 01 Zipf story is merged as source material but remains `status:planned` and excluded from the public Quarto render list.
- **Deployment check:** the public search result still exposes the old `/en/advent-calendar.html` page, while direct access to the new `/fr/scientific-calendar.html` and `/en/scientific-calendar.html` could not be verified in this check. Treat the Pages replacement as unconfirmed; do not delete the old landing/day pages or their CSS yet.
- **Cleanup dependency:** the story page `advent-calendar-story-day-01.qmd` uses the shared language-switch mapping and story source assets, but does not import the prototype's custom calendar CSS. The prototype CSS may be removed only after repository-wide reference checks and after all remaining prototype pages are retired.
- **Validation:** source-level page-map replacement checked before committing; PR #1574 requires CI, Quarto rendering and graph checks. No novice-reader test has been performed; the Day 01 protocol explicitly requires a real non-specialist reader and must not be marked complete by author self-review.
- **Open work:** merge #1574 after checks pass; verify the actual GitHub Pages deployment and both language URLs; confirm navigation and redirects; then remove the archived prototype pages/resources in a separate cleanup PR. Obtain novice feedback and record actual reading time before publishing Day 01 or drafting Day 02.
- **Exact next action:** inspect PR #1574 checks; once merged, verify Pages deployment and then prepare a bounded cleanup PR only if the new calendar is live in both languages.


## 13. Session completion log — replacement and retirement of the old prototype

- **Date:** 2026-11-24
- **Branch / PR:** `chore/archive-legacy-advent-calendar` — cleanup PR prepared after merge of #1574.
- **Files changed:** eight legacy Quarto routes (two former landing pages and six mini-lessons); legacy calendar CSS; this handoff document.
- **Work completed:** verified that the post-#1574 full-site render and GitHub Pages deployment both succeeded. Replaced the old landing pages and mini-lessons with lightweight redirects to the bilingual scientific-calendar landing pages, retaining the old rendered URLs. The old lesson routes keep a fallback link to the corresponding canonical learning resource. Their former page-map metadata is retired from the source graph. The independent scientific stories for Days 01 and 06 remain untouched.
- **Validation required:** CI/domain checks must confirm that retired page-map entries are excluded cleanly; Quarto must render the eight redirect routes and pass link/browser checks; CSS reference checks must confirm that the prototype stylesheet is no longer used.
- **Editorial status:** Day 01 remains a planned draft awaiting an actual novice-reader review and editorial acceptance. Do not publish it or begin Day 02 on the basis of this migration.
- **Exact next action:** review the cleanup PR checks; fix any stale generated-map or navigation references before merging.


## 14. Session completion log — calendar migration verification and handoff correction

- **Date:** 2026-11-24
- **Branch / PR:** `docs/calendar-handoff-refresh`; intended PR after review.
- **Files changed:** `docs/advent-calendar-next-steps.md`.
- **Work completed:** rechecked the merged state of Day 01 and the legacy-calendar retirement. Corrected the operational handoff, which still described #1565 as open and the old 24-card prototype as the current calendar. Recorded the real remaining gate: a non-specialist reader must complete the Day 01 protocol before the story is accepted or Day 02 is drafted.
- **Validation performed and results:** confirmed #1565 and #1576 are merged. On merge commit `0fb77b2`, secret scanning and Python quality/domain checks passed; test-suite and Quarto-render jobs were still in progress at the last inspection. No claim is made that those two jobs or a post-cleanup deployment have completed.
- **Open decisions:** obtain an actual novice review; record reading time, comprehension evidence, observed confusion and an explicit accept/revise decision. Day 01 remains planned and unpublished.
- **Exact next action:** conduct the Day 01 novice read-through, update the decision record and revise the story if observations warrant it. Only after acceptance should Day 02 be researched and drafted.


## 15. Session completion log — transfer of investigative craft from Knowledge Stories

- **Date:** 2026-11-24
- **Branch:** `docs/calendar-story-craft-transfer`
- **Reference examined:** [Knowledge Stories — 2026 Data Science & Machine Learning calendar](https://jm-brun.github.io/knowledge-stories/calendar/), including its landing page and the five published investigations.
- **Files changed:** `docs/templates/advent-story-template.qmd`; this handoff.
- **Work completed:** compared the Knowledge Stories calendar's editorial practice with the LLM Lab story contract. The useful transferable principle is not to copy its topics or impose its page structure, but to vary the investigative device to fit the question. Its published examples demonstrate several distinct forms: measurement-profile comparison, sampling and representativeness, counterexamples to summary statistics, covariance derivation, and probabilistic calculation. The reusable LLM Lab template now makes this variation explicit and adds a clearer narrative arc, a specific limitation, a transfer-oriented challenge, an explained solution, and stronger distinctions between synthetic examples, empirical observations and theoretical claims.
- **Boundary preserved:** LLM Lab keeps its approved 24-story slate, anti-duplication rule, thematic shelves and chronological production order. The Knowledge Stories calendar remains an editorial reference, not a source of replacement topics or a prerequisite sequence. No landing-page redesign, new manifest, concept ontology or calendar dependency graph was introduced.
- **Validation performed:** inspected the source calendar's editorial framing and five published day pages; compared them with the current LLM Lab editorial redesign, reusable template, Day 01 bilingual draft and novice-review protocol. This is a documentation/template change only; no article content or public rendering configuration changed.
- **Open gate:** Day 01 remains `status:planned`. A real non-specialist reader must complete the existing protocol, with observed reading time and comprehension evidence, before Day 01 can be accepted or Day 02 can begin. This transfer does not waive or simulate that review.
- **Exact next action:** obtain the Day 01 novice read-through; revise and re-test only where observations justify it. After explicit acceptance, prepare Day 02 using the revised, deliberately non-rigid story template.


## 16. Session completion log — Day 01 public reading release

- **Date:** 2026-11-24
- **Branch / PR:** `calendar/day01-public-release-v3` — PR #1593 (prepared from current `main`).
- **Files changed:** bilingual scientific-calendar landing pages; bilingual Day 01 story pages; Quarto render/resource configuration; regenerated French and English learning-map data; this handoff.
- **Work completed:** exposed the French and English Day 01 stories as public reading versions, linked them from both calendar landing pages, and explicitly distinguished publication for reading from final editorial acceptance. The story remains open to feedback; no novice review is claimed.
- **Integration correction:** the first PR branch became one commit behind `main` after #1586 merged. Rebased the work onto current `main` rather than carrying stale generated artifacts forward. The learning-map generator assigns display ranks by traversing route/hierarchy reachability; the new story is not part of that route, so its record is appended after the existing published pages (rank 144). Existing page ranks are preserved. This is a display-order property, not a curricular dependency.
- **Validation state:** PR #1593 is now merged; the bilingual reading release is on `main`. The remaining editorial acceptance gate is tracked by PR #1862 and issue #1653. Its current checks and results are recorded in the Day 01 Zipf revision log below.
- **Open gate:** the public reading release does not imply editorial acceptance. Obtain an actual non-specialist read-through and record reading time, comprehension evidence, observed confusion and an explicit accept/revise decision. Do not begin Day 02 before that editorial gate.
- **Exact next action:** complete the current PR #1862 checks, inspect the rendered bilingual pages on desktop and mobile, then run the Day 01 novice-review protocol before beginning Day 02.


## 17. Session completion log — Day 01 Zipf revision handoff

- **Date:** 2026-11-30
- **Branch / PR:** `editorial/day-01-units-zipf-context`, PR #1862; latest head `5e729648e16739d916887c556e14c450df258b3c` (handoff-only update after content validation on `cd09ab8215e8450be228b7add0080a8ba081b67e`).
- **Files changed:** bilingual Day 01 stories; new alpha-comparison SVG; bilingual generated-map data; individual Content/Meta model; source dossier; novice-review protocol; this handoff; issue #1653.
- **Work completed:** clarified the four lexical/tokenizer counting units with examples of one-to-one and non-bijective mappings; added synthetic alpha curves and references to empirical corpus/length comparisons; explained corpus-size effects, language-dependent estimates, Heaps/TTR and the conditional Zipf–Heaps relation with its counterexample; developed the marginal-frequency versus model-conditional bridge; updated Content/Meta, source traceability, novice prompts and generated map headings.
- **Validation state:** on content head `cd09ab8`, Python quality/domain checks passed; the test suite passed (845 passed, 1 skipped, 1 warning); secret scanning passed; full Quarto rendering, learning-map controls, knowledge-graph export, timeline parity and local-link checks passed. The Playwright bilingual-page and concept-navigation audit also passed: all checked page responses returned HTTP 200, no horizontal overflow was detected, MathJax reported zero unrendered expressions, Axe reported zero violations, and the report contained no failures. The latest `5e729648` commit changes only this handoff document; no page content changed after those checks.
- **Open gate:** no real novice review or editorial acceptance decision has been recorded. Desktop/mobile visual inspection remains outstanding even if the automated browser job passes.
- **Exact next action:** inspect the Playwright screenshots/report; perform manual desktop/mobile editorial review; then run the novice protocol and record an explicit accept/revise decision. Do not mark Day 01 accepted or start Day 02 before that decision.


## Day 01 Zipf — post-merge handoff update — 2026-11-30

- **PR #1862:** merged at 2026-11-30 15:57 UTC; merge commit `2dd141943f8240acea63f19f1a2998f67eaa6d56`. The branch-synchronization and merge gates are closed.
- **Integrated scope:** four lexical/tokenizer counting units and non-bijective mappings; alpha comparison; corpus-size and language-specific estimation caveats; Heaps/TTR distinction and conditional Zipf–Heaps relation; marginal frequency vs conditional next-token probability and multi-token chain rule; bilingual story, learning-map headings, Content/Meta model, source dossier and novice prompts.
- **Checks recorded in the merged PR description:** 845 passed, 1 skipped, 1 warning; Python quality/domain checks passed; secret scanning passed; full Quarto render and learning-map/graph/timeline/local-link checks passed; Playwright bilingual-page/navigation audit passed (HTTP 200, no horizontal overflow, no unrendered MathJax, zero Axe violations, no reported failures). The PR description notes that the final handoff-only commit did not change page content after the validated content head.
- **Deployment verification:** not confirmed in this session. Direct retrieval of the public FR/EN URLs failed in the web cache, which is not evidence that the site is unavailable. Recheck the published pages through a browser or Pages deployment status.
- **Editorial status:** still **not accepted**. No actual novice read-through, recorded observations, or explicit accept/revise decision is present in `day-01-novice-review.md`. Manual inspection of the deployed pages is also still required.
- **Next actions:** (1) inspect the actual deployed FR/EN pages on desktop and mobile; (2) recruit a non-specialist reader and complete questions 1–10 without coaching; (3) record reading time, misunderstandings, changes and explicit decision; (4) update issue #1653 and collection issue #1513 only when their respective evidence warrants it. Do not start Day 02 before the Day 01 editorial decision.


### Day 01 novice protocol refinement — 2026-11-30

The novice-review protocol now requires one independent non-specialist read-through in **each language** before accepting both FR and EN versions. Reading time is measured separately from the post-reading interview, so the advertised ~15-minute duration is not inflated by diagnostic questions. One reader per language is only a formative usability signal, not a statistically representative evaluation. This change refines the evidence protocol; it does not claim that either read-through has occurred.


## Day 01 — visual-review follow-up — 2026-11-30

- Inspected the archived Playwright screenshots from PR #1862 for the FR and EN story pages at desktop (1440 px) and mobile (390 px), light theme. This is preview evidence, not a check of the currently deployed production URLs.
- Found one concrete bilingual defect: the shared alpha-comparison SVG had an English title, axis labels and explanatory footer on the French page.
- Prepared a focused correction in `editorial/day01-localize-zipf-figure-fr`: a French-localized SVG with French accessible title/description, axes, ticks and footer; the English page keeps the existing English asset.
- No novice read-through has been performed. The decision record remains blank; Day 01 is not editorially accepted.
- Remaining after this correction: run the existing PR checks; inspect the updated figure in both language previews; verify the latest Pages deployment and production URLs; complete the remaining visual review of tables, MathJax, callouts, Practice/Deepen links and navigation; obtain one independent novice read-through per language; record an explicit accept/revise decision.
- Do not begin Day 02 before the bilingual novice gate and explicit decision are complete.
