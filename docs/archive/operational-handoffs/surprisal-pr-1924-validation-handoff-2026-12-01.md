# PR #1924 — validation handoff and remaining work

> **Lifecycle — consumed handoff (2026-12-02):** [PR #1924](https://github.com/JM-Brun/llm-lab/pull/1924) merged on 2026-12-01 (merge commit `3d6b48087174dec2c3976668545a2e4424f6d5a0`). On that merge commit, the CI, Secret scanning and Publish Quarto site workflows all completed successfully. The handoff is therefore archived as a record of the repair/validation sequence, not a live merge checklist.
>
> The tokenizer qualification remains intentionally conservative in the published FR/EN lessons: they do not claim that both visible occurrences of “situation” are the same GPT-2 token unless the full continuation segmentation confirms it. This handoff does **not** establish that the additional full-continuation tokenization check was performed. Because the lesson retains the conditional formulation, that check is not a publication blocker and no separate issue is created by this archival pass. Successful publication workflow execution is not an independent manual browser review.
>
**PR:** https://github.com/JM-Brun/llm-lab/pull/1924  
**Branch:** `docs/surprisal-otis-running-example`  
**Scope:** bilingual surprisal story, its figures, and the learning-map exports.

## Current repair

The page headings were revised to establish a clearer progression from next-token prediction to the surprisal of an observed token, conditional probability, entropy, sequence scoring, and NLL. The learning-map artifacts still described the earlier section structure.

The first CI failure was caused by stale `section_headings` in the generated FR/EN map projections. The previous repair synchronized `summary`, `scope`, and `purpose`, but did not regenerate the heading projection. The freshness test correctly continued to fail.

The following four generated outputs have now been updated for the two languages:

- `site/learning-map-data-fr.json`
- `site/learning-map-data-en.json`
- `site/includes/generated-map-data-fr.qmd`
- `site/includes/generated-map-data-en.qmd`

The six headings in each page projection were derived from the corresponding QMD source using the generator's rules: level-two/three headings, cleaned Markdown, excluded boilerplate headings removed, duplicates removed, and the first six retained. The JSON payload and inline map payload now carry the same headings. A second freshness failure exposed a separate stale projection: the canonical surprisal-page metadata already lists `fr/logits` / `en/logits` in `related`, but the four generated outputs omitted that final relation. The four outputs have now been synchronized for both the heading projection and this related-page edge. The map-list fragments were not changed because the page titles and navigation entries had not changed.

## Validation history

On commit `af2cf928227ca57c938d35550451e9e96a83279a`:

- Python quality/domain checks: passed.
- Quarto full-site render and browser audit: passed.
- Secret scanning: passed.
- Test suite: failed on the two map-artifact freshness cases (FR and EN); 845 passed, 2 failed, 1 skipped.

The four map outputs above were then corrected. The subsequent CI run **#9002**, associated with commit `f64a307061f1f46fbaf5544045c61e30c7f7da6b`, completed on 1 December 2026:

- Secret scanning: passed.
- Quarto site: passed.
- Python quality/domain checks: passed, including metadata/graph validation, tokenizer-to-embedding example, display-math validation, formatting, Ruff and type checking.
- Test suite: **failed**.

Run **#9003** on the merge commit `79c61d8f1e328fb8027c5539970e3c46ef7d808b` exposed the exact same two FR/EN map freshness failures. The decoded `Test suite` job log identifies `tests/knowledge/test_map_artifacts_freshness.py::test_tracked_interactive_map_matches_renderer[fr]` and `[en]` (845 passed, 2 failed, 1 skipped). The first mismatch is in the `related` array of `fr/surprisal-information-content` / `en/surprisal-information-content`: the canonical page metadata includes `fr/logits` / `en/logits`, while both tracked JSON and inline-QMD map projections omitted those IDs. This is a deterministic stale-artifact issue, not a surprisal-content failure. The four projections were synchronized in commits `9f30abd4c01556b65f49086d41d36c7bfb0a540c`, `914ca1757418c38d633059a75582db96cf5e5663`, `38dc9ee8a52d584695e34ca369944388ca416c48`, and `1d7046927d78955a18b1838f97b843659dd3fa0d`. Their parsed `related` arrays have been checked for FR/EN parity. CI run **#9005** was triggered for the new head and is pending; its result must be checked before declaring validation complete.

## Conceptual and tokenizer verification

The French [Text and data lesson](../../site/fr/text-data.qmd) verifies that the exact fragment `" situation"` (including its leading space) in the initial prompt is GPT-2 token ID `3074`. It also contains the continuation text used by this story, but the currently verified tokenizer trace covers the initial prompt, not the complete continuation.

The surprisal page correctly qualifies its comparison: the two occurrences can be compared as the same token only if the full tokenizer segmentation confirms the same ID at both positions. Keep this qualification. As a follow-up, reproduce the GPT-2 encoding of the complete prompt-plus-continuation and explicitly inspect both occurrences before strengthening the claim. If they do not have identical segmentation, compare the corresponding token sequences instead.

The toy distribution over `Je`, `Vous`, `C'est`, and `Non` is explicitly hypothetical. Preserve the distinction between this illustrative calculation and actual GPT-2 probabilities or tokenization.

## Remaining work

1. **Confirm the targeted repair.** Check CI run #9005 on head `1d7046927d78955a18b1838f97b843659dd3fa0d`; require the map-artifact freshness tests and full test suite to pass. If they fail again, inspect the new log rather than assuming the same cause.
2. **Complete validation.** Require the full test suite, Python quality/domain checks, Quarto site and secret scanning to pass on the current head. Avoid rerunning successful jobs unnecessarily.
3. **Verify the continuation tokenization.** Run the GPT-2 tokenizer on the exact prompt and continuation, preserving punctuation, apostrophes, whitespace and ellipsis. Record the IDs around both occurrences of `situation`; retain the conditional explanation if they differ.
4. **Review the final diff.** Ensure the PR contains only the intended bilingual story/figure changes, the four synchronized map outputs, and this handoff note; verify that no unrelated changes from main-branch synchronization were introduced.
5. **Human review and merge.** Do not merge automatically. Merge only after required checks are green and a human has reviewed the conceptual claims and final diff.
6. **Post-merge verification.** Confirm the published French and English pages, their figures, and the learning-map entries after deployment.

## Regeneration command

Run from the repository root with the documented history-validation dependencies:

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt \\
  --python 3.12 python site/tools/build_learning_map.py
```

This command is the source of truth for the generated map files. Do not edit generated artifacts independently when the canonical QMD metadata or headings change.

## Editorial boundary

The calendar story is intended to tell a self-contained story; the learning pathway structures concepts and prerequisites; deepening pages demonstrate and explore them. Do not shorten this story merely to avoid overlap with the learning pathway. Any later story about model confidence, calibration, or the difference between likelihood and truth should be treated as a distinct editorial subject, not as overflow from this page.
