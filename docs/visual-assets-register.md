# Visual asset register

**Tracking issue:** [#156 — Audit all embedded visual assets](https://github.com/JM-Brun/llm-lab/issues/156)  
**Snapshot baseline:** 2026-10-30; repository file count reconciled 2026-12-07  
**Scope:** visual files under `site/images/` and externally hosted image assets embedded by the published Quarto pages.  
**Status:** incrementally reconciled source-level register. The current repository count is 126 local SVG files; the per-file source mapping and rendered-DOM inventory remain incomplete. This is not a legal opinion or browser visual inspection.

**Pedagogical review contract:** [Pedagogical visual design and review process](pedagogical-visual-design-process.md). This document tracks assets and provenance; the companion process decides whether a visual earns its place, how it should be designed and placed, and how its caption, alternative text and rendered behavior are validated.

**Concept-focused research dossier:** [Embedding-space visual research and pedagogical allocation (2026-12-08)](audits/embedding-space-visual-research-2026-12-08.md) records candidate sources and their proposed destinations across Understand, Deepen, Build, Practice, Review and Stories. Its external links are research references, not embedded assets or reuse permissions; update this register only when an asset is actually embedded, copied, authored, moved or retired.\n\n## Preservation and decision rule

An unknown, unclear, or restrictive licence is an audit finding—not an automatic instruction to remove an illustration. Keep existing illustrations in place while the exact asset, provenance, licence/permission evidence, and intended use are investigated. Do not remove, replace, hide, or disable an existing external illustration solely because rights are uncertain. A later change requires a separate, explicit, documented decision.

Attribution establishes provenance; it does not by itself grant permission. Conversely, a restrictive licence must be assessed against the actual use and applicable terms rather than treated as proof that the current use is unlawful.

## Repository-level licensing finding

[LICENSE.md](../LICENSE.md) offers project code under MIT and original project-authored prose in Quarto pages and documentation under CC BY-SA 4.0. The CC BY-SA grant explicitly excludes all non-text assets, including the **126 local SVG files found under `site/images/` by the recursive Git-tree audit on 2026-11-27** (see #156), unless and until a separate asset-level licence is explicitly recorded. This repository-path count is not a count of figures embedded in the published site; the rendered-DOM inventory remains incomplete. The provenance findings and their evidence are tracked separately below; provenance confirmation does not itself grant a licence. Externally hosted figures and other third-party material remain subject to their respective rights holders' terms; attribution or a source link is not, by itself, permission to reuse an asset.

The repository licence does not grant an asset-level licence for any of the 126 local SVG files. Each asset's rights must be assessed against its own provenance, source terms and intended use; this statement does not imply that every file has the same rights status. Third-party embeds retain their separate rights assessments. Do not remove, replace, hide, or disable an existing illustration solely because its rights are uncertain.

## Externally hosted images currently embedded

The same image is embedded in both language variants unless otherwise noted.

| Asset | Embedded page(s) | Source / creator | Current evidence and status |
|---|---|---|---|
| Rushang Chauhan, article-cover illustration (historical embed; current link-only reference) | `site/en/contextualized-representations.qmd`; `site/fr/contextualized-representations.qmd` | [LinkedIn article, *Embeddings: The Bridge Between Tokens and Context*](https://www.linkedin.com/pulse/embeddings-bridge-between-tokens-context-rushang-chauhan-oqpzf/); the current Quarto pages link to the article but do not embed its LinkedIn CDN image. They embed project-local `contextualization-pipeline-{en,fr}.svg` illustrations instead. | **Current status: link-only; not a current embedded asset.** The historical CDN image's licence remains unverified, but that uncertainty does not apply to a currently embedded image because the current pages only link to the article. Preserve the bibliographic link and local illustrations unchanged. PR #161 records the earlier restoration history. |
| Catherine Arnett, tokenizer-fertility figure | `site/en/tokenizer-design-evaluation.qmd`; `site/fr/tokenizer-design-evaluation.qmd` | [Hugging Face article, *wHy DoNt YoU jUsT uSe ThE lLaMa ToKeNiZeR??*](https://huggingface.co/blog/catherinearnett/dangers-of-tokenizer-recycling); [exact image URL](https://cdn-uploads.huggingface.co/production/uploads/6384d424ac61472e5e92d403/yZnGPoBwKK4d19aCR7Ypo.png) | Source and creator are attributed. The community article does not display an explicit reuse licence for the exact image asset. Permission/licence remains unconfirmed. **Pending**; retained unchanged. |
| Petrov et al., tokenization-length/runtime figure | `site/en/tokenizer-design-evaluation.qmd`; `site/fr/tokenizer-design-evaluation.qmd` | [Paper/source page](https://www.adelbibi.com/publication/langugage_unfairness_tokenizers/); [exact image URL](https://www.adelbibi.com/publication/langugage_unfairness_tokenizers/featured_hu3a085884cc9c15c3954ff8e09a76a4a3_251753_720x2500_fit_q75_h2_lanczos.webp) | The author's page identifies the work as CC BY-NC-ND 4.0. The precise asset's coverage by that licence, rights-holder, and compatibility with this site's actual embedding/hosting context still require verification. Do not infer that the licence automatically prohibits unchanged embedding, or that attribution alone clears it. **Pending assessment**; retained unchanged. |
| Hugging Face tokenizer-pipeline diagram | `site/en/tokenizer-design-evaluation.qmd`; `site/fr/tokenizer-design-evaluation.qmd`; `site/en/tokenization-strategies.qmd`; `site/fr/tokenization-strategies.qmd` | [Hugging Face course page](https://huggingface.co/docs/course/chapter6/8); [exact SVG asset](https://huggingface.co/datasets/huggingface-course/documentation-images/resolve/main/en/chapter6/tokenization_pipeline.svg) | The source dataset repository [declares Apache-2.0](https://huggingface.co/datasets/huggingface-course/documentation-images/blob/main/README.md). This is useful repository-level evidence, but verify that the exact file is covered by that licence and that contributor provenance/attribution conditions are satisfied. **Provisionally identified as Apache-2.0; exact-file scope check pending**. Retained unchanged. |

### Remote image links that are not currently embedded

The following source illustrations are linked as optional external reading references. They are not copied into the repository or embedded as local/remote images because exact asset URLs, visual contents and reuse permissions could not be verified during the source scans:

- Neha KK, [*Understanding Queries, Keys and Values in Transformers*](https://medium.com/@nkk18072004/understanding-queries-keys-and-values-in-transformers-149ed07c9f8b). The indexed article text exposes three captioned in-body figure placements (self-attention; linear projections; scaled dot-product attention) and one additional uncaptioned image placeholder. Direct page retrieval returned a cache miss; no exact image URL or bytes were available. Cover/hero media, creator, visual composition and reuse rights are unresolved. **Status: link-only; four in-body slots inventoried from indexed text, none visually inspected.**
- Nishanthan K, [*How Query, Key, and Value (QKV) Work in Transformers*](https://nishanthan-k.medium.com/how-query-key-and-value-qkv-work-in-transformers-1274bfa14ea8), author-controlled Medium mirror of the [DEV Community article](https://dev.to/nishanthan-k/how-query-key-and-value-qkv-work-in-transformers-199a). The Medium profile index lists two image entries under this article title, but neither the exact asset URL nor the original image bytes were available. **Status: linked-only; visual inspection and reuse rights pending.**


These are source links rather than current image embeds in the course pages and must not be counted as embedded assets. Some appear in `site/references.qmd`; others are linked from the relevant concept lesson:

- Jay Alammar, [GPT-2 transformer block image](https://jalammar.github.io/images/gpt2/gpt2-transformer-block-vectors-2.png).
- Jay Alammar, [GPT-2 masked-attention dataset image](https://jalammar.github.io/images/gpt2/transformer-decoder-attention-mask-dataset.png).
- 3Blue1Brown, [attention still image](https://storage.googleapis.com/3blue1brown-website-bucket/lessons/2024/gpt/attent.jpg).

The references page links to the original sources and records that these images are not currently integrated into the chapter. Their rights still matter if a future change embeds or copies them.

## Local visual assets under `site/images/`

The original 2026-10-30 source-level scan found 32 SVG files; a recursive enumeration on 2026-11-12 found 56. Both counts are historical. The table below preserves the source-reference mapping established during that phase; it is not an exhaustive register of the current 126-file repository inventory. Later additions are recorded in dated sections below, but a complete 126-path reconciliation remains open under #156. “Project-managed” describes repository location, not a verified legal licence. Authorship and reuse terms must be assessed against the per-file evidence recorded below.

| File(s) | Referenced from | Initial classification |
|---|---|---|
| `attention-calculation-flow-en.svg`, `attention-calculation-flow.svg` | EN/FR `scaled-dot-product-attention.qmd` and `transformer.qmd` | Project-managed SVG pair; 2026-12-10 refinement aligns scores (violet), normalized weights (green-teal) and output (orange) with the established attention-matrix palette; authorship/history and licence still require their existing verification |
| `attention-vs-mlp-en.svg`, `attention-vs-mlp.svg` | EN/FR `transformer.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `bpe-merges-en.svg`, `bpe-merges-fr.svg` | No reference found in the scanned Quarto source files | Present but currently unreferenced; retain files and investigate intended use/provenance |
| `causal-attention-mask.svg` | EN/FR `causal-masking.qmd` | Project-managed SVG; verify authorship/history and licence |
| `contextualized-embeddings-en.svg`, `contextualized-embeddings-fr.svg` | EN/FR `contextualized-representations.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `cross-entropy-target-probability.svg`, `cross-entropy-target-probability-fr.svg` | EN/FR `cross-entropy.qmd` | Project-managed SVG pair; described as original in `site/references.qmd`; verify authorship/history and licence |
| `embedding-space-en.svg`, `embedding-space-fr.svg` | EN/FR `embedding-space.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `gpt-data-flow-en.svg`, `gpt-data-flow.svg` | EN/FR `transformer.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `llm-generation-process-en.svg`, `llm-generation-process-fr.svg` | EN/FR `llm-overview.qmd` | Project-managed SVG pair added after the 2026-10-30 snapshot; registered during the #156 reconciliation of 2026-11-05. The EN variant shipped as a partial translation; its remaining French labels were completed in the same PR. Authorship/history and licence to verify like the other local SVGs |
| `math-training-pipeline.svg` | EN/FR `mathematical-foundations.qmd` | Project-managed SVG; described as original in `site/references.qmd`; verify authorship/history and licence |
| `positional-info-insertion-en.svg`, `positional-info-insertion-fr.svg` | EN/FR `positional-encoding.qmd` | Project-managed SVG pair; original diagrams added with the RoPE relocation in PR #255; verify authorship/history and licence |
| `queries-keys-values-en.svg`, `queries-keys-values.svg`, `queries-keys-values-en-mobile.svg`, `queries-keys-values-mobile.svg` | EN/FR `queries-keys-values.qmd` | Project-managed desktop/mobile SVGs; the mobile variants are selected by responsive `picture` sources; owner-authored PR #1034 explicitly describes independently authored mobile diagrams; asset-level licence remains undeclared |
| `attention-matrices-en.svg`, `attention-matrices.svg`, `attention-matrices-en-mobile.svg`, `attention-matrices-mobile.svg` | EN/FR `queries-keys-values.qmd` | New desktop/mobile matrix figures for scores, normalized attention weights and output; owner-authored PR #1038 explicitly describes the artwork as independently authored; asset-level licence remains undeclared |
| `entropy-distributions-en.svg`, `entropy-distributions-fr.svg` | EN/FR `entropy.qmd` | Bilingual distribution-comparison figures added by PR #1126; project-managed SVG pair; verify authorship/history and licence |
| `logits-common-shift-en.svg`, `logits-common-shift-fr.svg` | EN/FR `logits.qmd` | Bilingual common-shift/softmax-invariance figures added by PR #1118; project-managed SVG pair; verify authorship/history and licence |
| `probability-decoding-flow-en.svg`, `probability-decoding-flow-fr.svg` | EN/FR `probabilities.qmd` | Bilingual logits-to-selection pipeline figures added by PR #1119; project-managed SVG pair; verify authorship/history and licence |
| `training-loop-visual-en.svg`, `training-loop-visual-en-mobile.svg`, `training-loop-visual-fr.svg`, `training-loop-visual-fr-mobile.svg` | EN/FR `training-loop.qmd` | New bilingual desktop/mobile diagrams showing the optimizer update path and separate validation-only path; created as original LLM Lab teaching schematics in PR #1143; owner provenance confirmation and asset-level licence remain pending |

| `dense-vs-sparse.svg`, `io-aware-tiling.svg`, `online-softmax.svg` | EN/FR `scaled-dot-product-attention.qmd` | Three original explanatory schematics added in PR #1108: IO-aware tiling, online-softmax state merging, and dense-versus-sparse connectivity. The PR explicitly says no third-party figure was copied. Asset-level licence remains undeclared. |
| `optimizer-comparison-en.svg`, `optimizer-comparison-en-mobile.svg`, `optimizer-comparison-fr.svg`, `optimizer-comparison-fr-mobile.svg` | EN/FR `training-loop.qmd` | Original bilingual desktop/mobile diagrams added in PR #1179, comparing SGD, Newton and Adam/AdamW. The PR explicitly states no source image was copied. Asset-level licence remains undeclared. |
| `positional-entry-points-en.svg`, `positional-entry-points-fr.svg` | EN/FR `rope.qmd` | Original bilingual diagrams added in PR #1152, comparing absolute input addition, Q/K RoPE and score-level relative bias. The PR identifies these as original project diagrams. Asset-level licence remains undeclared. |
| `retrieval-architectures-en.svg`, `retrieval-architectures-fr.svg` | EN/FR `cosine-similarity.qmd` and `rag-memory-boundaries.qmd` | Original bilingual diagrams added in PR #1171, comparing bi-encoder, cross-encoder and late-interaction retrieval. The PR identifies these as original project diagrams. Asset-level licence remains undeclared. |
| `contextualization-pipeline-en.svg`, `contextualization-pipeline-fr.svg` | EN/FR `contextualized-representations.qmd` | New bilingual pipeline figures added after the previous 38-file inventory; provenance and asset-level licence confirmation pending |
| `embedding-lookup-en.svg`, `embedding-lookup-fr.svg` | EN/FR `embedding-space.qmd` | New bilingual lookup figures illustrating token ID → embedding-table row → vector; owner-authored PR #915 describes purpose-built diagrams; asset-level licence remains undeclared |
| `llm-shared-prediction-uses-en.svg`, `llm-shared-prediction-uses-en-mobile.svg`, `llm-shared-prediction-uses-fr.svg`, `llm-shared-prediction-uses-fr-mobile.svg` | EN/FR `llm-overview.qmd` | New bilingual desktop/mobile figures for generation, scoring and training uses of the predictive distribution; owner-authored PR #782 describes a purpose-built visual; asset-level licence remains undeclared |
| `sinusoidal-position-matrix-en.svg`, `sinusoidal-position-matrix-fr.svg` | EN/FR `sinusoidal-positional-encoding.qmd` | New bilingual heatmaps for sinusoidal positional-encoding values; owner-authored PR #917 describes original bilingual heatmaps; asset-level licence remains undeclared |
| `transformer-stack-en.svg`, `transformer-stack-fr.svg` | EN/FR `transformer.qmd` | New bilingual architecture figures for the decoder-only GPT stack and a pre-LN Transformer block; provenance and asset-level licence confirmation pending |
| `rope-en.svg`, `rope-fr.svg` | EN/FR `positional-encoding.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `softmax-axis-comparison-en.svg`, `softmax-axis-comparison-fr.svg` | EN/FR `tensors.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `transformer-attention-architectures-fr.svg`, `transformer-attention-architectures.svg` | FR/EN `transformer-architectures.qmd` | Project-managed SVG pair (FR variant added in the #317 pilot review); verify authorship/history and licence |
| `tensors-en.svg`, `tensors-fr.svg` | EN/FR `tensors.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `token-embedding-matrix-en.svg`, `token-embedding-matrix-fr.svg` | No reference found in the scanned Quarto source files | Present but currently unreferenced; retain files and investigate intended use/provenance |
| `tokenization-language-cost.svg`, `tokenization-language-cost-fr.svg` | EN/FR `text-data.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `tokenizer-evaluation-dimensions.svg`, `tokenizer-evaluation-dimensions-fr.svg` | EN/FR `tokenization-strategies.qmd` | Project-managed SVG pair; verify authorship/history and licence |
| `unicode-utf8-tokenization-en.svg`, `unicode-utf8-tokenization-fr.svg` | EN/FR `unicode-text.qmd` | Project-managed SVG pair; verify authorship/history and licence |

## Audit method and limitations

The initial inventory was produced by:
1. Enumerating repository files under `site/` and `site/images/`.
2. Scanning the EN/FR Quarto source files for Markdown image references and remote image URLs.
3. Matching local SVG references to the 32 files in `site/images/`.
4. Separating embedded images from linked-only visual resources in `site/references.qmd`.

Not yet completed:
- inspect every SVG's embedded metadata, creation history, and contributor provenance;
- verify exact licence/permission evidence for each of the four external embeds;
- inspect external source terms and any relevant platform/CDN terms;
- verify all assets in the rendered HTML/DOM, including any future HTML/JS-generated images;
- confirm remote asset availability and actual rendering in desktop/mobile browsers;
- resolve the repository's missing licence declaration and define a policy for original project assets.

Do not mark this register complete until these checks have evidence recorded for each asset. Update it when figures are added, moved, replaced, or removed; record changes and rationale in the associated PR and #156.


## Local SVG source inspection — 2026-10-30

A direct source inspection was completed for all 32 files listed above (32/32 fetched from the repository default branch). The checks covered SVG root declarations and dimensions, XML/SVG metadata elements, comments, embedded raster images, `foreignObject`, scripts, and explicit external HTTP(S) references in `href`/`xlink:href`.

Findings:

- No SVG in this 32-file set contains an explicit `<metadata>` block or XML comment identifying an author, creator, source, copyright holder, or licence.
- No SVG contains an embedded `<image>`, `<foreignObject>`, or `<script>` element.
- No explicit external HTTP(S) `href` or `xlink:href` was found.
- The files are predominantly hand-authored SVG markup with accessible `title`/`desc` labels and vector elements. This is a description of file structure, not proof of authorship.
- Consequently, the SVG source itself does not currently provide enough provenance to establish who created each diagram or whether any underlying visual design was adapted from another source. The absence of metadata is not evidence of original authorship or a particular licence.

### Git history evidence and limitation

A repository commit search for `path:site/images` surfaced commit `c37b04483f0f6f1ae75fe767622068e445ca1d51` (21 October 2026), whose GitHub commit metadata identifies `JM-Brun` as the author. However, the returned commit is a broad site-organization commit and its exposed file list does not establish the introduction history of every SVG. The earlier directory-level history observation that commits were authored by the repository owner is likewise not asset-level proof of original creation or exclusive rights.

**Status for all 32 local SVGs: provenance/licence unresolved.** No files were modified, removed, replaced, hidden, or disabled. The two unreferenced pairs remain preserved. Next evidence required: per-file introduction commit and diff, any source/design notes outside the SVG, and confirmation from the project owner of authorship or adaptation history. Only then can the project-owned licence decision in #163 be made responsibly.


## External figure licence evidence — focused follow-up, 2026-10-30

This section records additional source-level evidence. It does not constitute legal advice or resolve whether every embedded asset is covered by the identified site/repository terms.

### Petrov et al. — CC BY-NC-ND 4.0

The author's publication page identifies *Language Model Tokenizers Introduce Unfairness Between Languages* (NeurIPS 2023) and displays CC BY-NC-ND 4.0 in its page footer. The exact image URL used by this site is the page's featured WebP asset.

The official Creative Commons deed states that CC BY-NC-ND 4.0 permits copying and redistribution in any medium or format for non-commercial purposes, subject to attribution; it does not permit public sharing of adapted material. The legal code allows technical format modifications necessary to exercise the licence, but does not remove the NonCommercial condition. The current LLM Lab pages describe the figure as embedded unchanged and link to the source. Their attribution does not currently include a direct link to the CC licence.

**Assessment:** the source-page licence is materially more informative than a generic rights-unknown status, but two questions remain open: (1) whether the featured image itself is within the material licensed under the page's CC notice and who holds the relevant rights; and (2) whether the project's public use meets the licence's NonCommercial condition. Do not infer an answer from the educational subject matter or the absence of monetisation information. Keep the image unchanged and escalate these questions for rights-holder/project-owner confirmation. If asset-level coverage is confirmed, update the attribution to include a direct licence link and any required notices.

Evidence:
- [Author's publication page](https://www.adelbibi.com/publication/langugage_unfairness_tokenizers/)
- [Exact featured image](https://www.adelbibi.com/publication/langugage_unfairness_tokenizers/featured_hu3a085884cc9c15c3954ff8e09a76a4a3_251753_720x2500_fit_q75_h2_lanczos.webp)
- [Official CC BY-NC-ND 4.0 deed](https://creativecommons.org/licenses/by-nc-nd/4.0/)
- [Official CC BY-NC-ND 4.0 legal code](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en)

### Hugging Face tokenizer-pipeline SVG — Apache-2.0 repository evidence

The exact remote path used by LLM Lab is `en/chapter6/tokenization_pipeline.svg` in the Hugging Face dataset repository `huggingface-course/documentation-images`. Its repository README declares Apache-2.0. The Hugging Face course repository's contribution instructions also direct course authors to place course images in this documentation-images repository and use this path pattern. This corroborates that the asset is intended to be distributed as part of the course image repository.

The repository-level licence is therefore stronger evidence than a licence inferred only from the course page. However, the exact file's history/blame and any file-specific third-party notices or exclusions have not yet been inspected. The asset itself has no local copy or embedded metadata in LLM Lab; the current pages load it remotely and cite the course page.

**Assessment:** provisionally Apache-2.0 at repository level; verify exact-file provenance and notices before marking the asset fully cleared. Preserve the current remote embed unchanged.

Evidence:
- [Exact asset URL](https://huggingface.co/datasets/huggingface-course/documentation-images/resolve/main/en/chapter6/tokenization_pipeline.svg)
- [Dataset repository README](https://huggingface.co/datasets/huggingface-course/documentation-images/blob/main/README.md)
- [Hugging Face course contribution instructions](https://github.com/huggingface/course)

### Catherine Arnett and Rushang Chauhan

The inspected article pages still provide source attribution but no explicit reuse licence for the exact embedded image assets. No permission has been obtained or established in this follow-up. Both remain **unclear/pending**; keep them in place and unchanged. A permission request may be considered as a separate project-owner action; none has been sent.

### Current external-asset status

| Asset | Evidence level | Remaining check |
|---|---|---|
| Rushang Chauhan | Source identified; no explicit asset reuse licence found | Rights-holder permission/licence |
| Catherine Arnett | Source article and exact CDN image identified; no explicit asset reuse licence found | Rights-holder permission/licence |
| Petrov et al. | Source page displays CC BY-NC-ND 4.0; exact featured image identified | Confirm image coverage, rights holder, NonCommercial applicability, and complete attribution |
| Hugging Face pipeline | Exact repository path identified; dataset repository declares Apache-2.0 | Confirm exact-file history and any file-specific notices/exclusions |

No image was removed, replaced, hidden, disabled, copied locally, or modified during this follow-up.


## Local SVG Git provenance — 2026-10-30 follow-up

A per-path GitHub commit-history investigation was performed for the 32 unique SVG paths in the inventory. The commit records below are commits that touch one or more of those paths; repeated paths across commits reflect later edits, not additional assets.

| Commit | SVG paths recorded in the commit |
|---|---|
| [`1eba5b8`](https://github.com/JM-Brun/llm-lab/commit/1eba5b8d69471b35fcc99488b1bbc9e62de14f66) | `attention-calculation-flow.svg`, `attention-vs-mlp.svg`, `embedding-space-fr.svg`, `gpt-data-flow.svg`, `queries-keys-values.svg`, `rope-fr.svg`, `tensors-fr.svg` |
| [`1a52a8e`](https://github.com/JM-Brun/llm-lab/commit/1a52a8eb3256464537dbec49f89de832ccbaaa01) | `cross-entropy-target-probability-fr.svg`, `cross-entropy-target-probability.svg` |
| [`787581b`](https://github.com/JM-Brun/llm-lab/commit/787581b5402d006558314891f3c7e7f52ddfd39d) | `bpe-merges-en.svg`, `bpe-merges-fr.svg`, `tokenization-language-cost.svg` |
| [`f43db86`](https://github.com/JM-Brun/llm-lab/commit/f43db862f7b1773cc3b56072e388e589b55bb1c8) | `causal-attention-mask.svg` |
| [`bff079f`](https://github.com/JM-Brun/llm-lab/commit/bff079f0fe14c5cb52e470e2c6ff04cc2d99defc) | `math-training-pipeline.svg` |
| [`f215226`](https://github.com/JM-Brun/llm-lab/commit/f215226bf995ab32d41fddf6a20e50979049cb96) | `tensors-en.svg` |
| [`1d23717`](https://github.com/JM-Brun/llm-lab/commit/1d23717bd9dfa73bc55c6b3607b63a9aeb8dad18) | `queries-keys-values-en.svg` |
| [`415f106`](https://github.com/JM-Brun/llm-lab/commit/415f106a10bddbd62a6c259c01ba2e44cf8176be) | `attention-calculation-flow-en.svg`, `attention-calculation-flow.svg` |
| [`c919373`](https://github.com/JM-Brun/llm-lab/commit/c9193738286b8655dd0ed129a62732ee156ab9b1) | `attention-vs-mlp-en.svg`, `gpt-data-flow-en.svg` |
| [`94cfcb1`](https://github.com/JM-Brun/llm-lab/commit/94cfcb1dae959776bc9d16cc016f9e4957f82f35) | `token-embedding-matrix-en.svg`, `token-embedding-matrix-fr.svg` |
| [`06f0d77`](https://github.com/JM-Brun/llm-lab/commit/06f0d77f7f39e0031101d28e73d720b32e16e6f0) | `tokenization-language-cost-fr.svg`, `tokenization-language-cost.svg` |
| [`9a98f09`](https://github.com/JM-Brun/llm-lab/commit/9a98f0905e126b2e4d6d038920303a6735545663) | `tokenizer-evaluation-dimensions-fr.svg`, `tokenizer-evaluation-dimensions.svg` |
| [`a6cc348`](https://github.com/JM-Brun/llm-lab/commit/a6cc348ad1995a1fd11a530e37210a7966f3d24e) | `embedding-space-en.svg` |
| [`437b869`](https://github.com/JM-Brun/llm-lab/commit/437b8699751fe272aaf19f6580c6d1bca84e01ff) | `contextualized-embeddings-en.svg`, `contextualized-embeddings-fr.svg`, `unicode-utf8-tokenization-en.svg`, `unicode-utf8-tokenization-fr.svg` |
| [`2c61357`](https://github.com/JM-Brun/llm-lab/commit/2c613573d9878e8a55b3334a8cb868b44e1ac44a) | `rope-en.svg` |
| [`5cbfcfa`](https://github.com/JM-Brun/llm-lab/commit/5cbfcfaed446da2de5ebf4c01b438a4c654b300a) | `softmax-axis-comparison-en.svg`, `softmax-axis-comparison-fr.svg` |

The GitHub commit API attributes these path-changing commits to the `JM-Brun` account. This provides useful repository-level provenance: the recorded changes were committed through the project owner's account. It does **not**, by itself, establish that every diagram was drawn from scratch by the account owner, that no third-party visual design was adapted, or that the account owner holds all relevant rights. Commit attribution is not a substitute for the author's confirmation of creation/adaptation history.

**Updated assessment:** Git history is no longer wholly missing for the local assets. There is a path-level audit trail for the 32 unique SVGs, but authorship and third-party adaptation status still require owner confirmation. Keep the existing status as **provenance partly evidenced; authorship/licence not yet confirmed**. No asset files were modified.

### Hugging Face tokenizer-pipeline SVG — exact-file history

The exact upstream path `en/chapter6/tokenization_pipeline.svg` appears in commit [`07e86fc`](https://huggingface.co/datasets/huggingface-course/documentation-images/commit/07e86fc4f13286402333e65c52b7d9e8ea1293ea), titled “More svg files”, dated 19 March 2022 and attributed by the dataset UI to `mishig` (Hugging Face Staff). The commit records the SVG as added alongside a dark variant and the deletion of a PNG version; the page reports the SVG's Git LFS remote size as 50.3 kB. The dataset card declares Apache-2.0.

This closes the previously noted exact-path history gap at the repository level. It does not independently identify the original illustrator or rule out third-party components. **Status: repository-level Apache-2.0 evidence and exact path history established; underlying creator/third-party notices not independently confirmed.** Retain the current attribution and remote embed unchanged.

Evidence:
- [Exact upstream commit](https://huggingface.co/datasets/huggingface-course/documentation-images/commit/07e86fc4f13286402333e65c52b7d9e8ea1293ea)
- [Dataset repository and declared Apache-2.0 licence](https://huggingface.co/datasets/huggingface-course/documentation-images/tree/main)
- [Hugging Face course contribution instructions for image placement](https://github.com/huggingface/course)

No local or external illustration was removed, replaced, hidden, disabled, copied locally, or modified during this follow-up.


## Reconciliation and owner decisions — 2026-11-06

### Page-reference reconciliation

The three external research/pipeline figures (Catherine Arnett's fertility figure, the Petrov et al. length/runtime figure, and the Hugging Face tokenizer-pipeline SVG) moved from the concept lesson to the deep dive `site/en/tokenizer-design-evaluation.qmd` and `site/fr/tokenizer-design-evaluation.qmd`; the concept lesson `tokenization-strategies.qmd` keeps only legacy section anchors. The table above is corrected accordingly; the asset URLs are unchanged. The Rushang Chauhan article is currently linked from `contextualized-representations.qmd` EN/FR; its LinkedIn CDN cover image is not embedded in the current sources. The local `contextualization-pipeline-{en,fr}.svg` diagrams are the embedded figures on those pages.

The rendered-DOM enumeration requested in the workflow remains limited: the published pages could not be fetched for a rendered-asset crawl during this session, so the source-level inventory remains the basis. The CI Quarto render and browser audit continue to validate the rendered pages on every pull request.

### Owner decisions (recorded 2026-11-06)

1. **Local SVGs (32 files):** the project owner confirmed that the local diagrams under `site/images/` are original project creations, drawn for this repository, with no adaptation of third-party visual designs. Combined with the per-path Git history above, the authorship question raised by the 2026-10-30 source inspection is resolved; the remaining step is the explicit asset-level licence declaration tracked in #163.
2. **External embeds:** the project owner decided that, where a documented licence search has been performed and recorded (as in this register), source citation on the embedding page is considered sufficient for the current unchanged, linked embedding. No permission requests will be sent at this stage. The evidence rows above remain the record of each search; any future change of use (copying, modification, redistribution) still requires re-assessment.
3. **Petrov et al. figure:** the attribution on both language pages now links the declared licence (CC BY-NC-ND 4.0) directly, completing the attribution improvement recorded in the 2026-10-30 follow-up. The NonCommercial applicability question remains documented above; under the owner decision above, the unchanged educational embed with citation is retained.

No illustration was removed, replaced, hidden, disabled, copied locally, or modified during this reconciliation.


## Current local SVG inventory and confirmation scope — 2026-11-08

The original source-level inventory and inspection above are a dated baseline, not a count of the current directory. A fresh recursive Git tree check on 2026-11-08 finds **38 local SVG files** under `site/images/`, all represented in the table above.

The original 2026-10-30 inventory covered 32 files. The owner confirmation recorded on 2026-11-06 explicitly confirms the original 32 SVGs as project-created and not adapted from third-party visual designs. Six additional SVG files were introduced after that baseline:

| Additional file | Introduction / follow-up evidence |
|---|---|
| `positional-info-insertion-en.svg` | Added with the bilingual RoPE relocation in [PR #255](https://github.com/JM-Brun/llm-lab/pull/255). |
| `positional-info-insertion-fr.svg` | Added with the bilingual RoPE relocation in [PR #255](https://github.com/JM-Brun/llm-lab/pull/255). |
| `transformer-attention-architectures.svg` | Added with the architecture diagrams in [PR #349](https://github.com/JM-Brun/llm-lab/pull/349). |
| `transformer-attention-architectures-fr.svg` | Added as the French-language counterpart in [PR #549](https://github.com/JM-Brun/llm-lab/pull/549). |
| `llm-generation-process-en.svg` | Added in the generation-process work and registered/translated in [PR #557](https://github.com/JM-Brun/llm-lab/pull/557). |
| `llm-generation-process-fr.svg` | French counterpart from the same generation-process work; the pair was registered in [PR #557](https://github.com/JM-Brun/llm-lab/pull/557). |

The existing owner confirmation does **not unambiguously state that these six later additions are included**. Repository commit attribution alone is not treated as a substitute for that explicit confirmation. Therefore:

- **38** SVG files are present and registered;
- **32** are within the explicitly recorded owner confirmation;
- **6** later additions require a narrow owner confirmation of original creation and absence of third-party adaptation;
- **all 38** remain excluded from the project code/prose licence until an asset-level licence is separately and explicitly declared under #163.

This is a provenance-scope clarification only. No image, SVG, licence term, or attribution was changed. Do not remove or replace any asset as a result of this inventory update.


## Local SVG provenance reconciliation — 2026-11-09

This section supersedes the provisional provenance status in the 2026-11-08 six-file reconciliation and the earlier statement that the six additions still required a separate owner confirmation. The evidence is based on owner-authored PR descriptions and the explicit owner confirmation already recorded in #156.

### Existing 32-file baseline

The owner confirmation recorded in [#156](https://github.com/JM-Brun/llm-lab/issues/156) and integrated through [PR #573](https://github.com/JM-Brun/llm-lab/pull/573) states that the original 32 local SVGs are project-created diagrams, drawn for this repository, with no adaptation of third-party visual designs. This confirmation is a provenance statement, not an asset-level licence.

### Six additions after the 2026-10-30 baseline

| Files | Creation / adaptation evidence | Provenance assessment |
|---|---|---|
| `positional-info-insertion-en.svg`, `positional-info-insertion-fr.svg` | [PR #255](https://github.com/JM-Brun/llm-lab/pull/255) describes both as original diagrams created for the project and adds both files. | Owner-authored creation declaration covers this exact pair. |
| `transformer-attention-architectures.svg` | [PR #349](https://github.com/JM-Brun/llm-lab/pull/349) describes the architecture comparison SVG as an original project diagram and adds the English source. | Owner-authored creation declaration covers the source diagram. |
| `transformer-attention-architectures-fr.svg` | [PR #549](https://github.com/JM-Brun/llm-lab/pull/549) describes this file as a project-authored French translation of the existing project-managed diagram, preserving its geometry, colours, layout, and accessible title/description. The source diagram is covered by PR #349 above. | Owner-authored adaptation declaration covers the translation; provenance follows the original project diagram. |
| `llm-generation-process-en.svg`, `llm-generation-process-fr.svg` | [PR #276](https://github.com/JM-Brun/llm-lab/pull/276) describes both as original vector illustrations created for the project, with no figures reused. [PR #557](https://github.com/JM-Brun/llm-lab/pull/557) later corrects the remaining French labels in the English variant; it does not introduce a new source illustration. | Owner-authored creation declaration covers the pair; the later translation correction does not change its provenance. |

The PR descriptions above were authored by the repository owner and identify the exact files or source/translation relationship. They provide the targeted confirmation missing from the earlier reconciliation; this is stronger evidence than commit-account attribution alone.

### Source-level checks on the six additions

All six current SVG files were fetched from `main` and inspected on 2026-11-09. The checks covered SVG root/title/description, metadata and comments, embedded `image`, `foreignObject` and `script` elements, and explicit external HTTP(S) references in `href`/`xlink:href`.

- All six contain accessible `title` and `desc` elements.
- None contains an explicit `metadata` block, embedded raster `image`, `foreignObject`, or `script` element.
- None contains an explicit external HTTP(S) `href` or `xlink:href`.
- One file contains an SVG source comment; it does not identify a third-party source or rights holder.

These structural checks do not independently prove authorship; the provenance assessment rests on the owner-authored PR declarations and the existing #156 confirmation.

### Current local SVG status

- **38/38 local SVGs:** project-origin provenance is confirmed by the owner (32 via #156/#573; six via the exact PR declarations above).
- **38/38 local SVGs:** still excluded from the MIT code / CC BY-SA prose grants in `LICENSE.md`.
- **Asset-level licence:** not selected or applied. A separate explicit owner decision remains necessary before adding an asset licence or changing the licence boundary.

No SVG content, attribution, page reference, or licence was changed by this reconciliation. Preserve all existing assets unchanged unless a separate, explicit decision authorizes a specific change.


## Current local SVG inventory reconciliation — 2026-11-12

A fresh recursive GitHub directory enumeration of `site/images/` on 2026-11-12 finds **56 SVG files**, compared with the 38-file inventory reconciled on 2026-11-09. The current directory listing was enumerated directly (not inferred from the older register). The 18 additions are now represented in the table above and matched to their current bilingual Quarto source references:

| Added files since the 38-file baseline | Current embedded page(s) |
|---|---|
| `attention-matrices-en.svg`, `attention-matrices.svg`, `attention-matrices-en-mobile.svg`, `attention-matrices-mobile.svg` | EN/FR `queries-keys-values.qmd` |
| `contextualization-pipeline-en.svg`, `contextualization-pipeline-fr.svg` | EN/FR `contextualized-representations.qmd` |
| `embedding-lookup-en.svg`, `embedding-lookup-fr.svg` | EN/FR `embedding-space.qmd` |
| `llm-shared-prediction-uses-en.svg`, `llm-shared-prediction-uses-en-mobile.svg`, `llm-shared-prediction-uses-fr.svg`, `llm-shared-prediction-uses-fr-mobile.svg` | EN/FR `llm-overview.qmd` |
| `sinusoidal-position-matrix-en.svg`, `sinusoidal-position-matrix-fr.svg` | EN/FR `sinusoidal-positional-encoding.qmd` |
| `transformer-stack-en.svg`, `transformer-stack-fr.svg` | EN/FR `transformer.qmd` |
| `queries-keys-values-en-mobile.svg`, `queries-keys-values-mobile.svg` | EN/FR `queries-keys-values.qmd` |

The previous 38-file provenance reconciliation remains valid only for the 38 files it explicitly covered. It must not be silently generalized to the 18 later additions:

- **38/56:** owner-confirmed project-origin provenance under the evidence recorded in the 2026-11-09 reconciliation.
- **14/56:** newly enumerated assets with explicit owner-authored creation declarations in PRs #782, #915, #917, #1034 and #1038; provenance is evidenced, but no asset-level licence is declared.\n- **4/56:** the two contextualization-pipeline SVGs (#876) and two Transformer-stack SVGs (#857) have owner-authored introduction commits, but their PR descriptions do not explicitly confirm original creation or absence of third-party adaptation; keep this narrow provenance question open.
- **56/56:** excluded from the MIT code / CC BY-SA prose grants until an asset-level licence is separately and explicitly declared under #163.
- **Third-party embedded images:** remain separately assessed in the external-asset section; this local SVG count does not include remote image assets.

The 18-file addition set was matched against the current EN/FR Quarto source files. This is a source-level reference check, not yet a rendered-DOM enumeration or legal clearance. The four responsive pairs are intentionally preserved; no asset was removed, replaced, hidden, or disabled. The SVG source and per-path history checks for the 18 additions remain the next bounded step.


### Provenance evidence for the 18 later additions

The per-path commit history and the merged PR descriptions were checked for the 18 files added after the 2026-11-09 38-file baseline:

| Files | Owner-authored evidence | Assessment |
|---|---|---|
| `attention-matrices-en.svg`, `attention-matrices.svg`, `attention-matrices-en-mobile.svg`, `attention-matrices-mobile.svg` | [PR #1038](https://github.com/JM-Brun/llm-lab/pull/1038) explicitly describes the new matrix figure as independently authored. | Project-origin provenance confirmed by exact-file change and explicit declaration. |
| `queries-keys-values-en-mobile.svg`, `queries-keys-values-mobile.svg` | [PR #1034](https://github.com/JM-Brun/llm-lab/pull/1034) explicitly describes independently authored mobile diagrams. | Project-origin provenance confirmed by exact-file change and explicit declaration. |
| `embedding-lookup-en.svg`, `embedding-lookup-fr.svg` | [PR #915](https://github.com/JM-Brun/llm-lab/pull/915) describes purpose-built bilingual SVG diagrams and maps their content to the lesson. | Project-origin provenance evidenced by owner-authored declaration. |
| `llm-shared-prediction-uses-en.svg`, `llm-shared-prediction-uses-en-mobile.svg`, `llm-shared-prediction-uses-fr.svg`, `llm-shared-prediction-uses-fr-mobile.svg` | [PR #782](https://github.com/JM-Brun/llm-lab/pull/782) describes a purpose-built bilingual visual and its desktop/mobile compositions. | Project-origin provenance evidenced by owner-authored declaration. |
| `sinusoidal-position-matrix-en.svg`, `sinusoidal-position-matrix-fr.svg` | [PR #917](https://github.com/JM-Brun/llm-lab/pull/917) explicitly describes original bilingual heatmaps. | Project-origin provenance confirmed by owner-authored declaration. |
| `contextualization-pipeline-en.svg`, `contextualization-pipeline-fr.svg` | Added by [PR #876](https://github.com/JM-Brun/llm-lab/pull/876); the patch adds both files, but the PR description says existing diagrams were retained and does not explicitly attest to original creation/adaptation history. | **Pending narrow owner confirmation**; do not infer provenance solely from commit authorship. |
| `transformer-stack-en.svg`, `transformer-stack-fr.svg` | Added by [PR #857](https://github.com/JM-Brun/llm-lab/pull/857); the PR describes the new bilingual architecture figure but does not explicitly state whether it was drawn from scratch or adapted. | **Pending narrow owner confirmation**; do not infer provenance solely from commit authorship. |

A source-level structural inspection was also run on all 18 files on 2026-11-12. All have an SVG root, `title`, and `desc`; none contains an explicit `metadata` block, embedded raster `image`, `foreignObject`, `script`, or external HTTP(S) `href`/`xlink:href`. This is a source-pattern inspection, not a full XML parser validation and not evidence of authorship or permission.

### Updated current status

- **52/56:** project-origin provenance is supported by the prior owner confirmation for 38 files plus exact owner-authored PR declarations for 14 additions.
- **4/56:** two contextualization-pipeline and two Transformer-stack files still need explicit confirmation that they are original project artwork or identify any adapted source.
- **56/56:** remain excluded from the MIT code / CC BY-SA prose grants in `LICENSE.md`; no asset-level licence has been selected or applied.
- **18/18 later additions:** mapped to their current EN/FR Quarto embedding locations; this remains a source-level check, not a rendered-DOM inventory.

This reconciliation supersedes the 2026-11-09 statement that 38 files were the current complete directory inventory. It does not change any illustration, attribution, or licence term. Preserve all assets unchanged while the four provenance confirmations and asset-level licensing decision remain open.


## Current local SVG inventory reconciliation — 2026-11-16

The four new bilingual training-loop visuals introduced in PR #1143 bring the current `site/images/` inventory from **56 to 60 SVG files**. The new assets are referenced from the EN/FR `training-loop.qmd` pages using responsive desktop/mobile variants.

| Files | Current use | Provenance / licence status |
|---|---|---|
| `training-loop-visual-en.svg`, `training-loop-visual-en-mobile.svg`, `training-loop-visual-fr.svg`, `training-loop-visual-fr-mobile.svg` | EN/FR `training-loop.qmd` | Original LLM Lab teaching schematics created in this contribution from the existing page's documented training-loop mechanism and numerical example. No third-party diagram or image was used. This source/PR record is evidence of the contribution, but the repository's owner-confirmation rule in #156 still applies; mark owner provenance confirmation pending until explicitly ratified. No asset-level licence is declared. |

### Updated count and preservation status

- **60** local SVG files are currently present under `site/images/`.
- **52/60** retain the owner-confirmed project-origin evidence recorded in the 2026-11-12 reconciliation.
- **8/60** require a narrow owner provenance confirmation: the four previously pending contextualization-pipeline / Transformer-stack assets and the four new training-loop variants above.
- **60/60** remain excluded from the MIT code / CC BY-SA prose grants until an asset-level licence is separately and explicitly declared under #163.
- The four new files have SVG `title` and `desc` elements, no embedded raster, script, `foreignObject`, or external HTTP(S) references, and are paired with page-level alt text/captions. These source-pattern checks do not establish full XML conformance, rendered accessibility, owner provenance confirmation, or a licence.

No existing illustration was removed, replaced, hidden, or disabled. Preserve all assets unchanged while provenance and asset-level licensing remain unresolved.


## Generation timeline visuals — 2026-11-16

Four new bilingual responsive SVGs were added to the EN/FR `generation.qmd` pages. They visualize the page's existing worked examples rather than introduce new probabilities: prefill processes the known prompt positions together under a causal mask; the last prompt position supplies the first next-token distribution; incremental decode appends one selected token at a time; the loop stops on EOS, a length limit, or an application rule. The optional KV cache is explicitly an efficiency optimization, and parameters remain fixed throughout.

| Files | Current use | Provenance / licence status |
|---|---|---|
| `generation-prefill-decode-en.svg`, `generation-prefill-decode-en-mobile.svg`, `generation-prefill-decode-fr.svg`, `generation-prefill-decode-fr-mobile.svg` | EN/FR `generation.qmd` | Original LLM Lab teaching schematics created in this contribution from the page's documented prefill/decode distinction and running examples. No third-party diagram or image was used. This PR record is evidence of the contribution, but owner provenance confirmation under #156 remains pending until explicitly ratified. No asset-level licence is declared. |

### Updated count and preservation status

- **64** local SVG files are currently present under `site/images/`.
- **52/64** retain the owner-confirmed project-origin evidence recorded in the 2026-11-12 reconciliation.
- **12/64** require narrow owner provenance confirmation: the four previously pending contextualization-pipeline / Transformer-stack assets, the four training-loop variants from PR #1143, and these four generation variants.
- **64/64** remain excluded from the MIT code / CC BY-SA prose grants until an asset-level licence is separately and explicitly declared under #163.
- The new SVGs contain accessible `title` and `desc` elements, no embedded raster, script, `foreignObject`, or external HTTP(S) references, and are paired with page-level alt text and captions. These source checks do not establish rendered accessibility or owner confirmation.

No existing illustration was removed, replaced, hidden, or disabled. Preserve all assets unchanged while provenance and asset-level licensing remain unresolved.


## Recursive inventory reconciliation — 2026-11-18

A fresh recursive Git-tree enumeration of `main` finds **81 SVG files** under `site/images/`. The previous 64-file count was a dated 2026-11-16 snapshot and is superseded. Filename reconciliation found 11 current files not yet listed in this register; the four groups above map all 11 to their bilingual page sources and merged introduction PRs (#1108, #1152, #1171 and #1179).

All 11 newly reconciled files were inspected at source level: each has an SVG `title` and `desc`; none contains an embedded raster image, `foreignObject`, script, or external HTTP(S) href. This is a source-pattern inspection, not XML conformance, rendered accessibility, authorship proof beyond the cited contribution records, or a legal review.

- **81** local SVG files are present in the current recursive inventory.
- **81/81** remain outside the MIT code / CC BY-SA prose grants; no asset-level licence is declared by this reconciliation.
- The previous provenance ratio of 52/64 is retained only as a historical 2026-11-16 snapshot. Do not extrapolate it to the current 81-file inventory. The 11 newly reconciled files have contribution-level original-artwork declarations in their introduction PRs, but that does not grant an asset-level licence.
- The four earlier pending owner-provenance confirmations and the rendered-DOM audit of remote/responsive assets remain open.
- No illustration was removed, replaced, hidden, disabled or modified.

This update reconciles source references and repository inventory only. It does not close #156 or select a licence under #163.


## Current-source embed reconciliation — 2026-11-18

A direct read of the current `main` sources `site/en/contextualized-representations.qmd` and `site/fr/contextualized-representations.qmd` confirms that neither file contains a Rushang Chauhan CDN image embed. Each page embeds its project-local `contextualization-pipeline` SVG and links to the Rushang article as optional further reading. The previous register description of this item as a current external embed was stale. The article link and both local diagrams are retained unchanged; this is a classification correction, not an asset removal or replacement.

This is source-level evidence only. The site-wide rendered-DOM inventory remains outstanding: includes, generated HTML, CSS backgrounds, responsive `picture`/`srcset` selection, lazy-loaded images and network outcomes must still be checked on published EN/FR pages at desktop and mobile viewports. The current external-embed table should not be treated as complete until that pass is recorded.


## Understand route visual pilot — 2026-11-26

The source-level visual audit pilot adds 16 original bilingual responsive SVG assets across four core lessons. Each group has an English and French desktop figure plus a corresponding mobile figure. The detailed design decisions, exact placements, captions, caveats and outstanding validation are recorded in [the four-page visual audit](visual-audit-priority-pages-2026-11-26.md).

| Files | Current use | Provenance / licence status |
|---|---|---|
| `likelihood-en.svg`, `likelihood-en-mobile.svg`, `likelihood-fr.svg`, `likelihood-fr-mobile.svg` | EN/FR `likelihood.qmd` / `vraisemblance.qmd` | Original project-authored conditional-scoring trace based on the page's existing illustrative probabilities and chain-rule explanation. No external artwork copied. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `loss-en.svg`, `loss-en-mobile.svg`, `loss-fr.svg`, `loss-fr-mobile.svg` | EN/FR `loss.qmd` | Original project-authored comparison of causal visibility and target-loss inclusion masks, using an illustrative ignored PAD target. No external artwork copied. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `gradients-en.svg`, `gradients-en-mobile.svg`, `gradients-fr.svg`, `gradients-fr-mobile.svg` | EN/FR `gradients.qmd` | Original project-authored forward/backward computation and optimizer-separation schematic. No external artwork copied. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `context-engineering-en.svg`, `context-engineering-en-mobile.svg`, `context-engineering-fr.svg`, `context-engineering-fr-mobile.svg` | EN/FR `context-engineering.qmd` | Original project-authored system-source → selected input → position-access diagram based on the page's three context levels. No external artwork copied. Owner provenance confirmation remains pending; no asset-level licence declared. |

All 16 files were authored in this contribution and include SVG `title` and `desc` elements. The pages provide separate alt text and captions and select mobile variants through responsive `picture` elements. These are source-level checks only: XML conformance, Quarto rendering, browser display, responsive legibility, accessibility-tree behavior, owner confirmation and asset-level licensing remain unverified. Do not count this pilot as completion of the route-wide rendered-DOM inventory or as closure of #156 / #163.


## Understand route visual pilot — tokenization, position and attention — 2026-11-26

The second source-level pilot reviews the EN/FR tokenization, positional-encoding, scaled-dot-product-attention and causal-masking lessons. It adds seven responsive/localized SVG assets and changes the placement of one existing figure. Full decisions and remaining validation are documented in [the second visual audit](visual-audit-second-pilot-2026-11-26.md).

| Files | Current use | Provenance / licence status |
|---|---|---|
| `positional-entry-points-en-mobile.svg`, `positional-entry-points-fr-mobile.svg` | EN/FR `positional-encoding.qmd` responsive figure | Original mobile compositions authored for this contribution from the existing three-lane positional-mechanism diagram. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `causal-attention-mask-fr.svg` | FR `causal-masking.qmd` desktop figure | Localized project-authored counterpart to the existing EN causal mask matrix. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `causal-attention-mask-mobile.svg`, `causal-attention-mask-fr-mobile.svg` | EN/FR `causal-masking.qmd` mobile figure | Original mobile compositions of the four-position query/key visibility matrix. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `attention-calculation-flow-en-mobile.svg`, `attention-calculation-flow-fr-mobile.svg` | EN/FR `scaled-dot-product-attention.qmd` mobile figure | Original mobile compositions of the existing Q/K → scores → mask → softmax path and the separate A/V inputs to O=AV; 2026-12-10 refinement applies the same violet / green-teal / orange result palette as desktop. Owner provenance confirmation remains pending; no asset-level licence declared. |

The positional-encoding desktop diagram was moved from a collapsed callout into the main lesson flow; the partial two-branch stepper was removed because it repeated only a subset of the three mechanisms. The existing desktop attention diagram was retained and paired with mobile compositions. The causal-mask figure now has language-specific desktop/mobile variants and explicit query-row/key-column semantics.

All seven new files include SVG `title` and `desc` elements. These are source-level checks only: XML conformance, Quarto rendering, responsive legibility, accessibility-tree behavior, owner provenance confirmation and asset-level licensing remain unverified. The existing provenance/licence constraints in #156 and #163 continue to apply. No existing asset was removed or replaced.


## Understand route visual pilot — embeddings and Transformer architecture — 2026-11-26

The third source-level pilot reviews embedding lookup, contextualized representations and Transformer architecture in EN/FR. It adds eight responsive mobile SVGs and removes one redundant image embed without deleting the asset. See [the third visual audit](visual-audit-third-pilot-2026-11-26.md) for decisions, rationale and outstanding checks.

| Files | Current use | Provenance / licence status |
|---|---|---|
| `embedding-lookup-en-mobile.svg`, `embedding-lookup-fr-mobile.svg` | EN/FR `embedding-space.qmd` | Original mobile compositions of the existing ID → matrix row → vector → point explanation. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `contextualized-embeddings-en-mobile.svg`, `contextualized-embeddings-fr-mobile.svg` | EN/FR `contextualized-representations.qmd` | Original mobile compositions of the same-lookup/different-accessible-context comparison. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `gpt-data-flow-en-mobile.svg`, `gpt-data-flow-fr-mobile.svg` | EN/FR `transformer.qmd` | Original mobile compositions of the autoregressive GPT path from supplied context through token selection and feedback. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `transformer-stack-en-mobile.svg`, `transformer-stack-fr-mobile.svg` | EN/FR `transformer.qmd` | Original mobile compositions of the decoder-only GPT architecture and one common pre-LN block, with residual additions labelled explicitly. Owner provenance confirmation remains pending; no asset-level licence declared. |

The existing `contextualization-pipeline-en.svg` and `contextualization-pipeline-fr.svg` are no longer embedded in the core contextualized-representations lesson because that collapsed figure repeated the route's existing text/ID/embedding/Transformer progression. Both assets are retained; no file was deleted. The external complementary article link remains in the page as text.

The GPT-flow and Transformer-stack diagrams now label the stage as “initial representations” and state separately that positional handling depends on the architecture, avoiding the implication that every model adds a position vector at the input. All eight new mobile files have SVG `title` and `desc` elements, with no embedded raster, script, foreignObject or external href. The pre-sync full-site browser audit (run [45962930428](https://github.com/JM-Brun/llm-lab/actions/runs/45962930428)) rendered the EN/FR embedding-space pages at desktop and mobile widths and the EN/FR contextualized-representations pages at desktop width. The contextualized-representations mobile variants were not included in that run. This automated evidence does not replace manual visual or accessibility-tree review. Owner provenance confirmation and asset-level licensing remain pending.

## Understand route visual pilot — prediction and inference — 2026-11-26

The fourth source-level pilot reviews logits, probabilities, entropy, generation and in-context learning in EN/FR. It adds four mobile SVGs; the other pages retain their existing table/flow, generation timeline and Mermaid diagram. Full decisions are recorded in [the fourth visual audit](visual-audit-fourth-pilot-2026-11-26.md).

| Files | Current use | Provenance / licence status |
|---|---|---|
| `logits-common-shift-en-mobile.svg`, `logits-common-shift-fr-mobile.svg` | EN/FR `logits.qmd` | Original mobile composition showing equal logit gaps and identical softmax distributions after a common offset. Owner provenance confirmation remains pending; no asset-level licence declared. |
| `entropy-distributions-en-mobile.svg`, `entropy-distributions-fr-mobile.svg` | EN/FR `entropy.qmd` | Original mobile composition comparing concentrated, example and uniform distributions with their entropy values. Owner provenance confirmation remains pending; no asset-level licence declared. |

All four new files include SVG `title` and `desc` elements and contain no embedded raster, script, foreignObject or external href. The logits and entropy pages now use responsive `picture` embeds with page-level alt text and captions. Automated rendered validation was completed on the pre-sync head `84fed3f` in run [45962930428](https://github.com/JM-Brun/llm-lab/actions/runs/45962930428): the full Quarto site rendered and the browser audit completed 42 cases (22 desktop, 20 mobile) across 22 EN/FR page-language pairs, with zero audit failures, zero horizontal overflow and zero axe violations in 22 desktop scans. Mobile coverage is selective, not a full mobile review of all 20 core pages, and no manual accessibility-tree review has been completed. The report also records 14 MathJax 4 TypeError page errors on the EN `embedding-space` desktop case during keyboard focus traversal of mathematical content; there were no console errors. This is outside the pages changed in this pilot and remains a separate investigation. The branch has since been synchronized with `main`; the same checks are being rerun on the synced head. Owner provenance confirmation and asset-level licensing remain pending.


The same audit was extended to the adjacent core visual sequence:

| Files | Current use | Provenance / licence status |
|---|---|---|
| `llm-generation-process-en-mobile.svg`, `llm-generation-process-fr-mobile.svg` | EN/FR `llm-overview.qmd` | Original mobile compositions of the six-stage autoregressive generation overview. They return the feedback loop to the initial-representation stage and state that positional handling is architecture-dependent. Owner provenance confirmation remains pending; no asset-level licence declared. |

The overview's second figure (one predictive computation, three uses) already has responsive EN/FR variants. The Q/K/V lesson's computational-path and S/A/O matrix diagrams also already have responsive EN/FR variants. The training-loop and optional optimizer-comparison figures likewise already have responsive EN/FR variants. They were reviewed and retained; no duplicate assets were created. The detailed decisions are included in [the fourth visual audit](visual-audit-fourth-pilot-2026-11-26.md).


The cross-entropy page was also included in the responsive pass:

| Files | Current use | Provenance / licence status |
|---|---|---|
| `cross-entropy-target-probability-mobile.svg`, `cross-entropy-target-probability-fr-mobile.svg` | EN/FR `cross-entropy.qmd` | Original mobile compositions of the existing one-hot target probability/loss comparison. Probability bars share a 0–1 scale; loss bars share a separate 0–2.303 nats scale. Owner provenance confirmation remains pending; no asset-level licence declared. |

The page now embeds these through responsive `picture` elements with page-level alt text and captions. The mobile variants do not claim to show the full vocabulary distribution or the average over valid positions; the page retains that explicit caveat.


For the complete route-level coverage matrix and outstanding render/accessibility/licensing gates, see the [Understand route visual audit status](understand-route-visual-audit-status-2026-11-26.md).
