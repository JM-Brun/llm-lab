# Day 01 source dossier — Zipf's law and lexical frequency

**Status:** bilingual public-reading version; focused empirical/LLM revision is documented in [the 2026-11-26 follow-up audit](../audits/day-01-empirical-llm-bridge-2026-11-26.md). Novice review and explicit editorial acceptance remain pending  
**Date:** 2026-11-23  
**Languages:** French and English  
**Story question:** FR — Pourquoi le mot « je » revient-il si souvent dans ce texte ? EN — Why does the word “I” appear so often in this text?

## Editorial angle

The story starts from an original first-person text written for this demonstration. It asks why « je » / “I” appears frequently, then uses the resulting lexical counts to introduce the inequality of word frequencies and the rank-frequency relation commonly called Zipf's law. Its value for LLM readers is statistical: language corpora are highly imbalanced, and frequency affects the number of observed learning opportunities.

This is not a tokenization tutorial and does not claim to explain the causal origin of Zipf's law.

## Primary and authoritative sources

### Piantadosi (2014)

Steven T. Piantadosi, “Zipf’s word frequency law in natural language: A critical review and future directions,” *Psychonomic Bulletin & Review* 21, 1112–1130 (2014). DOI: https://doi.org/10.3758/S13423-014-0585-6

Supports:
- the approximate rank-frequency relation \(f(r) \propto 1/r^\alpha\), with \(\alpha\) often near 1;
- the existence of a few very frequent words and many rare words;
- the fact that actual word-frequency distributions are more complex than one simple law;
- a statistical visualization pitfall: rank and frequency estimated on the same sample have correlated errors;
- the recommendation to examine frequency and rank using independent data splits when testing the relation.

Editorial constraints:
- say “approximately”, “often” and “in the corpora/settings studied”;
- do not say the distribution is exactly Zipfian or that a power law is the uniquely correct model;
- do not infer a causal explanation from the observed curve.

### Lestrade (2017), “Unzipping Zipf's law”

https://doi.org/10.1371/journal.pone.0181987

Supports:
- a proposed model in which syntactic class sizes and semantic specificity/reusability interact to produce a near-Zipfian distribution.

Editorial constraints:
- identify this as Sander Lestrade's proposal, not as a consensus explanation;
- retain the paper's explicit caveat that the origins of Zipf's law remain elusive.

### Pilgrim and Hills (2021), “Bias in Zipf's law estimators”

https://doi.org/10.1038/s41598-021-96214-w

Supports:
- common maximum-likelihood estimators can be biased for rank-frequency data because empirical ranks are not known a priori;
- splitting a corpus can reduce the correlated-error problem discussed by Piantadosi (2014), but does not eliminate all rank-estimation errors;
- estimation remains difficult for natural language because a simple power-law sampling model does not capture the full data-generating process.

Editorial constraints:
- do not imply that corpus splitting completely solves Zipf exponent estimation;
- keep the story's claim narrow: later work documents residual bias, especially in the rare-word tail.

### Zipf (1949), *Human Behavior and the Principle of Least Effort*

https://archive.org/details/humanbehaviorpri00zipf

Historical source for Zipf's popularization and broader framing. The draft does not attribute a modern exact statistical test or a universal causal mechanism to Zipf.

## Supplementary research and claims — 2026-11-30

### Font-Clos, Boleda and Corral (2013)

*A scaling law beyond Zipf's law and its relation to Heaps' law*, New Journal of Physics 15, 093033. DOI: https://doi.org/10.1088/1367-2630/15/9/093033

Supports:
- the distinction between text length, absolute word frequencies and vocabulary size;
- a scaling analysis in which the frequency-distribution shape is stable with text length for each analyzed book after rescaling;
- the warning that an apparent power-law exponent can vary with sample length when the observed distribution is curved or contains more than one regime;
- the relationship between the frequency distribution and vocabulary growth, with Heaps' law as one possible approximation under additional assumptions.

Editorial constraints:
- do not claim that every corpus has the same scaling function or a universal exponent;
- describe the stability result as applying to the analyzed long novels and their counting conventions;
- distinguish the Heaps exponent from the Zipf–Mandelbrot offset parameter, even though the literature reuses the symbol beta.

