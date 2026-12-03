# Day 03 — tokenizer comparison protocol

**Status:** pilot executed successfully in CI for NFC and NFKC, with byte-identical repeated outputs; generated CSVs are retained as short-lived CI artifacts for audit. The numerical results have not yet been reviewed or interpreted.  
**Tracking:** https://github.com/JM-Brun/llm-lab/issues/1667  
**Purpose:** turn the existing one-sentence Practice trace into a small, reproducible comparison of segmentation behaviour. This experiment measures tokenization only. It does not compare language-model quality, latency, memory use, or total system cost.

## 1. Research question and estimand

For the same text content, how does the number of tokens produced by different tokenizer vocabularies vary across languages, scripts, and text types?

The primary estimand is the token count for each fixed text sample under a specified tokenizer and normalization procedure. Results are paired by sample: every tokenizer receives exactly the same normalized string.

The experiment is descriptive. It is not designed to establish a universal tokenizer ranking or to infer that a shorter encoding yields a better model.

## 2. Scope and tokenizer set

### Primary comparison

Use the following encodings through the same pinned tiktoken package:

| Encoding | Role in comparison |
|---|---|
| gpt2 | Earlier byte-level BPE baseline |
| cl100k_base | Later, larger vocabulary baseline |
| o200k_base | More recent, larger vocabulary baseline |

Pin the package to tiktoken==0.14.0, matching the existing Practice trace. It is pinned in `docs/requirements-tokenizer-example.txt`, shared with the existing tokenizer trace. In the repository CI environment, install it with `uv pip install --python .venv/bin/python -r docs/requirements-tokenizer-example.txt`. For a standalone environment, install the exact pin with `python -m pip install -r docs/requirements-tokenizer-example.txt`. It is intentionally not a project extra: the main `uv.lock` remains focused on the project and development dependencies. Record the Python version, platform, package version, encoding names, and the tokenizer library's reported n_vocab value (the size of its token-ID space, including special-token IDs) in the result metadata. Do not silently interpret n_vocab as a count of ordinary text tokens only.

This is a comparison of three encoding definitions exposed by one library, not a controlled comparison of model checkpoints. The encodings differ in training data, vocabulary, design history, and intended use; observed differences cannot be attributed to vocabulary size alone.

Do not silently substitute aliases or newer encodings. If an encoding is unavailable in the pinned package, stop with an explicit error rather than changing the experiment.

### Optional extension — separate from the primary result

A SentencePiece or Hugging Face tokenizer may be added later to broaden algorithmic coverage. It must have an immutable repository revision, a pinned library version, documented special-token handling, and a separate result group. Do not mix it into the primary table until those details are fixed and independently reproducible.

## 3. Text sample design

Create a small, hand-authored pilot corpus with aligned semantic prompts across four languages:

- English (Latin script)
- French (Latin script, accents and apostrophes)
- Spanish (Latin script, accents and inverted punctuation)
- Japanese (Japanese scripts, no whitespace word boundaries in ordinary prose)

Use four content types, each represented in all four languages:

1. Everyday instruction: a short practical instruction with punctuation and a number.
2. Explanatory prose: a short explanation involving a cause, a consequence, and a qualification.
3. Technical prose: a short passage containing shared technical terms such as token, vocabulary, and model, without forcing identical loanwords where a natural translation differs.\n4. Normalization probe: a short text containing full-width digits (２０２６) in all four languages, so the NFC/NFKC sensitivity run has an intentional compatibility-character case.

This gives 16 aligned samples. Keep each sample approximately 2–3 sentences and long enough to avoid treating one token boundary as a stable language property. The texts should be written by the project, not copied from copyrighted sources.

For every sample, store:
- stable semantic sample key (for example instruction-01);
- language and script;
- content type;
- raw text exactly as authored;
- a short note describing the intended semantic alignment group.

Alignment is semantic, not character-for-character. Translation length, lexical choice, morphology, and writing conventions are part of the phenomenon being observed. Do not pool all languages into one aggregate and call the result a language fairness score.

**Limit:** 16 short samples constitute a pilot, not a representative corpus. Any conclusion must be phrased accordingly. A larger corpus sampled from real target workloads is a later validation step.

## 4. Normalization and encoding contract

For the primary run:

