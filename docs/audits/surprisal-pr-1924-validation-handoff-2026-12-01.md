# PR #1924 — validation handoff and remaining work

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

The six headings in each page projection were derived from the corresponding QMD source using the generator's rules: level-two/three headings, cleaned Markdown, excluded boilerplate headings removed, duplicates removed, and the first six retained. The JSON payload and inline map payload now carry the same headings. The map-list fragments were not changed because the page titles and navigation entries had not changed.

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

The available run summary identifies the failed job as `Test suite`, but does not expose the failing assertion or test names. Therefore, it is not yet established whether the earlier map-freshness failure is resolved or whether a different test now fails. Do not infer the cause or make another speculative map edit. Retrieve the failed job log and identify the exact failing test before changing code.

## Conceptual and tokenizer verification

The French [Text and data lesson](../../site/fr/text-data.qmd) verifies that the exact fragment `" situation"` (including its leading space) in the initial prompt is GPT-2 token ID `3074`. It also contains the continuation text used by this story, but the currently verified tokenizer trace covers the initial prompt, not the complete continuation.

The surprisal page correctly qualifies its comparison: the two occurrences can be compared as the same token only if the full tokenizer segmentation confirms the same ID at both positions. Keep this qualification. As a follow-up, reproduce the GPT-2 encoding of the complete prompt-plus-continuation and explicitly inspect both occurrences before strengthening the claim. If they do not have identical segmentation, compare the corresponding token sequences instead.

The toy distribution over `Je`, `Vous`, `C'est`, and `Non` is explicitly hypothetical. Preserve the distinction between this illustrative calculation and actual GPT-2 probabilities or tokenization.

## Remaining work

1. **Diagnose the latest test failure.** Inspect CI run #9002's failed `Test suite` logs, record the exact test names and failure messages, and determine whether they concern generated map freshness or another invariant. Fix only the demonstrated cause.
2. **Revalidate after the targeted repair.** Require the full test suite, Python quality/domain checks, Quarto site and secret scanning to pass on the new head commit. Avoid rerunning successful jobs unnecessarily.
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