### Tria, Loreto and Servedio (2018)

*Zipf’s, Heaps’ and Taylor’s Laws are Determined by the Expansion into the Adjacent Possible*. Entropy 20(10), 752. DOI: https://doi.org/10.3390/e20100752

Supports:
- an explicit derivation of the Zipf–Heaps exponent relation under random sampling from a strict Zipf distribution;
- the asymptotic cases for the Heaps exponent under that model;
- the warning that the relation depends on the sampling assumption, that finite-size effects matter, and that empirical distributions are not pure power laws over their full range.

Editorial constraints:
- present the relation as conditional on the random-sampling model, not as a universal identity;
- do not apply the formula directly to the Zipf–Mandelbrot estimates in the multilingual table;
- distinguish the asymptotic tail from the full empirical distribution.

### Font-Clos and Corral (2015)

*Log-log Convexity of Type-Token Growth in Zipf's Systems*. Physical Review Letters 114, 238701. DOI: https://doi.org/10.1103/PhysRevLett.114.238701

Supports:
- a critical qualification to the often-assumed derivation of Heaps' law from Zipf's law;
- the result that a carefully defined Zipfian random system can produce convex type-growth curves on log-log axes rather than a single Heaps power law;
- the observation that real books show similar type-growth behavior to the random systems studied.

Editorial constraints:
- present beta_H = 1/alpha only as a result under explicit random-sampling and asymptotic assumptions;
- do not present a universal one-to-one mapping between Zipf and Heaps exponents;
- mention finite-size effects and the definition of the sampling process.

### Koplenig (2018)

*Using the parameters of the Zipf–Mandelbrot law to measure diachronic lexical, syntactical and stylistic changes — a large-scale corpus analysis*. DOI: https://doi.org/10.1515/cllt-2014-0049

Supports:
- a comparison of six language datasets and diachronic variation in Zipf and Zipf–Mandelbrot parameters;
- an empirical comparison of British English (BNC) and German (DeReKo) distributions in Figure 1, using one-million-word samples (one million lexical occurrences) for each;
- associations between Zipf–Mandelbrot parameters, vocabulary size and stylistic indicators, with important cross-linguistic differences.

Editorial constraints:
- do not interpret alpha as an intrinsic, immutable constant of a language;
- distinguish the Zipf–Mandelbrot exponent from the simple Zipf exponent when comparing estimates;
- do not equate correlation with vocabulary size and a causal or universal relationship.

### Concepts and quantities to keep separate

- Zipf: frequency of a type as a function of its rank, f(r).
- Heaps: number of distinct types as a function of the number of occurrences, V(N).
- Marginal frequency: corpus-wide aggregation across contexts.
- Conditional probability: probability of the next model token given the preceding token sequence.
- Tokenizer token type: vocabulary ID; token occurrence: a position in a tokenized sequence.

The page uses beta_H for the Heaps exponent to avoid confusing it with beta, the offset parameter in the Zipf–Mandelbrot formula. The type-token ratio (TTR) is explicitly defined with *token* in its corpus-linguistic sense (a lexical occurrence), not as a tokenizer token.

## Claim-to-source ledger

