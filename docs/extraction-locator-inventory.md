## Current corpus status — 2026-12-03

### Current source/extraction counts — validator run #47148681990

The canonical source-catalogue validator and source-to-knowledge report pass on the current corpus: **191 source records, 141 extraction files and 671 extraction items**. The report records 50 sources without extraction, 43 unknown publication dates, 152 unknown licence statuses, zero unknown extraction-source references, zero unknown concept references and zero scan-history status mismatches. This confirms corpus identity and item counts; it is not itself a locator-shape audit.

### Verified current-corpus locator-shape run — 2026-12-03

The opt-in inventory completed on PR #2043, head `ae0cf969c58b07acaf88a963f6bf5c086b7d1340`, GitHub Actions run [#47150294973](https://github.com/JM-Brun/llm-lab/actions/runs/47150294973), attempt 1. The locator inventory completed in **2 seconds** on Linux x64, CPython 3.12.16, PyYAML 6.0.3 and uv 0.13.7. The companion destination/field inventory also completed successfully; its full JSON was retained in the 90-day Actions artifact. Exact execution metadata and raw locator report are committed as [metadata](../reports/source-audits/extraction-locator-inventory-2026-12-03.metadata.json) and [JSON](../reports/source-audits/extraction-locator-inventory-2026-12-03.json).

#### Corpus and locator structure

| Measure | Result |
|---|---:|
| Canonical source records | 191 |
| Extraction YAML files | 141 |
| Extraction items | 671 |
| Sources without extraction | 50 |
| Items without locator | 0 |
| Scalar locators | 0 |
| Unsupported locator shapes | 0 |
| Non-mapping extraction records | 0 |
| Missing/invalid required locator fields | 0 |
| YAML or record errors | 0 |
| Unknown extraction source references | 0 |
| Filename/source_id mismatches | 0 |

All 141 declared extraction source IDs match their filename stems. The validator and inventory establish structural consistency; they do not prove that every locator resolves to the intended passage.

#### Locator types and observed value shapes

The corpus still has **17 locator types and 23 type × value-shape combinations**. The seven items added by the Glukhov extraction are all `section::opaque-text`; this is an already observed combination, so no new locator type, shape or schema rule is justified.

| Locator type | Count | Observed value shapes |
|---|---:|---|
| `section` | 571 | 482 opaque text, 48 section-like, 25 line-reference-like, 16 page-number-like |
| `page` | 28 | 18 HTTP(S) URLs, 10 page-number-like |
| `timestamp` | 14 | 14 timestamp-like |
| `chapter` | 11 | 11 timestamp-like |
| `page-section` | 8 | opaque text |
| `heading` | 7 | opaque text |
| `figure` | 6 | 5 opaque text, 1 section-like |
| `file` | 5 | opaque text |
| `comment` | 4 | opaque text |
| `paragraph` | 4 | opaque text |
| `article` | 3 | opaque text |
| `abstract` | 2 | opaque text |
| `code` | 2 | opaque text |
| `external-source` | 2 | opaque text |
| `table` | 2 | 1 opaque text, 1 section-like |
| `code-symbol` | 1 | opaque text |
| `external-code` | 1 | opaque text |

Locator mappings use keys `label,type,value` in **563** cases and `type,value` in **108** cases; `label` remains optional. `section` accounts for **85.1%** of the 671 locators and remains the dominant semantic review target.

The previous stratified sample still covers every observed type and all 23 type × shape combinations. Because the new extraction adds only an already sampled shape, no additional sample family or locator grammar is required. The sample is coverage-oriented, not random, and is not a prevalence estimate.

#### Companion destination and field inventory

The companion report counts **191 sources, 141 extraction files and 671 items**. **553 items** have candidate destinations; there are **403 source-local teaching-route steps**. It reports zero unknown extraction source IDs, zero filename/source-ID mismatches, zero malformed records/items and zero unknown concept references.

| Field | Records with field | References | Unique values |
|---|---:|---:|---:|
| Item `candidate_destinations.pages` | 553 | 1,188 | 110 |
| Item `candidate_destinations.concepts` | 483 | 553 | 85 |
| Source `related.pages` | 190 | 792 | 118 |
| Source `related.concepts` | 190 | 721 | 112 |
| Source `classification.concept_ids` | 190 | 711 | 110 |
| Item `classification.concept_ids` | 507 | 972 | 97 |
| Item `mapped_concepts` | 46 | 118 | 26 |
| Item `target_resources` | 46 | 126 | 26 |

The report also observes 73 records with `comparison.canonical_routes`, containing 195 route references and 49 distinct route strings. The `candidate_destinations.route_ids` key occurs in 218 records but has no values. This remains a report-only observation until its contract is clarified.

All inventoried destination entries are structurally valid. `candidate_destinations` remain editorial proposals, not evidence that a destination page actually integrates a source. `mapped_concepts` and `target_resources` remain distinct authoring fields; source-local teaching routes are not canonical project routes. Unknown-concept reference counts are zero.

### Historical locator-shape report — 140 files / 664 items (run #47135970012; pre-PR #2039)

