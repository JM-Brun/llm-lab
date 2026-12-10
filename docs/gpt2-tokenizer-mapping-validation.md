# Exact GPT-2 tokenizer mapping validation

The embedding-table checkpoint and tokenizer must be treated as one model
snapshot. Matching vocabulary sizes are not evidence that token IDs have the
same meaning.

## Pinned tokenizer asset

Download `tokenizer.json` from the same immutable revision used by the
checkpoint:

```bash
mkdir -p ./artifacts/gpt2-small
curl --fail --location --retry 3 \
  https://huggingface.co/openai-community/gpt2/resolve/282e17ddc99feebb3443a5904dd65ac6d0b86055/tokenizer.json \
  --output ./artifacts/gpt2-small/tokenizer.json
```

Install the existing pinned optional tokenizer dependency and run the
full-vocabulary comparison:

```bash
python -m pip install -r docs/requirements-tokenizer-example.txt
PYTHONPATH=src python scripts/validate_gpt2_tokenizer_mapping.py \
  --tokenizer-json ./artifacts/gpt2-small/tokenizer.json
```

The validator decodes each tiktoken token ID to its underlying byte sequence,
reverses GPT-2's byte-to-visible-Unicode mapping in the Hugging Face BPE
vocabulary, and compares all regular token byte sequences and IDs. It checks
the end-of-text special token separately. A same-size but differently
permuted vocabulary fails.

Expected report for the pinned GPT-2 tokenizer:

- encoding: `gpt2`
- regular tokens: 50,256
- special tokens: 1
- vocabulary size: 50,257
- end-of-text ID: 50,256
- exact match: `true`

The expected values above describe the GPT-2 vocabulary contract; they are
**not** a report of an execution against the downloaded asset. The emitted JSON report records the expected model repository and immutable
revision, the tiktoken version and the tokenizer asset SHA-256. The repository
and revision identify the snapshot the validator is intended to check; they do
not independently prove where a local file came from. Preserve the pinned
download URL and hash with the report; the URL records the intended source,
while the hash identifies the exact local bytes that were checked. Archive it and the command output
alongside the checkpoint parity report. The two reports must identify the same
expected repository and revision before they can be treated as evidence for
one model snapshot.

This comparison validates the vocabulary mapping, not every tokenizer
pipeline detail (pre-tokenization, normalization or decoding behavior).
Those remain governed by the tokenizer configuration and should be recorded
separately. The validator intentionally does not download assets and does not
depend on the 548 MB model checkpoint.