| Draft claim | Source / basis | Qualification |
|---|---|---|
| A few words are very frequent and many are rare | Piantadosi 2014 | Corpus-dependent; no universal fixed ranking |
| \(f(r) \approx C/r^\alpha\), often with \(\alpha\) near 1 | Piantadosi 2014; Zipf 1949 | Approximation, not exact identity |
| Log-log transformation yields slope \(-\alpha\) | Algebraic derivation | Exact for the stated power-law model |
| Rank/frequency estimates from the same sample can create correlated errors | Piantadosi 2014 | State as a methodological warning, not a claim that all Zipf plots are false |
| Independent corpus splits reduce correlated errors but do not remove every estimation bias | Piantadosi 2014; Pilgrim and Hills 2021 | Avoid presenting splitting as a complete solution; note residual uncertainty in rare-word ranks |
| Multiple syntactic/semantic factors may contribute | Lestrade 2017 | Proposed explanation, not settled consensus |
| Rare forms have fewer observed training examples in a fixed corpus | Direct consequence of lower count | Do not claim that frequency alone determines model performance |
| Lexical type, lexical occurrence, tokenizer token type and token occurrence are four different counting units | Corpus-linguistic type/token distinction plus tokenizer vocabulary and sequence positions | Counts can coincide numerically under one-token-per-occurrence encoding, but need not |
| The rescaled frequency-distribution shape can remain stable as text length grows within a source | Font-Clos, Boleda and Corral 2013, analyzed long novels | Applies to their samples and scaling analysis; not a universal language exponent |
| Zipf–Mandelbrot parameters differ across language corpora and can associate with vocabulary and style measures | Koplenig 2018 | Associations are corpus- and language-dependent, not causal or intrinsic language constants |
| Child-directed speech corpora show Zipf–Mandelbrot alpha estimates from 1.30 to 1.57 across five languages | Lavi-Rotbain and Arnon 2023, study 1 | Specific genre, corpus sizes and model; not directly interchangeable with simple Zipf alpha |
| Marginal frequency is an average over context-conditioned probabilities | Law of total probability | Context variable is written as h to avoid collision with the Zipf scale constant C |
| A multi-token word sequence has a probability given by successive next-token conditionals | Chain rule of probability | The model predicts tokenizer tokens, not lexical words as indivisible units |
| Vocabulary growth and type-token ratio depend on sample length | Heaps scaling; Font-Clos et al. 2013 | Heaps exponent is distinct from the Zipf and Zipf–Mandelbrot parameters |
| Under independent random sampling from a strict Zipf distribution, a Zipf–Heaps exponent relation can be derived | Font-Clos et al. 2013; Zipf/Heaps derivations | In the infinite-system limit and under stated assumptions; not a universal identity |
| A carefully defined Zipf system can produce convex type-growth curves rather than a single Heaps power law | Font-Clos and Corral 2015 | Counterexample to treating the Zipf–Heaps exponent relation as universal; finite-size and sampling definitions matter |

## Numerical example verification

The exercise page's rank-construction example is deliberately a separate, fictional count table (de: 12, et: 7, chat: 4, chien: 3, luciole: 1 in French; the: 12, and: 7, cat: 4, dog: 3, firefly: 1 in English). It teaches that rank is obtained by sorting observed counts; it is not presented as an empirical corpus or as a fitted Zipf distribution.


For the deliberately synthetic model \(f(r)=C/r\) with \(C=1000\):

- rank 1: 1000
- rank 2: 500
- rank 5: 200
- rank 10: 100
- rank 100: 10
- rank 1000: 1

For the challenge with \(C=12000\):

- rank 4: 3000
- rank 20: 600

All values are mathematical consequences of the toy model, not corpus measurements.

## Scope and non-claims

- The first-person pronouns « je » and “I” are hooks arising from the deliberately first-person demonstration text. Their high frequency is a property of this text's viewpoint, not a universal claim about either language.
- The draft distinguishes lexical types, lexical occurrences, tokenizer token types and tokenizer token occurrences. It shows when counts can coincide numerically (one token per lexical occurrence) and when they diverge (one lexical occurrence split into several tokens), while marking hypothetical segmentations as illustrative only.
- The story does not claim that Zipf's law is exact, universal, or a complete causal explanation.
- The draft does not infer a model's tokenization strategy or rare-word capability from a lexical rank-frequency curve.
- The synthetic plot is illustrative, not fitted to a corpus.

## Visual provenance

The file `site/images/advent-zipf-alpha-comparison.svg` is an original vector diagram generated for this story. It compares three synthetic Zipf curves (`α = 0.7`, `1.0`, `1.3`) normalized to the same value at rank 1. No external image is reused. The Quarto figure caption and its fig-alt screen-reader description are authored separately. The empirical comparison figures are not copied: the page links to Figure 1 in Koplenig (2018) for cross-corpus comparison and Figure 2 in Font-Clos et al. (2013) for the effect of text length within a source.

## Validation completed and remaining review

