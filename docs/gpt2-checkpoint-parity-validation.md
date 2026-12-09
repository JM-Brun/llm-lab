# Full GPT-2 checkpoint parity validation

This opt-in experiment closes a different validation gap from the input-embedding inspection: it loads the **full pinned checkpoint** into the NumPy reference GPT and compares its logits with Hugging Face GPT-2 loaded from the same local snapshot. It performs no download and is not part of ordinary CI.

## 1. Prepare one immutable local snapshot

Use the same revision for both files:

```bash
mkdir -p ./artifacts/gpt2-small
REVISION=282e17ddc99feebb3443a5904dd65ac6d0b86055
BASE=https://huggingface.co/openai-community/gpt2/resolve/$REVISION
curl --fail --location --retry 3 "$BASE/config.json" \
  --output ./artifacts/gpt2-small/config.json
curl --fail --location --retry 3 "$BASE/model.safetensors" \
  --output ./artifacts/gpt2-small/model.safetensors
```

The checkpoint SHA-256 must equal the digest recorded in `GPT2_SMALL_SHA256`:

```bash
sha256sum ./artifacts/gpt2-small/model.safetensors
```

The validation script checks this digest before opening the checkpoint. Do not substitute a mutable branch or a different model revision.

## 2. Install optional dependencies

Install the optional dependencies in an isolated environment. The PyTorch CPU wheel index used by CI is intended for its Linux runner; do not assume that index provides the appropriate wheel for macOS.

On Linux, use the CPU-only index to avoid downloading CUDA packages:

```bash
python -m pip install -r docs/requirements-embedding-checkpoint.txt
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.15.0
python -m pip install transformers==5.22.2
```

On macOS (including Apple Silicon), install the same pinned PyTorch version from the default Python package index, then install the pinned reference requirements:

```bash
python -m pip install -r docs/requirements-embedding-checkpoint.txt
python -m pip install torch==2.15.0
python -m pip install -r docs/requirements-gpt2-reference.txt
```

The last command installs transformers==5.22.2 and confirms the already-installed PyTorch pin. The reference model is loaded on CPU by this script; no CUDA or MPS configuration is required.

## 3. Run the full parameter and logits comparison

```bash
PYTHONPATH=src python scripts/validate_gpt2_checkpoint_parity.py \
  --model-dir ./artifacts/gpt2-small
```

The script:

1. verifies the full checkpoint SHA-256;
2. loads the complete Safetensors state dict and maps every GPT-2 parameter into `GPT(GPT2_SMALL_CONFIG)`;
3. loads the same local snapshot with Hugging Face Transformers in evaluation mode;
4. runs two fixed token-ID sequences through both models;
5. compares all logits and emits a JSON report containing asset hashes, package versions, dtypes, shapes, tolerances and maximum absolute/relative errors.

The default tolerance is `atol=1e-5`, `rtol=0`, matching the existing float32 reference-parity contract. The command exits unsuccessfully if the comparison exceeds that tolerance. An explicit tolerance override is possible with `--atol` / `--rtol`; any override must be justified and recorded rather than silently relaxing the acceptance criterion.

Save the JSON output as a validation artifact alongside the snapshot metadata. The script does not save it automatically, so capture stdout explicitly when archiving a successful run:

```bash
PYTHONPATH=src python scripts/validate_gpt2_checkpoint_parity.py \
  --model-dir ./artifacts/gpt2-small \
  > ./artifacts/gpt2-small/checkpoint-parity-report.json
```

## 4. Scope and interpretation

This validates the parameter-name/shape mapping and the numerical forward pass on the published GPT-2 small weights for the tested inputs. It does not validate training, optimizer updates, generation quality, tokenizer pre-tokenization, or all possible input sequences. The exact tokenizer ID mapping is a separate check documented in [GPT-2 tokenizer mapping validation](gpt2-tokenizer-mapping-validation.md).

The full checkpoint, the float64 NumPy model and the float32 Transformers model coexist during comparison. Allow several gigabytes of free RAM; do not make this a default CI job or a Pages build dependency.

Until this script has actually been run against the pinned assets and its report archived, the repository must describe the full published-checkpoint parity as **unverified**. Synthetic state-dict tests and parity tests with shared random weights establish different, narrower claims.