1. Read the UTF-8 source text without newline conversion or whitespace trimming beyond the corpus file's declared format.
2. Apply Unicode NFC.
3. Do not lowercase, strip punctuation, collapse internal whitespace, or remove accents.
4. Encode with each tokenizer's ordinary text encoding path, with special-token insertion disabled. Do not count BOS/EOS or other model-added tokens.
5. Decode the resulting IDs and assert exact equality with the normalized input wherever the tokenizer supports exact round-trip decoding.
6. Record failures rather than silently repairing or skipping a sample.

Run a separate NFKC sensitivity analysis on the same raw texts. Never merge NFC and NFKC results. The difference quantifies sensitivity to compatibility normalization; it is not an alternative result to choose after seeing which tokenizer looks better.

Record the Unicode normalization form in every result row. Keep raw and normalized text available for audit.

## 5. Metrics and denominators

For each sample s and tokenizer t, record:

- N_tok(s,t): number of emitted token IDs;
- N_byte(s): UTF-8 byte length of the normalized input;
- N_cp(s): Unicode code-point count of the normalized input;
- R_tok/byte = N_tok/N_byte;
- R_byte/tok = N_byte/N_tok;
- R_tok/cp = N_tok/N_cp.

The byte and code-point denominators depend only on the normalized text, so they are shared across tokenizers for a given sample. Report both ratios: neither should be labelled a binary compression rate or an information-theoretic code length.

### Fertility

Do not report a single cross-language fertility metric in this pilot. A whitespace-delimited word count is not a comparable lexical denominator for Japanese. If fertility is added for English, French, and Spanish, specify and pin the word-segmentation rule, publish its output, and label Japanese as not comparable under that rule. A language-specific morphological segmenter would require its own versioned protocol and should be treated as a separate analysis.

## 6. Analysis plan

Publish the per-sample rows first. Then summarize, separately by language, script, content type, and normalization:

- median and interquartile range of token counts;
- median and interquartile range of tokens per UTF-8 byte;
- median and interquartile range of UTF-8 bytes per token;
- paired differences and ratios between tokenizer encodings for the same sample.

Show the individual samples alongside summaries. With only 16 samples, avoid inferential claims and significance testing. Do not calculate a global mean across languages as the headline result: it is sensitive to sample length and language composition.

The aligned translations help control semantic intent, but they do not have equal byte lengths or lexical structure. Interpret differences as tokenizer behaviour on these authored texts, not as an intrinsic property of a language.

## 7. What this experiment cannot establish

The pilot does not measure:

- model quality, perplexity, or downstream task performance;
- training FLOPs, wall-clock time, throughput, or financial cost;
- embedding/output projection memory or KV-cache memory;
- fairness or adequacy for all speakers, dialects, domains, or scripts;
- compression in bits or entropy-coded message length;
- tokenizer training-data effects independently of vocabulary and algorithm design.

Those questions require distinct experiments and controls. In particular, system-cost claims need model architectures, parameter dimensions, hardware, software versions, batch sizes, sequence lengths, and measurement procedures. Quality claims require comparable model training/evaluation conditions, not tokenizer counts alone.

## 8. Reproducibility and acceptance checklist

- [x] Commit the authored pilot corpus and document its project-authored provenance.
- [ ] Pin the Python runtime and tiktoken==0.14.0.
- [ ] Record tokenizer encoding names and token-ID space sizes (n_vocab) from the installed library.
- [ ] Validate unique sample keys, required languages/content types, and non-empty text.
- [ ] Assert NFC/NFKC transformations and round-trip decoding.
- [ ] Assert token counts and all denominators are positive.
- [ ] Store machine-readable per-sample results with raw/normalized text hashes.
- [ ] Generate tables from the result file rather than hand-copying numbers into the lesson.
- [x] Run the experiment twice in CI for NFC and NFKC and compare result files byte-for-byte; each mode produced 48 sample/tokenizer rows. CI retains both repetitions as a 14-day artifact for audit; generated CSVs are not committed to the repository.
- [ ] Review the interpretation for claims that exceed this pilot's scope.
- [ ] Keep the existing single-sentence gpt2 / cl100k_base trace as a pedagogical example; do not replace it with an unreviewed benchmark.

## 9. Decision gate

Only after the pilot is executed and audited should the team decide whether it supports a small result in the lesson or should remain exclusively in Practice. If the pilot reveals strong sample dependence, that is a result to explain, not a reason to cherry-pick texts.

A broader workload benchmark, novice-reader review, and mobile rendering audit remain separate acceptance gates for issue #1667.