- [x] Canonical lesson paths and page-map relation IDs verified in both languages.
- [x] Controlled domain and bilingual metadata validated by the repository checks.
- [x] Both QMD pages rendered by Quarto; the two displayed mathematical expressions rendered through MathJax in each language.
- [x] Original SVG loaded in FR/EN; fig-alt is present and describes the plotted relation independently of the visible caption.
- [x] Desktop (1440 px) and mobile (390 px) browser review passed with no horizontal overflow, console errors or page errors.
- [x] Desktop Axe checks reported zero violations for both language versions.
- [x] Full repository CI, full-site Quarto build, learning-map/graph/timeline checks, local links and secret scanning passed on the restored planned state.
- [x] Relative image path, local links and page-aware language-switch links verified.
- [ ] Obtain a novice read-through and record actual reading time using [the Day 01 review protocol](day-01-novice-review.md).
- [ ] Review with a novice whether the LLM-training implication and challenge are clear and appropriately qualified.
- [ ] Record explicit editorial acceptance before drafting Day 02.

**Post-preview source correction:** a literal escaped newline before the Pilgrim and Hills (2021) bibliography item was found in both QMD files during a final source review. It has been replaced by a real Markdown line break. Re-run the PR preview after this correction before closing technical review.


## Editorial archive — hidden Easter-egg provenance (repository only)

This section records the cultural reference that originally motivated the exercise. **It is repository metadata, not lesson content. Do not copy it into either published language page, page metadata, navigation, search snippets, or public-facing captions.** The published French demonstration uses the complete text supplied by the project maintainer. The public page intentionally contains no character, film, transcript, or source attribution; the source trail is retained only in this repository dossier.

### Reference and source trail

