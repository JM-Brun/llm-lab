# PR #1924 — validation handoff and remaining work

**PR:** https://github.com/JM-Brun/llm-lab/pull/1924  
**Branch:** `docs/surprisal-otis-running-example`  
**Scope:** bilingual surprisal story, its figures, and the learning-map exports.

## Current repair

The page headings were revised to establish a clearer progression from next-token prediction to the surprisal of an observed token, conditional probability, entropy, sequence scoring, and NLL. The learning-map artifacts still described the earlier section structure.

The first CI failure was therefore not a content or rendering failure: the generated map data contained stale `section_headings` for the French and English surprisal pages. The previous repair synchronized `summary`, `scope`, and `purpose`, but did not regenerate the heading projection. The freshness test correctly continued to fail.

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
- Test suite: failed only on the two map-artifact freshness cases (FR and EN); 845 passed, 2 failed, 1 skipped.

The failure identified the exact stale fields: `section_headings` in the generated inline map data. The four outputs above were then corrected. A new validation run was triggered by the resulting branch commits; its result must be checked before the PR is considered ready.

## Remaining work

1. **Confirm the latest CI run.** The test suite must pass, including both `test_tracked_interactive_map_matches_renderer` cases. If it fails again, use the first-difference report and regenerate all map outputs with the documented command rather than patching isolated generated fragments.
2. **Confirm Quarto and browser audit.** Require a successful full render, valid local links, no unrendered mathematics, no horizontal overflow, and no new accessibility violations. Review any non-blocking Quarto warnings separately rather than silently treating them as resolved.
3. **Review the final diff.** Ensure the PR contains only the intended bilingual story/figure changes, the four synchronized map outputs, and this handoff note; verify that no unrelated changes from the main-branch synchronization were introduced.
4. **Human review and merge.** Do not merge automatically. Once all required checks are green and the diff is reviewed, the PR is ready for human approval and merge.
5. **Post-merge verification.** Confirm the published French and English pages, their figures, and the learning-map entries after deployment.

## Regeneration command

Run from the repository root with the documented history-validation dependencies:

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt \
  --python 3.12 python site/tools/build_learning_map.py
```

This command is the source of truth for the generated map files. Do not edit generated artifacts independently when the canonical QMD metadata or headings change.

## Editorial boundary

The calendar story is intended to tell a self-contained story; the learning pathway structures concepts and prerequisites; deepening pages demonstrate and explore them. Do not shorten this story merely to avoid overlap with the learning pathway. Any later story about model confidence, calibration, or the difference between likelihood and truth should be treated as a distinct editorial subject, not as overflow from this page.
