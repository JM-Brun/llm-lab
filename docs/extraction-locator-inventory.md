## Current corpus status — refresh pending after PR #2039 (2026-12-03)

### Current source/extraction counts — validator run #47148681990

The canonical source-catalogue validator and source-to-knowledge report pass on the current 191-source corpus: **191 source records, 141 extraction files and 671 extraction items**. The report also records 50 sources without extraction, 43 unknown publication dates, 152 unknown licence statuses, zero unknown extraction-source references, zero unknown concept references and zero scan-history status mismatches. This confirms corpus identity and item counts; it is not a full locator-shape inventory.

### Latest completed locator-shape inventory — historical after PR #2039

The last full locator-shape and companion destination inventory completed on PR head `7a2907a78cf690133cdfe6a675f7449c9b424d7f`, run [#47135970012](https://github.com/JM-Brun/llm-lab/actions/runs/47135970012): 140 files / 664 items. It is now historical relative to the 141-file / 671-item corpus. The new Glukhov extraction contributes seven section locators; the one-time refresh in this PR checks the complete current corpus and updates the report/metadata without changing the locator contract.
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