- Character: Otis, the scribe in *Astérix et Obélix : Mission Cléopâtre* (2002), portrayed by Édouard Baer.
- Recognizable opening line used during the initial editorial exploration: « Vous savez, moi je ne crois pas qu'il y ait de bonne ou de mauvaise situation. » This short identification cue is retained here only to document the source of the easter egg; do not publish it as part of the teaching text.
- Source URL supplied by the project maintainer for the current text: [IMDb — Astérix & Obélix: Mission Cléopâtre, Otis quotes](https://www.imdb.com/fr/title/tt0250223/characters/nm0046347/#quotes). The page could not be independently fetched during this revision (HTTP 403); the public lesson therefore reproduces the text as supplied by the maintainer, without asserting independent transcript verification.
- Earlier exploratory transcript: [Happy Scribe — Le scribe, Astérix : Mission Cléopâtre](https://podcasts.happyscribe.com/happy-scribe-s-favorites/le-scribe-asterix-mission-cleopatre). It is an automated transcript, not a certified verbatim transcript of the film audio.
- Context, duration and history of the scene: [Le Parisien, 4 July 2023 — Ressortie d’« Astérix et Obélix : Mission Cléopâtre » : le monologue d’Otis encore plus interminable](https://www.leparisien.fr/culture-loisirs/cinema/ressortie-d-asterix-et-obelix-mission-cleopatre-le-monologue-dotis-encore-plus-interminable-04-07-2023-NA6P2W7M2JE6RA5WYVXEND4B4Q.php).
- The theatrical cut is approximately 54 seconds; a longer alternative version of approximately 1 minute 20 seconds was reported around the restored re-release. These durations refer to different edits and should not be conflated.

### Treatment decision

The full text supplied by the project maintainer is used in the French public lesson as an unattributed Easter egg. The public page contains no source name or link. This dossier retains the source URL for internal provenance only; it is not intended for publication. The old corpus statistics (216 lexical occurrences and 125 orthographic types) described the earlier automated transcript under its former segmentation rules; they are historical and superseded. Under the current stated orthographic convention, the supplied French text contains 217 lexical occurrences and 125 distinct types. The English page remains an independently written demonstration corpus (196 occurrences / 127 types); it is not a translation of the French monologue.


### Current published demonstration corpus — reproducibility record

The French public page uses the complete user-supplied first-person text as an unattributed Easter egg; the English page retains its independently written demonstration text. The complete texts are maintained in their corresponding QMD files; this dossier does not duplicate them. Reproduce the counts by lowercasing, removing punctuation as a counted unit, preserving accented letters, retaining internal apostrophes as part of an orthographic unit, splitting on hyphens, and applying no lemmatization. The tokenizer used for this editorial count is equivalent to the Unicode pattern `[^\\W_]+(?:['’][^\\W_]+)*`.

- French: **217 lexical occurrences**, **125 distinct orthographic types**. The leading frequency groups are: `je` (13), `de` (9), `la` (7), `à` and `le` (6 each), then `et`, `goût`, `moi`, `ne`, `pas`, `que`, `qui` and `vie` (4 each). There are 86 singleton types and 20 types occurring twice.
- English: **196 lexical occurrences**, **127 distinct orthographic types**. The leading forms are: `I` (13), `a` (9), `the` (7), `that` (6), `and` (5), `my` and `what` (4 each).

These counts are exact for the current page texts and stated orthographic convention. They are pedagogical corpus counts, not observations from a naturally occurring language corpus and not a basis for fitting a Zipf exponent.


## Revision log — PR #1639

- The public French lesson contains the complete user-supplied monologue as an unattributed Easter egg; no source name, character, film, or source link appears on the page. Provenance is confined to this dossier.
- The French question remains focused on the frequency of « je ». Counts are computed from the complete quoted text, excluding the question and surrounding explanatory prose: FR: 217 occurrences, 125 types, 86 singleton types and 20 types occurring twice. EN remains independent: 196 occurrences, 127 types, 98 singleton types and 16 types occurring twice.
- The complete frequency tables now list every form occurring twice; rank intervals make ties explicit.
- The generated FR/EN learning-map artifacts have been synchronized with the new titles, summaries and section headings.
- The technical build and CI for the final revision are being checked in PR #1639. The novice-reader review and editorial acceptance gate remain separate and are not satisfied by CI.

### CI diagnosis and repair — 2026-11-25

The first CI rerun after the map-fragment syntax repair reported **831 passed, 1 failed, 1 skipped**. The only failure was `tests/knowledge/test_map_artifacts_freshness.py::test_tracked_interactive_map_matches_renderer[en]`: the English generated data fragment still contained the previous Day 01 title (with the French pronoun “je”) in its resource index. The French artifact matched the renderer. Python quality/domain checks, the Quarto site build and secret scanning all passed on that revision.

The stale English resource title has now been synchronized in `site/includes/generated-map-data-en.qmd`. This is a generated artifact: the authoritative validation remains the freshness test against `site/tools/build_learning_map.py`, not a visual inspection or a hand-maintained copy. If the test reports another mismatch, regenerate both language artifacts with:

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt --python 3.12 python site/tools/build_learning_map.py
```

The new commit still requires a complete CI rerun; no claim of a green final CI is made until that run completes.

### Remaining work before acceptance

- [ ] Confirm all CI jobs pass on the latest PR head, especially the bilingual generated-map freshness test.
- [ ] Inspect the rendered FR and EN pages at desktop and mobile widths; verify the question, full replacement text, frequency tables, tie intervals, links and exercise entry point.
- [ ] Perform a novice-reader review: can a reader identify the counted text, reproduce the normalization, distinguish lexical occurrences/types from tokenizer tokens, and understand why this tiny text does not establish Zipf’s law?
- [ ] Check that no cultural-source identifiers or source links leak into rendered pages, metadata, navigation, search summaries or generated map labels; keep provenance confined to this dossier.
- [ ] Record explicit editorial acceptance (or concrete revisions) before treating Day 01 as closed and moving to Day 02.


## Editorial revision — 2026-11-30: counting units, corpus growth and LLM conditioning

The main FR/EN stories now make the distinction explicit between lexical type, lexical occurrence, tokenizer token type (vocabulary ID) and tokenizer token occurrence (sequence position). The worked examples reuse the local corpus counts: French « je » (13 occurrences, one lexical type) and « aujourd'hui » (3 occurrences, one type); English “I” (13 occurrences, one type) and “everything” (one occurrence, one type). Token splits are clearly labelled hypothetical; no specific tokenizer output is claimed.

The single synthetic Zipf curve has been replaced by an original comparison of alpha values 0.7, 1.0 and 1.3 at a common rank-1 normalization. For real data, the story links to Koplenig (2018), Figure 1, comparing one-million-word samples (one million lexical occurrences) from BNC and DeReKo; the external figure itself is not copied.

The text now answers the corpus-growth question conditionally: if a fixed Zipf-generating distribution is assumed, the theoretical exponent remains fixed while the count scale changes; empirical estimates can nevertheless vary as rare types, curvature, rank range and corpus composition change. Font-Clos et al. (2013) is cited for scaling stability within the analyzed books, not for a universal exponent.

Heaps' law is introduced as a different question about vocabulary growth. Its exponent is written as beta_H to distinguish it from beta, the Zipf–Mandelbrot offset. The page also explains that marginal frequency aggregates contexts, whereas an autoregressive model predicts the next tokenizer token conditionally; a multi-token word sequence follows the chain rule. The context set is denoted by script H in the marginalization formula to avoid reusing C, the Zipf scale constant.

**Validation status for this revision:** see the dated execution record below. Do not treat checks from earlier heads as validation of the current revision.

### Remaining work and validation handoff — 2026-11-30, 16:21 CET

**Current code state**

- Branch: `editorial/day-01-units-zipf-context`.
- PR: [#1862](https://github.com/JM-Brun/llm-lab/pull/1862), open, not merged; GitHub currently reports it as mergeable.
- Head observed for this status check: `e834330c403622f17fe32519b27ff5b5a1077495`.
- The PR contains the FR/EN story revisions, the individual Content/Meta model, source dossier and novice-review protocol updates, plus synchronized generated learning-map headings.
- Public deployment and editorial acceptance are separate gates. The PR being mergeable does not mean the story has passed the novice review or is accepted.

**Latest checks on that head**

| Check | Run | Observed state |
|---|---:|---|
| Secret scanning | 3748 | Passed |
| Python quality and domain checks | CI run 8772 | In progress at last inspection |
| Test suite | CI run 8772 | In progress at last inspection |
| Quarto site and browser audit | run 8037 | In progress at last inspection |

The two opt-in repository-scale jobs were skipped, as expected; they are not required for this editorial change. Do not report the latest CI or Quarto run as green until all required jobs complete successfully. If the branch advances, repeat this status check against the new head.

**Branch synchronization finding (checked after the status above):** comparison with current `main` reports the PR branch as **diverged**, 77 commits ahead and 6 behind. The six commits on `main` touch three other documentation files (`docs/extraction-locator-inventory.md`, `docs/source-reviews/tokenization-embeddings-source-collection.md`, and `docs/source-syntheses/scaled-dot-product-attention-learning-page-pilot-2026-11.md`); the comparison shows no path overlap with the nine files in this PR. This reduces the apparent conflict risk but does not replace a real synchronization. **Before merge, bring the branch up to date with `main` and recheck the complete diff and required checks.** GitHub currently reports the PR as not mergeable, so do not treat it as merge-ready.

Latest check observation for the then-current PR head `2d9c9fabd0dd201e9dbfb0d5243e5b80ef0d3094`: secret scanning passed; Python quality/domain checks passed; the test suite was still running; Quarto full-site render/browser audit was still running. These results belong to that head only. The synchronization and this documentation update will require a fresh validation run.

**Remaining work, in execution order**

1. **Finish automated validation.** Confirm all required jobs for the current PR head: test suite, Python quality/domain checks, Quarto build, browser audit and secret scanning. Diagnose failures against the actual logs; do not infer that a failure is harmless merely because it concerns generated material.
2. **Inspect the rendered bilingual pages.** Review the actual FR and EN output at desktop and mobile widths. Check section order, table overflow, rank ties, chart axes/legend/normalization, SVG accessibility text, MathJax rendering (especially the marginalization formula and conditional next-token formula), callout styling, and the Practice/Deepen links.
3. **Verify the counting examples.** Re-run or independently reproduce the orthographic counts using the documented tokenization convention. Confirm the examples for « je », « aujourd'hui », “I” and “everything”, including the mapping from lexical occurrences to the hypothetical tokenizer splits. Make clear that the French and English passages are independent toy corpora, not a controlled language comparison.
4. **Verify empirical-source interpretation.** Recheck the cited passages and figures in Font-Clos et al. (2013), Koplenig (2018), and Lavi-Rotbain & Arnon (2023). Confirm sample units, figure numbers, model family (Zipf vs Zipf–Mandelbrot), fitted rank range and the stated 1.30–1.57 range. Preserve the distinction between an observed corpus-specific estimate and an intrinsic language constant. The external figures are linked, not reproduced.
5. **Check the mathematical explanation.** Ensure the fixed-distribution statement is conditional on the assumed model; distinguish the theoretical exponent from a finite-sample estimate; do not imply that increasing corpus size alone forces an empirical estimate to converge if the corpus mixture or fitting range changes. Check the Heaps notation and avoid confusing its exponent with the Zipf–Mandelbrot offset.
6. **Check the LLM bridge.** Confirm that marginal frequency is presented as an aggregation over contexts, that the context variable does not collide with the Zipf scale constant, and that the autoregressive model predicts the next tokenizer token conditioned on the prefix. For a word split into multiple tokens, verify the chain-rule explanation and avoid presenting the lexical word as a single model event.
7. **Run the novice protocol for real.** Recruit a non-specialist reader; do not provide expected answers in advance. Record reading time, rereads, unfamiliar terms, actual answers to questions 1–10, observed misconceptions and concrete revisions. The six-dimension score remains a 12-point diagnostic; questions 8–10 are additional prompts and must not silently be counted in that score.
8. **Record an explicit decision.** Complete section 6 of `day-01-novice-review.md` with evidence and choose “accepted” or “revise and retest”. CI success is not a substitute for this editorial gate.
9. **Close the ownership record.** Update issue #1653 and the Content/Meta model only when the corresponding work is actually complete. After PR merge, confirm the deployed FR/EN pages and update the calendar-level issue #1513 if the shared calendar status or index needs to change.

**Do not begin Day 02 or mark Day 01 editorially accepted until steps 2–8 are complete.** The current state is a technically reviewed draft under PR, not a completed novice-validated story.


### Editorial clarification — four counting units and mapping cardinality

A final pass over the bilingual pages found that the heading said “three levels” although the section actually distinguishes four units. The heading and both generated learning-map fragments now say **four counting units**. More importantly, the worked-example table now separates token *types* (vocabulary IDs) from token *occurrences* (sequence positions):

- French « je »: one lexical type, 13 lexical occurrences; under the explicitly hypothetical one-ID encoding, one token type and 13 token occurrences.
- French « aujourd'hui »: one lexical type, 3 lexical occurrences; under the hypothetical three-ID split, three token types and 9 token occurrences.
- English “I”: one lexical type, 13 lexical occurrences; under the one-ID illustration, one token type and 13 token occurrences.
- English “everything”: one lexical type, one lexical occurrence; under the hypothetical two-ID split, two token types and two token occurrences.

The explanatory text now states both directions at the type level: one lexical type may map to several token IDs, while one token ID (for example a shared subword) may occur in several lexical types. At the occurrence level, one lexical occurrence may generate one or several token positions. These examples remain illustrative, not claims about the output of a named tokenizer. The individual Content model now records the non-bijective mapping explicitly.



### Primary-source verification — multilingual alpha range

The primary article by Lavi-Rotbain and Arnon (2023) reports Study 1 estimates for more than the five languages selected for the deep-dive comparison table. Its Table 1 includes additional languages (for example Polish at $\\alpha=1.16$), so the 1.30–1.57 interval must **not** be presented as the full range in the study. The Day 01 FR/EN wording now explicitly scopes this interval to the five languages shown in the deep-dive table and says it is a subset, not the article-wide range. This preserves the intended illustration without overstating the evidence.

Primary source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9987348/ (Study 1, Table 1). The same paper notes a mean $\\alpha=1.38$, SD 0.13 and range 1.16–1.57 across the languages in its broader comparison; these are estimates for child-directed speech corpora and the authors' Zipfian fitting protocol, not intrinsic constants of languages.

## Post-merge status — 2026-11-30

PR [#1862](https://github.com/JM-Brun/llm-lab/pull/1862) was merged at 15:57 UTC in commit `2dd141943f8240acea63f19f1a2998f67eaa6d56`. The revised FR/EN content, four-unit counting model, generated-map heading updates, source research and novice-review prompts are integrated. The merge closes the branch synchronization and code-integration work.

The merged PR description records successful validation: 845 tests passed, 1 skipped, 1 warning; Python quality/domain checks and secret scanning passed; full Quarto rendering, map/graph/timeline/local-link checks and the Playwright bilingual-page audit passed. The browser audit reported HTTP 200 for checked pages, no horizontal overflow, no unrendered MathJax expressions, zero Axe violations and no reported failures. The last handoff-only commit changed documentation rather than page content.

This does **not** close the pedagogical acceptance gate. The novice-review decision section remains blank, and no real non-specialist read-through is recorded. Manual inspection of the deployed pages is also still required. Public availability and successful CI are not substitutes for learner evidence.

The direct public URL fetch attempted on 2026-11-30 returned a web-cache miss for both languages; this does not establish a deployment failure. Verify through the live site/browser or the GitHub Pages deployment status before recording deployment confirmation.


### Inspection visuelle des captures bilingues — 2026-11-30

Les captures de l'audit navigateur du PR #1862 ont été récupérées depuis l'artefact `site-browser-review-40d4c41bc1e8ad3966c61a2143e49bd6be88644f` (rendu du 30 novembre, 15:53 UTC) : FR et EN, desktop 1440 px et mobile 390 px, thème clair. Cette inspection porte sur le rendu de prévisualisation du PR, pas sur les URL de production actuellement déployées.

**Constat concret :** la figure de comparaison des exposants utilisait le même SVG anglais dans les deux pages. Dans la page française, le titre, les deux axes et la note sous le graphique restaient donc en anglais, malgré une légende française. C'est un défaut de localisation visible dans la capture FR desktop et mobile.

**Correction préparée dans la branche `editorial/day01-localize-zipf-figure-fr` :**
- ajout de `site/images/advent-zipf-alpha-comparison-fr.svg` avec titre, description accessible, axes, graduations et note en français ;
- mise à jour de la page FR pour référencer cette figure localisée ;
- conservation de la figure existante pour la page EN, sans duplication inutile de son contenu.

Les captures montrent également que la figure est intégrée dans la colonne de contenu et que les pages conservent leur structure à 390 px ; l'audit automatisé précédent ne signalait aucun débordement horizontal. Cette inspection ponctuelle ne remplace pas la vérification des pages de production après déploiement. Après fusion du correctif, refaire le contrôle ciblé de la figure dans les deux langues, puis poursuivre la revue des tableaux, formules, liens Practice/Deepen et navigation.

La lecture novice FR/EN n'a toujours pas été réalisée ; aucune décision d'acceptation éditoriale n'est enregistrée.


### Current placement after the Day 01 editorial reduction — 2026-12-03

- `advent-zipf-alpha-comparison.svg` and its French-localized counterpart remain in the Day 01 story. They are original synthetic curves comparing `α = 0.7, 1.0, 1.3` under a common rank-1 normalization.
- `advent-zipf-multilingual-models.svg` and its French counterpart are now displayed in `zipf-law-deep-dive`, under the multilingual-observations section. They reconstruct five-language curves from the parameters reported by Lavi-Rotbain and Arnon (2023); they are not raw frequency observations, a universal ranking of languages, or a refit on one shared corpus. No external figure is copied.
- The detailed five-language table, reconstructed curves, the 100,000-occurrence reference, the sample-size comparison and the stability discussion now live together in the deep dive. The Day 01 story retains a short empirical caveat and a direct link.
- The Day 01 demonstration passages contain 217 French and 196 English lexical occurrences. Relative to the 100,000-occurrence reference, those are approximately 461× and 510× smaller, respectively. These ratios communicate scale only; 100,000 is not a universal minimum sample threshold.

This is a placement change, not a change to the source interpretation or to the published parameter values.
