# Inspecting GPT-2's learned input embedding table

This optional experiment connects the model's token-ID lookup to an actual,
published GPT-2 small checkpoint. It is separate from the core learning path:
the 548 MB checkpoint is not downloaded by CI, by the site build, or by the
ordinary NumPy model examples.

## Pinned source

- Repository: [openai-community/gpt2](https://huggingface.co/openai-community/gpt2)
- Checkpoint file: [pinned model.safetensors revision](https://huggingface.co/openai-community/gpt2/blob/282e17ddc99feebb3443a5904dd65ac6d0b86055/model.safetensors)
- Architecture metadata: [pinned config.json](https://huggingface.co/openai-community/gpt2/blob/282e17ddc99feebb3443a5904dd65ac6d0b86055/config.json)
- Revision: `282e17ddc99feebb3443a5904dd65ac6d0b86055`
- File: `model.safetensors` (548 MB)
- SHA-256: `248dfc3911869ec493c76e65bf2fcf7f615828b0254c12b473182f0f81d3a707`
- Tensor: `transformer.wte.weight`
- Expected shape: `(50257, 768)`
- Expected dtype: `float32`

The model card declares the MIT licence. The immutable revision and file hash
are recorded in code as `GPT2_SMALL_EMBEDDING_SPEC`. The shape matches the
project's `GPT2_SMALL_CONFIG`: 50,257 vocabulary rows and 768 dimensions.

## Download and verify

Install the optional reader:

```bash
python -m pip install -r docs/requirements-embedding-checkpoint.txt
```

Download the file from the pinned revision:

```bash
mkdir -p ./artifacts/gpt2-small
curl --fail --location --retry 3 \
  https://huggingface.co/openai-community/gpt2/resolve/282e17ddc99feebb3443a5904dd65ac6d0b86055/model.safetensors \
  --output ./artifacts/gpt2-small/model.safetensors
```

Verify the full file before opening it:

```bash
sha256sum ./artifacts/gpt2-small/model.safetensors
```

The expected digest is the one listed above. The loader repeats this check in
Python and refuses a different file.

## Extract only the input table

```python
from llm_lab.foundations.checkpoint_inspection import (
    GPT2_SMALL_EMBEDDING_SPEC,
    load_gpt2_small_embedding_table,
)
from llm_lab.foundations.embedding_inspection import cosine_top_k, lookup_embedding_rows

weights_path = "./artifacts/gpt2-small/model.safetensors"
embedding_table = load_gpt2_small_embedding_table(weights_path)

assert embedding_table.shape == GPT2_SMALL_EMBEDDING_SPEC.shape
print(embedding_table.shape, embedding_table.dtype)

# IDs are illustrative here: obtain them from the matching GPT-2 tokenizer.
ids = [15496, 11, 995]
vectors = lookup_embedding_rows(embedding_table, ids)

# Similarity is computed in the original 768-dimensional input table.
neighbour_ids, similarities = cosine_top_k(embedding_table, token_id=15496, k=8)
```

The function uses [Safetensors' selective tensor access](https://huggingface.co/docs/safetensors/en/index). It does not construct
a dictionary containing all 124M model parameters and does not instantiate
the full NumPy GPT. The extracted matrix occupies about 147 MiB in float32.
The existing inspection helpers convert their input to float64 for numerical
work, which can require another roughly 294 MiB. Keep this distinction in
mind when running on constrained hardware.

## What this does—and does not—validate

The file hash, tensor name, shape, dtype and finite values are checked by the
loader. This establishes that the expected tensor was extracted from the
pinned file; it does **not** by itself establish tokenizer compatibility or
validate the full checkpoint-to-model parameter mapping.

The repository's `TiktokenTokenizer("gpt2")` checks vocabulary size, but equal
vocabulary sizes do not prove identical token-to-ID mappings. Use the
[exact tokenizer mapping validation](gpt2-tokenizer-mapping-validation.md)
to compare every regular token byte sequence and ID against the pinned
`tokenizer.json`, including the end-of-text special token. Do not infer this
from the value 50,257 alone.

Likewise, semantic neighbours are an empirical observation about this
specific checkpoint's **input embedding table**. They are not contextualized
representations, sentence embeddings, or a universal semantic geometry.
Cosine similarity is one exploratory metric; it is not a proof of synonymy.

## Reproducibility record

For any published result, record:

- repository and immutable revision;
- checkpoint filename and SHA-256;
- tensor name, shape and dtype;
- tokenizer implementation/version and the result of the exact ID-map check;
- queried token IDs and their decoded labels;
- similarity metric and whether the query row is excluded;
- extraction code version and numerical environment.