The opt-in inventory completed successfully on PR head `7a2907a78cf690133cdfe6a675f7449c9b424d7f`, GitHub Actions run [`47135970012`](https://github.com/JM-Brun/llm-lab/actions/runs/47135970012), attempt 1. The locator inventory and companion extraction-destination inventory both completed successfully. The run took 3 seconds for the locator report on Linux x64, CPython 3.12.16, PyYAML 6.0.3 and uv 0.13.7. Exact execution metadata is retained in [`extraction-locator-inventory-2026-12-03.metadata.json`](../reports/source-audits/extraction-locator-inventory-2026-12-03.metadata.json); the raw locator-shape report is [`extraction-locator-inventory-2026-12-03.json`](../reports/source-audits/extraction-locator-inventory-2026-12-03.json). The Actions artifact also contains the full destination/field JSON report (90-day retention).

#### Corpus and locator structure

| Measure | Result |
|---|---:|
| Canonical source records | 182 |
| Extraction YAML files | 140 |
| Extraction items | 664 |
| Sources without extraction | 42 |
| Items without locator | 0 |
| Scalar locators | 0 |
| Unsupported locator shapes | 0 |
| Non-mapping extraction records | 0 |
| Missing/invalid required locator fields | 0 |
| YAML or record errors | 0 |

The 42-source no-extraction disposition is maintained in #1211; it is not an extraction-generation target. All 140 declared extraction `source_id` values match filename stems, with zero orphan IDs or duplicate IDs.
The source-metadata pass also records one evidence-backed publication date and the publisher-declared CC BY 4.0 licence for 15 ACL Anthology papers; the current register retains 44 unknown publication dates and 143 unknown licence statuses. These are source-metadata decisions owned by #1211, not locator-validation results.

| Locator type | Count | Observed value shapes |
|---|---:|---|
| `section` | 564 | 475 opaque text, 48 section-like, 25 line-reference-like, 16 page-number-like |
| `page` | 28 | 18 HTTP(S) URLs, 10 page-number-like |
| `timestamp` | 14 | 14 timestamp-like |
| `chapter` | 11 | 11 timestamp-like |
| `page-section` | 8 | opaque text |
| `heading` | 7 | opaque text |
| `figure` | 6 | 5 opaque text, 1 section-like |
| `file` | 5 | opaque text |
| `comment` | 4 | opaque text |
| `paragraph` | 4 | opaque text |
| `article` | 3 | opaque text |
| `abstract` | 2 | opaque text |
| `code` | 2 | opaque text |
| `external-source` | 2 | opaque text |
| `table` | 2 | 1 opaque text, 1 section-like |
| `code-symbol` | 1 | opaque text |
| `external-code` | 1 | opaque text |

Locator mappings use keys `label,type,value` in 556 cases and `type,value` in 108 cases. `label` remains optional. `section` accounts for 84.9% of all 664 locators and is therefore the dominant semantic review target.

#### Stratified semantic sample — 2026-12-03 (140-file baseline)

A source-file sample covered all 17 observed locator types and all 23 type × value-shape combinations. This is coverage-oriented, not random, and is not a prevalence estimate.

- `section` is heterogeneous: paper section/equation/page references, headings, prose anchors and code line references all occur. Examples include `§2.1–2.2 and §3.2, pp. 9905–9906`, `Definition, lines 19–24`, and `§4.2, pp. 9907–9908; Figures 4–5`.
- `page` is not URL-only: it includes both full Hugging Face course URLs and page ranges such as `1–2` in the Substack attention article.
- `chapter` and `timestamp` both contain video timestamps/ranges. Their distinct labels may carry editorial meaning, but the observed values overlap.
- `page-section`, `figure` and `table` can encode composite anchors (page + equations, figure + section, table + section).
- `external-source` and `external-code` are descriptive references, not necessarily URLs. Their resolvability depends on source identity and surrounding provenance.
- `file`, `code` and `code-symbol` identify repository paths or symbols; `heading`, `paragraph`, `comment`, `article` and `abstract` identify textual regions.

One primary-source resolution spot-check was completed: the `jiang-et-al-mistral-7b-2023:gqa-swa-model-configuration` locator `Table 1` resolves to the “Model architecture” table in the paper's [arXiv HTML version](https://arxiv.org/html/2310.06825v1), under section 2. This confirms that representative locator, not all locators in the corpus. The Substack page used for the numeric `page` example was not accessible through the web inspection tool; its page-number interpretation remains a shape observation, not a resolution claim.

#### Companion destination and field inventory

The same run reports 182 sources, 140 extraction files and 664 items; 546 items have candidate destinations, and 397 source-local teaching-route steps are present. It found zero unknown extraction source IDs, filename/source-ID mismatches, malformed records/items or unknown concept references.

| Field | Records with field | References | Unique values |
|---|---:|---:|---:|
| Item `candidate_destinations.pages` | 546 | 1,178 | 110 |
| Item `candidate_destinations.concepts` | 476 | 553 | 85 |
| Source `related.pages` | 181 | 780 | 118 |
| Source `related.concepts` | 181 | 711 | 112 |
| Item `classification.concept_ids` | 500 | 972 | 97 |
| Item `mapped_concepts` | 46 | 118 | 26 |
| Item `target_resources` | 46 | 126 | 26 |

All inventoried destination entries are structurally valid. Unknown-concept reference counts are zero. `candidate_destinations` remain editorial proposals, not evidence that a destination page actually integrates the source. `mapped_concepts` and `target_resources` remain distinct authoring fields; source-local teaching routes are not canonical project routes. The `candidate_destinations.route_ids` key occurs in 218 records but has no values; retain this as a report-only observation until its contract is clarified. One source (`djamchid-karatsuba`) has an audit relation but omits the `pages` and `concepts` keys; do not conflate an absent key with an explicit empty array.

#### Decision

The current structural contract remains adequate: mapping locators with non-empty `type` and `value`, optional `label`, and an open type vocabulary. Do not introduce a type-specific hard validator or mass-migrate locators from these counts alone. The most valuable future refinement would be a backward-compatible distinction between URL and page-number locators and a clearer policy for the broad `section` family. A `chapter`/`timestamp` merge is not justified by value-shape overlap alone.

The manual sample and one external resolution check do not establish resolution for all locators, source inspection completeness, claim support, scientific correctness or independent corroboration. Any stricter contract requires source-revision-specific verification, valid/legacy/invalid fixtures, and a full-corpus compatibility run.

The source-register reconciliation in [issue #1211](https://github.com/JM-Brun/llm-lab/issues/1211) has verified the current default branch:

- 182 canonical source records with unique IDs.
- 140 extraction YAML files.
- All 140 declared top-level `source_id` values match their filename stems.
- 42 registered sources have no extraction YAML; this is a source-disposition queue, not a structural error.
- No orphan extraction IDs, duplicate IDs or filename/declared-ID mismatches were found.

**Important freshness boundary:** the latest full-corpus locator inventory documented below is the 2026-11-30 run, which measured 138 extraction files and 654 items. Its item count, locator-type distribution and semantic sample are historical, not current figures for the 140-file corpus. The 2026-12-03 reconciliation did not remeasure extraction items or locators. Do not repeat the 654-item count as current or infer a new locator distribution from the two-file increase.

Before making current-corpus claims about locator shapes or considering a type-specific contract change, rerun the existing opt-in inventory against the exact current commit and retain its JSON report and execution metadata. Continue to treat locator presence as structural provenance only: it does not prove that the external source or locator resolves, that the cited passage supports a claim, or that the source was fully inspected.

The 42-source disposition and empty-relation review are owned by #1211. This document owns the locator inventory method and dated locator reports; do not duplicate the source-disposition checklist here.

---

# Extraction locator inventory

The source validator currently checks that an extraction locator has a type and value, but does not validate a grammar for each locator type. Before introducing type-specific hard errors, inventory the actual corpus.

## Run

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt \
  --python 3.12 python site/tools/report_extraction_locator_inventory.py
```

Optionally save the deterministic JSON report:

```bash
uv run --no-project --with-requirements docs/requirements-history-validation.txt \
  --python 3.12 python site/tools/report_extraction_locator_inventory.py \
  --output reports/source-audits/extraction-locator-inventory.json
```

## GitHub Actions execution

The CI workflow exposes the full-corpus report as an opt-in job:
- From **Actions → CI → Run workflow**, set `run_locator_inventory=true`.
- A pull request whose title contains `[inventory]` also opts in and checks out that PR's head commit.

The job runs the command above against every `data/extractions/*.yml` file, prints a compact report to the job summary, and uploads a 90-day artifact containing the raw JSON plus separate execution metadata (exact SHA, run/attempt, command, timestamps, duration, Python/PyYAML/uv versions, platform and runner architecture). It does not add a new required-CI gate for locator shapes: only YAML or record-structure errors make the report command fail; scalar and unsupported locator shapes remain observational categories.

## What it reports

- Number of extraction files and items visited.
- Non-mapping extraction records, items with no locator, scalar-text locators, and unsupported locator shapes, separately.
- Coarse shape buckets and up to three record paths for unsupported non-mapping locator values.
- The legacy `items_without_locator_mapping` total (the sum of the preceding three categories); this is not a missing-evidence count.
- Mapping locators with missing/invalid required fields.
- Observed mapping locator type distribution, key-set shapes, and coarse value-shape buckets per type.
- Coarse value-shape buckets and up to three record paths for scalar locators.
- Up to three record paths per mapping type/shape for targeted human inspection.

Non-mapping extraction records are not counted as items with missing locators. The report deliberately does not print locator values, fetch URLs, resolve citations, infer that a source was inspected, or declare a grammar valid. Scalar text locators are preserved as an observed representation and are not automatically treated as invalid. Shape buckets are heuristics for triage, not semantic validation.

## Full-corpus baseline — 2026-11-18

The first official YAML-parsed inventory completed on GitHub Actions run `44322275805`, measured commit `452b30e9d14dcf0f9c5723ff91318b51a564b9af`.

| Measure | Result |
|---|---:|
| Extraction YAML files | 84 |
| Extraction items | 432 |
| Items without locator | 0 |
| Scalar `items[].locator` values | 0 |
| Unsupported locator shapes | 0 |
| Non-mapping extraction records | 0 |
| Mappings with missing/invalid required fields | 0 |
| YAML or record-structure errors | 0 |
| Locator key sets `type,value` | 71 |
| Locator key sets `label,type,value` | 361 |

All 432 extraction items have a mapping locator with a non-empty `type` and a non-empty `value` according to the current inventory checks. No locator values were printed in the report.

### Observed locator types

| Type | Count | Observed value forms |
|---|---:|---|
| `section` | 354 | 281 opaque text, 34 section-like, 25 line-reference-like, 14 page-number-like |
| `page` | 18 | 18 HTTP(S) URLs |
| `timestamp` | 14 | 14 timestamp-like values after range-aware classification |
| `chapter` | 11 | 11 timestamp-like values (single times and ranges) |
| `page-section` | 7 | 7 opaque text |
| `heading` | 7 | 7 opaque text |
| `figure` | 4 | 4 opaque text |
| `paragraph` | 4 | 4 opaque text |
| `article` | 3 | 3 opaque text |
| `comment` | 3 | 3 opaque text |
| `abstract` | 2 | 2 opaque text |
| `code` | 2 | 2 opaque text |
| `external-source` | 2 | 2 opaque text |
| `external-code` | 1 | 1 opaque text |

The scalar-locator count of zero applies specifically to `items[].locator`. Historical descriptive strings in other fields, such as `pedagogical_model.source_graph.nodes[].locator`, are a separate contract and are not part of this inventory.

**Heuristic correction:** the first report classified timestamp ranges with en dashes or hyphens as `opaque-text`. The classifier is now range-aware and recognizes single timestamps, hyphen/en-dash/em-dash ranges, multiple ranges joined by `and`/`or`, and an optional `onward` suffix. Regression tests cover `05:41–10:22`, `00:01:00-03:21:46`, `00:00–03:02 and 12:59–14:55`, and `1:28:42–1:49:58 onward`. This changes only the report's descriptive bucket, not validation policy.

### Preliminary type contract matrix

The corpus supports a structural contract, but not one universal value grammar. The following matrix records the observed forms and the conservative rule for now.

| Type | Count | Representative historical value | Provisional interpretation / validation policy |
|---|---:|---|---|
| `section` | 354 | `§2.1–2.2 and §3.2, pp. 9905–9906`; `Definition, lines 19–24` | Broad textual anchor: headings, section numbers, page ranges and line references. Preserve opaque text; do not impose one grammar. |
| `page` | 18 | `https://huggingface.co/learn/llm-course/` | URL locator; all observed values are HTTP(S). Keep URL-shape monitoring report-only until compatibility is established. |
| `timestamp` | 14 | `05:41–10:22`; `00:00–03:02 and 12:59–14:55` | Video time range, possibly multiple segments or a trailing `onward` note; range-aware shape classification is covered by regression tests. |
| `chapter` | 11 | `00:01:00-03:21:46`; `01:20:32` | Video chapter/time anchor; both ranges and single timestamps occur. |
| `page-section` | 7 | `pp. 150–152, especially Eqs. (1)–(5)` | Combined page and section/equation anchor. |
| `heading` | 7 | `AI and Compression` | Descriptive heading text. |
| `figure` | 4 | `Fig. 1 caption`; `After 'Three different vectors…'` | Figure caption or nearby in-body anchor; not always a numbered figure. |
| `paragraph` | 4 | `Post body, paragraphs 2–3` | Paragraph/range anchor in article or post text. |
| `article` | 3 | `From Full to Hybrid Attention in LLMs` | Article title plus optional label for a subtopic. |
| `comment` | 3 | `Visible reply by @X_differentials on the mirrored post` | Comment/reply anchor; canonical source identity remains elsewhere in the source/evidence metadata. |
| `abstract` | 2 | `Benchmark description` | Abstract subheading/topic anchor. |
| `code` | 2 | `PositionalEncoding.__init__ and PositionalEncoding.forward` | Symbol/function anchor. |
| `external-source` | 2 | `Dao et al. 2022, abstract and IO analysis` | Descriptive pointer to an external source; the value need not itself be a URL. Canonical source identity must be resolved through source/evidence metadata. |
| `external-code` | 1 | `rasbt/LLMs-from-scratch/...ipynb; code cells 10, 11, 13 and 15` | Repository path and code-cell anchor. |

Common fields:
- `type`: required non-empty string under the current validator.
- `value`: required non-empty string under the observed corpus; the validator currently checks truthiness, not the Python type or a type-specific grammar.
- `label`: optional descriptive disambiguator. Present on 361/432 locators; absent on 71/432. Do not make it mandatory.
- Additional keys are not currently governed by a closed schema.

**Compatibility rule:** keep the mapping shape and required non-empty `type`/`value` as the structural contract. Treat unknown types, opaque text, mixed page/section anchors and additional keys as report-only until their semantics are reviewed. Do not promote locator presence into proof of source inspection or claim support.

### Reproducibility

Two raw snapshots are retained:
- Initial classifier output: `reports/source-audits/extraction-locator-inventory-2026-11-18.json` and `reports/source-audits/extraction-locator-inventory-2026-11-18.metadata.json`.
- Range-aware corrected output: `reports/source-audits/extraction-locator-inventory-2026-11-18-v2.json` and `reports/source-audits/extraction-locator-inventory-2026-11-18-v2.metadata.json`.

The corrected run used commit `a765ac6f5e0f8006831c1f870ae37454c15b1b63`, Actions run `44323092996`, attempt 1. It completed in 2 seconds on GitHub-hosted Linux x64 (`Linux-7.0.0-1016-aws-x86_64-with-glibc2.43`), CPython 3.12.16, PyYAML 6.0.3 and uv 0.13.7. The exact command, timestamps and all execution metadata are in the JSON metadata file. Artifact archive SHA-256: `005b8e406e5ee13b25d9a5259c9cd61a845c284d1f7b384ca3732d06c55f8ef7` (90-day GitHub Actions copy).

The two snapshots have identical structural counts (84 files, 432 items, zero malformed/missing/scalar/unsupported records). The corrected snapshot changes only the heuristic shape classification: all 14 timestamp locators and all 11 chapter locators are now timestamp-like.

This baseline establishes the observed corpus shape, not locator resolution, source inspection, claim support, independent corroboration or type-specific semantic validity.

## Next steps

1. Repeat the inventory after meaningful extraction-corpus changes and retain dated JSON plus execution metadata.
2. Continue type-specific semantic review, especially the broad `section` category and the descriptive `external-source`/`external-code` anchors.
3. Define a grammar only for types with stable, unambiguous usage; keep unknown/custom types report-only until classified.
4. Add compatibility fixtures before promoting malformed values to CI errors.
5. Keep locator syntax validation separate from source availability, claim support, and independent corroboration.


## Revalidation requested — 2026-11-19

The 2026-11-18 snapshot above (84 extraction files / 432 items) is historical and must not be presented as the current corpus state. A repository-tree inventory on 2026-11-19 found 96 extraction YAML filenames. That filename count does not establish the number of valid extraction records, items, or locators, and it does not establish that each declared `source_id` resolves.

A fresh full-corpus run of `site/tools/report_extraction_locator_inventory.py` is being requested through the opt-in CI inventory job. Its artifact and job summary—not this filename-level count—must supply the next current locator baseline. In parallel, the canonical `site/tools/check_source_catalogue.py` validation in CI must pass before claiming the 96-file corpus is structurally valid. Until those results are available, no current item or locator totals are asserted here.


### Verified current snapshot — 2026-11-19

The opt-in GitHub Actions inventory completed successfully on commit `0c856b92ebee9a069d405596c2e2d469aaf8d703` (workflow run `44531296011`). It parsed **96 files / 489 items** and reported:

- 0 YAML/record errors;
- 0 items without a locator, scalar locators, unsupported locator shapes, or non-mapping extraction records;
- 0 locator mappings missing required fields;
- 14 observed locator types: section 411, page 18, timestamp 14, chapter 11, heading 7, page-section 7, figure 4, paragraph 4, article 3, comment 3, abstract 2, code 2, external-source 2, external-code 1;
- 418 locator mappings with keys `label,type,value`; 71 with `type,value`.

The same workflow's canonical `site/tools/check_source_catalogue.py` step passed. That validator checks extraction source identity resolution, filename/source_id equality and duplicate extraction identities in addition to item structure. These results establish structural validity for this snapshot, not external locator resolution, source inspection completeness, evidential support, scientific correctness or independent corroboration. The earlier 84-file / 432-item snapshot is retained above as historical evidence.


## Current corpus revalidation — 2026-11-27

The 2026-11-19 baseline (96 extraction files / 489 items) is historical. The current-main catalogue and extraction-directory snapshot recorded in #1211 reports **177 source records and 137 extraction YAML files**. These raw counts do not establish valid extraction identities, item totals, locator quality, or destination/reference integrity.

A new full-corpus run is requested through the existing opt-in CI job. The run must capture:
- locator shape and required-field inventory;
- extraction destination and field inventory;
- exact commit SHA, workflow run/attempt, command, timestamp, runtime and platform metadata.

Do not turn this observational inventory into a new hard validation gate. Do not infer locator resolution, source inspection, claim support or scientific validity from the presence of a locator. The 2026-11-19 report remains historical until the new artifact is inspected.


### Verified current snapshot — 2026-11-27

The opt-in inventory was rerun successfully after the two source dispositions on commit `0e80d5317b7a72430c775d3dede2d4e3a8878ac2`, Actions run [`46071776232`](https://github.com/JM-Brun/llm-lab/actions/runs/46071776232), attempt 1. The raw artifact is `extraction-locator-inventory-0e80d5317b7a72430c775d3dede2d4e3a8878ac2` (90-day retention; archive SHA-256 `109c592782cefdd2f0fb8b1860336dcf980a2d8e2c768951b163bbcccad88d46`). The run took 3 seconds on Linux x64, CPython 3.12.16, PyYAML 6.0.3 and uv 0.13.7.

**Corrected corpus grain:** `data/extractions/` contains 136 `.yml` extraction records plus `README.md` (137 directory entries), not 137 extraction YAML files.

| Measure | Current value | Interpretation |
|---|---:|---|
| Source records | 177 | Canonical source catalogue records |
| Extraction files | 136 | One extraction record per file |
| Extraction items | 639 | All have mapping-shaped locators |
| Sources without extraction | 41 | Review/disposition queue, not automatically an error |
| Integrated sources without extraction | 18 | Must retain an explicit audit rationale; do not create empty extraction files |
| Sources without extraction with audit record | 41 | All 41 are represented in the source-coverage audit |
| Sources without extraction without audit record | 0 | No uncovered filename gap in this snapshot |
| Unknown extraction source IDs / filename mismatches | 0 / 0 | All extraction identities resolve structurally |
| Malformed records or items | 0 | Source-coverage validator passed |

**Locator-shape inventory:** 639 items; 0 without locators, scalar locators, unsupported locator shapes, malformed extraction records, missing required locator fields or YAML/record errors. The corpus has 17 observed locator types. Counts include `section` 540, `page` 28, `chapter` 11, `page-section` 8, `heading` 7, `figure` 6, `file` 5, `paragraph` 4, `article` 3, `comment` 3, `abstract` 2, `code` 2, `external-source` 2, `table` 2, `timestamp` 14, and the single-count types `code-symbol` and `external-code` (the complete exact distribution is in the artifact).

The dominant `section` type is semantically heterogeneous: 454 opaque text values, 45 section-like values, 25 line-reference-like values and 16 page-number-like values. The `page` type also mixes 18 HTTP URLs and 10 page-number-like values. This is the highest-value next semantic review; it is **not** a structural failure and does not justify a type-specific validator yet. Locator mappings contain `label,type,value` in 531 cases and `type,value` in 108 cases; `label` remains optional.

**Destination and field inventory:**
- `candidate_destinations.pages`: 521 records, 1,114 references, 104 unique page IDs, 0 invalid entries.
- `candidate_destinations.concepts`: 451 records, 505 references, 79 unique concept IDs, 0 invalid entries.
- `classification.concept_ids`: 475 records, 924 references, 94 unique concept IDs, 0 invalid entries.
- `source.related.pages`: 177 records, 750 references, 114 unique page IDs, 0 invalid entries.
- `source.related.concepts`: 176 records, 688 references; no unknown concept references.
- `mapped_concepts`: 46 records, 118 references, 26 unique values.
- `target_resources`: 46 records, 126 references, 26 unique values.
- Source-local pedagogical models contain 372 teaching-route steps; these are source-local reconstructions, not canonical learning-route memberships.
- `candidate_destinations.route_ids` is present in 198 mappings but contributes zero references. Treat this as an observed empty field, not a defect, until its intended contract is decided.

The destination inventory reports field presence, not field requiredness. For example, `classification`, `disposition_rationale`, `technical_assessment`, `pedagogical_assessment`, `mapped_concepts` and `target_resources` are not present on every item. Do not call these missing-data defects without checking item-kind and schema-version contracts. Likewise, `candidate_destinations` are editorial proposals, `mapped_concepts` and `target_resources` are legacy/authoring fields, and source-local teaching routes are not canonical route declarations.

The same CI run validated **6 domains, 125 concepts and 147 relations**. This establishes structural/reference integrity under current validators, not external locator resolution, source inspection completeness, claim support, scientific correctness or independent corroboration.

**Next actions:** review the 41 no-extraction audit decisions (especially the 18 integrated sources); inspect the semantic use of `section` and `page` before defining any grammar; keep the observed empty `route_ids` field report-only; do not add empty extraction files or promote locator presence into evidence of source inspection.


#### Cross-check against the canonical source-coverage report

The same CI run's `report_source_coverage.py` output adds context that the locator-shape report alone cannot provide:

| Measure | Count |
|---|---:|
| Canonical concepts | 125 |
| Sources without a concept link | 7 |
| Sources without a page destination | 8 |
| Concepts without a source | 12 |
| Concepts with exactly one source | 26 |
| Publication dates unknown | 46 |
| Licence status unknown | 155 |
| Extraction source references unknown | 0 |
| Concept references unknown | 0 |
| Scan-history/status mismatches | 0 |

Source status distribution: scan `discovered=1`, `inaccessible=2`, `partially-scanned=171`, `scanned=3`; integration `deferred=10`, `integrated=54`, `not-reviewed=2`, `partially-integrated=79`, `rejected=1`, `reviewed=31`. These are canonical metadata counts, not a judgment that 171 sources need full rescanning. Do not promote scan status without component-level evidence.

The 41 sources without extraction have this integration-status distribution after the two targeted decisions below: `integrated=18`, `reviewed=6`, `deferred=10`, `partially-integrated=7`, `not-reviewed=0`. Each has at least one `related.audit_records` reference (1–4 per source). This proves an audit reference exists, not that the rationale is complete or current. Prioritize the seven `partially-integrated` sources for a targeted decision check; retain the 18 integrated cases only when their no-extraction rationale is explicit.

Collection coverage in the same report is **69 explicit decisions**, **14 explicitly unassigned**, **108 without a decision**, and **55 total memberships**. This is included only as a cross-report diagnostic; collection identity and membership decisions remain exclusively owned by #1306. Do not reconcile or copy those decisions in this issue.

The 7 source/concept-link gaps, 8 page-destination gaps, 12 concepts without sources and 26 single-source concepts are graph-coverage review queues, not locator-shape errors. Coordinate their semantics with #416/#512; do not silently create links to improve counts. The 47 unknown publication dates and 155 unknown licence statuses remain unknown unless publisher/author/repository evidence supports a value.


The two former `not-reviewed` records were explicitly dispositioned without creating extractions:
- `aiedge-how-llm-distillation-trains-smaller-models`: `inaccessible / deferred`. The newsletter listing now verifies Damien Benveniste and 2026-11-06, but the canonical article body still returns a cache miss; the teaser is not evidence for article-specific claims.
- `zipf-human-behavior-least-effort-1949`: `discovered / deferred`. The book's bibliographic/table-of-contents metadata is available, but its argument and relevant chapter text remain uninspected; targeted reading is deferred until a claim requires it.

After these decisions, the global integration status distribution is `deferred=12`, `integrated=54`, `partially-integrated=79`, `rejected=1`, `reviewed=31`, with no `not-reviewed` sources. Scan status is unchanged: `discovered=1`, `inaccessible=2`, `partially-scanned=171`, `scanned=3`.


#### Empty relation arrays — direct source-catalogue count

A direct count of the current 177 source records finds **8 empty `related.pages` arrays** and **6 empty `related.concepts` arrays**. These are not malformed references and should not be auto-filled. Review each against the source's role and evidence: some records are discovery-only, inaccessible, bibliography-only or intentionally not integrated; others may expose a genuine missing relation. The exact source IDs are visible in the canonical catalogue. This field-level count is distinct from the report's 7 sources without a concept link and 8 without a page destination.


## Verified current snapshot — 2026-11-30

The opt-in inventory completed successfully on PR head `a0460c9cfe1e80527d3059791f61a888eb38710f`, workflow run [`46432444954`](https://github.com/JM-Brun/llm-lab/actions/runs/46432444954), attempt 1. The raw artifact is `extraction-locator-inventory-a0460c9cfe1e80527d3059791f61a888eb38710f` (artifact ID `15385134968`, archive SHA-256 `612a1a227b38e99802425dc6fbc31736999b1d868d3cdea306b7162b96b6896d); 90-day retention). It ran for 3 seconds on Linux x64, CPython 3.12.16, PyYAML 6.0.3 and uv 0.13.7. The exact command and execution metadata are retained in the artifact's `extraction-locator-inventory-metadata.json`.

### Corpus and structural identity

| Measure | Current value | Interpretation |
|---|---:|---|
| Canonical source records | 179 | Unique IDs in `data/sources.yml` |
| Extraction YAML files | 138 | One extraction record per file |
| Extraction items | 654 | Items parsed by the locator inventory |
| Sources without extraction | 41 | Review/disposition queue, not automatically an error |
| Integrated sources without extraction | 18 | Require explicit no-extraction rationale; do not create empty files |
| Sources without extraction with no audit reference | 0 | All 41 have at least one `related.audit_records` reference |
| Unknown extraction source IDs | 0 | Every extraction identity resolves |
| Filename/source-ID mismatches | 0 | Every extraction filename matches its declared source ID |
| Malformed records/items | 0 | No YAML or record-structure errors |

The 41 no-extraction sources have this integration-status distribution: `integrated=18`, `reviewed=6`, `deferred=10`, `partially-integrated=7`, `not-reviewed=0`. The 18 integrated cases are not 18 automatic extraction tasks. The direct source-by-source review and dispositions are tracked in #1211.

### Locator-shape inventory

All 654 items have mapping-shaped locators with non-empty required `type` and `value`. The run found zero items without locators, scalar locators, unsupported locator shapes, non-mapping extraction records, missing/invalid required fields or YAML/record errors.

| Locator type | Count | Observed value forms / note |
|---|---:|---|
| `section` | 554 | 465 opaque text, 48 section-like, 25 line-reference-like, 16 page-number-like |
| `page` | 28 | 18 HTTP(S) URLs, 10 page-number-like |
| `timestamp` | 14 | timestamp-like |
| `chapter` | 11 | timestamp-like |
| `page-section` | 8 | opaque text |
| `heading` | 7 | opaque text |
| `figure` | 6 | 5 opaque text, 1 section-like |
| `file` | 5 | opaque text |
| `paragraph` | 4 | opaque text |
| `comment` | 4 | opaque text |
| `article` | 3 | opaque text |
| `abstract` | 2 | opaque text |
| `code` | 2 | opaque text |
| `external-source` | 2 | opaque text |
| `table` | 2 | 1 opaque text, 1 section-like |
| `code-symbol` | 1 | opaque text |
| `external-code` | 1 | opaque text |

Locator mappings use keys `label,type,value` in 546 cases and `type,value` in 108 cases; `label` remains optional. The broad `section` category and mixed `page` values remain the main semantic-review targets. These are observational shapes, not structural failures. Do not introduce a type-specific hard validator from these distributions alone.

### Stratified semantic sample across all observed locator families — 2026-11-30

A targeted manual sample was taken from the 2026-11-30 inventory artifact. It covers **all 17 observed locator types and all 23 observed type × value-shape combinations**, with one representative extraction item per combination. This is a coverage-oriented sample, not a random sample or a prevalence estimate. The item IDs make each observation reproducible.

| Locator type | Observed shape | Representative item | Observed value |
|---|---|---|---|
| `abstract` | opaque text | `gerstmayr-et-al-meceng-benchmark-2026:benchmark-design` | `Benchmark description` |
| `article` | opaque text | `sebastian-raschka-full-to-hybrid-attention-2026:architecture-trend` | `From Full to Hybrid Attention in LLMs` |
| `chapter` | timestamp-like | `andrej-karpathy-deep-dive-llms-chatgpt:end-to-end-lifecycle` | `00:01:00-03:21:46` |
| `code` | opaque text | `harvardnlp-annotated-transformer:buffer-implementation` | `PositionalEncoding.__init__ and PositionalEncoding.forward` |
| `code-symbol` | opaque text | `karpathy-minbpe:implementation-layers` | `BasicTokenizer, RegexTokenizer, GPT4Tokenizer` |
| `comment` | opaque text | `deliriumm-llms-do-not-guess-they-optimize-2026:comment-sampling-not-guessing` | `Visible reply by @X_differentials on the mirrored post` |
| `external-code` | opaque text | `sebastian-raschka-understanding-positional-embeddings-2026:qwen3-notebook-implementation` | `rasbt/LLMs-from-scratch/...ipynb; code cells 10, 11, 13 and 15` |
| `external-source` | opaque text | `the-ai-edge-how-flashattention-speeds-up-llm-attention:io-not-compute-elimination` | `Dao et al. 2022, abstract and IO analysis` |
| `figure` | opaque text | `neha-kk-understanding-qkv-medium:figure-1-self-attention` | `Fig. 1 caption` |
| `figure` | section-like | `nie-et-al-memonce-2026:reported-1m-results` | `Figure 1; Figure 4; Section 4` |
| `file` | opaque text | `clare-nie-memonce-implementation:released-post-training-checkpoint` | `README.md, Download Checkpoint; eval/post-training/inference.py` |
| `heading` | opaque text | `notion-intelligence-compression-summary:compression-as-intelligence` | `AI and Compression` |
| `page` | HTTP URL | `huggingface-llm-course:course-architecture` | `https://huggingface.co/learn/llm-course/` |
| `page` | page-number-like | `zsombor-veres-lakos-attention-from-scratch-2026:meeting-analogy` | `1–2` |
| `page-section` | opaque text | `rissanen-langdon-arithmetic-coding-1979:probability-derived-ideal-length` | `pp. 150–152, especially Eqs. (1)–(5) and accompanying discussion` |
| `paragraph` | opaque text | `maor-farid-large-mechanical-model-brep-geometry-2026:predictive-compression` | `Post body, paragraph 1` |
| `section` | line-reference-like | `codefinity-qkv-building-blocks:role-definitions` | `Definition, lines 19–24` |
| `section` | opaque text | `ahia-do-all-languages-cost-the-same-2023:token-count-as-cost-unit` | `§2.1–2.2 and §3.2, pp. 9905–9906` |
| `section` | page-number-like | `balestriero-lecun-contrastive-non-contrastive-ssl-spectral-2022:pairwise-relation-guidance` | `1` |
| `section` | section-like | `ahia-do-all-languages-cost-the-same-2023:api-cost-disparity` | `§4.2, pp. 9907–9908; Figures 4–5 and Appendix Figure 11` |
| `table` | opaque text | `jiang-et-al-mistral-7b-2023:gqa-swa-model-configuration` | `Table 1` |
| `table` | section-like | `nie-et-al-memonce-2026:representation-transfer` | `Table 5, Section 4.4` |
| `timestamp` | timestamp-like | `3blue1brown-cross-entropy-compression-intelligence-part-2-2026:mismatched-codebook-cost` | `05:41–10:22` |

#### Findings from the sample

1. **The structural contract remains compatible with every sampled family.** Each sampled item uses a mapping locator with a non-empty `type` and `value`. No sampled case justifies changing the validator's required fields or making `label` mandatory.
2. **The `page` family is heterogeneous.** The current inventory has 18 URL-shaped and 10 page-number-like values. The earlier preliminary statement that all `page` values are HTTP(S) is superseded; this observation does not by itself establish that either form is invalid.
3. **Some types deliberately contain composite anchors.** `figure` and `table` can combine a figure/table identifier with a section reference; `page-section` also combines page, equation and section information.
4. **`section` is a broad textual family.** The sample confirms line references, page numbers, section labels and opaque multi-part descriptions. A single regular expression would risk rejecting legitimate historical forms.
5. **External pointers are descriptive, not necessarily URLs.** `external-source` and `external-code` values rely on source identity and surrounding provenance fields; the locator string alone does not establish a resolvable external target.
6. **Time and code anchors have distinct observed roles.** `chapter` and `timestamp` both use time ranges; `code` and `code-symbol` identify different code-level anchors. Their overlap is not sufficient reason to merge types.

This sample is limited to the recorded extraction text and locator values. It does not open every external source, verify that a locator resolves to the intended passage, validate source support, or assess independent corroboration.

**Decision:** retain the current open locator vocabulary and structural contract. Keep type-specific semantics, URL resolution, locator specificity and unknown/additional fields as report-only review topics. Any future tightening requires source-specific evidence, representative valid/invalid/legacy fixtures and a full-corpus compatibility run; this sample alone is not a migration or schema-change justification.

### Destination and field inventory

The companion destination inventory in the same run reports:

- 179 source records, 138 extraction files and 654 items.
- 536 items with `candidate_destinations`; 0 unknown extraction source IDs, 0 filename mismatches and 0 malformed records/items.
- `candidate_destinations.pages`: 536 records; `candidate_destinations.concepts`: 466 records; `candidate_destinations.route_ids`: 212 mappings. These are editorial candidate fields, not canonical route memberships.
- `source.related.pages`: 178 records, 764 references, 118 unique page IDs, 0 invalid entries.
- `source.related.concepts`: 178 records, 701 references, 112 unique concept IDs, 0 invalid entries.
- `classification.concept_ids`: 178 records, 690 references, 110 unique concept IDs, 0 invalid entries.
- 387 source-local teaching-route steps; these remain source-local reconstructions, not canonical learning-route memberships.

The presence counts above do not establish that a field is required for every item or source. Candidate destinations, mapped concepts, target resources and source-local routes must remain distinct from canonical page/concept/route relations.

### Interpretation and next work

This run supersedes the 2026-11-27 inventory (136 files / 639 items). It establishes structural locator shape and source-ID concordance for the measured 138-file snapshot. It does **not** establish external locator resolution, source inspection completeness, claim support, scientific correctness or independent corroboration.

Next:
1. Complete the source-specific disposition review of the 18 integrated/no-extraction records, reusing existing audits and documenting any genuine rationale gap; do not create empty or duplicate extractions.
2. Inspect representative `section` and `page` locators semantically before considering a future grammar.
3. Keep unknown publication dates/licences and unresolved asset rights unchanged without source-specific evidence.
4. Keep collection membership with #1306 and epistemic relation semantics with #416/#512.

### Lifecycle reconciliation — 2026-12-02

The numbered “Next” items above are review leads from the 2026-11-30 report, not a maintained backlog. Current source-level dispositions and provenance work belong to [#1211](https://github.com/JM-Brun/llm-lab/issues/1211). Its 2026-11-30 snapshot records 41 sources without extraction: 23 marked integrated with source-specific dispositions, 6 reviewed, 10 deferred and 2 partially integrated. The earlier “18 integrated/no-extraction” queue is therefore not a current denominator. Keep collection membership with [#1306](https://github.com/JM-Brun/llm-lab/issues/1306), and claim/relation semantics with [#416](https://github.com/JM-Brun/llm-lab/issues/416) / [#512](https://github.com/JM-Brun/llm-lab/issues/512). The stratified locator sample remains evidence about observed shapes; it does not prove that every external locator resolves or supports its associated claim. Consult the live issues for current decisions and do not duplicate their checklists here.


### Lifecycle reconciliation — 2026-12-03

The one-time post-PR #2039 refresh is complete. The current full-corpus inventory is 141 files / 671 items, with 17 locator types and 23 type × value-shape combinations. The new extraction adds seven instances of an existing shape and does not justify a schema or validator change.

The companion destination report now records 553 items with candidate destinations and 403 source-local teaching-route steps, with zero unknown concept references and zero malformed entries. These are structural/editorial metadata counts, not proof that each proposed destination is pedagogically appropriate or that each locator resolves.

The opt-in inventory job was run once through the existing workflow; the PR title marker was restored before subsequent commits. No new workflow or validator was introduced. The inventory-refresh task in #1211 is complete. Remaining #1211 work concerns source-by-source metadata decisions and targeted semantic locator resolution, not another corpus-wide inventory until the corpus materially changes.
