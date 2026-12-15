# Source review — Raschka, GPT-2 PyTorch checkpoint repository

- **Canonical URL:** https://huggingface.co/rasbt/gpt2-from-scratch-pytorch
- **Inspected:** 2026-12-15
- **Status:** Partial, model-card and file-inventory review
- **Source record:** `rasbt-gpt2-from-scratch-pytorch-hf`

## Scope inspected

The model card/README and visible repository file listing were inspected. The repository identifies its contents as original GPT-2 weights converted from OpenAI's TensorFlow release into PyTorch state dictionaries and safetensors. It lists four model sizes (124M, 355M, 774M and 1,558M), each in `.pth` and `.safetensors` formats; the visible repository total is 25.4 GB.

The README demonstrates loading a 355M checkpoint into Raschka's `llms_from_scratch.ch04.GPTModel`, updating the model configuration, calling `load_state_dict`, and generating text with the GPT-2 `tiktoken` encoding and `generate_text_simple`. It recommends `torch.load(..., weights_only=True)` for the `.pth` example and also shows `safetensors.torch.load_file`.

## Distinctive contribution

This is a **checkpoint-artifact repository**, not a separate from-scratch implementation or a broad teaching resource. Its value is the bridge from a known GPT-2 architecture to published, converted parameter tensors. It can support a concrete checkpoint-loading/parity experiment rather than another explanation of Transformer architecture.

The 124M safetensors artifact is the smallest listed variant (703 MB). The full repository should not be cloned merely to inspect the resource.

## Comparison with LLM Lab

- LLM Lab's Build route already has a single NumPy GPT implementation and a GPT-2 parameter-mapping path.
- G9 tests compare the NumPy implementation with Hugging Face GPT-2 under identical **random** weights; this does not establish that a published checkpoint has been loaded.
- A1 remains explicitly partial until a pinned published checkpoint and compatible tokenizer are actually loaded and checked.
- This repository is a plausible input for that A1 validation. It does not by itself establish compatibility with LLM Lab's parameter mapping, tokenizer, configuration or output semantics.

## Limits, rights and handling

- No checkpoint was downloaded, loaded or executed; no parity result is claimed.
- The repository's visible Hugging Face metadata declares MIT, but the underlying OpenAI model-weight provenance and any separate upstream terms were not independently audited. Do not infer that the metadata alone settles every right attached to the converted weights.
- The file browser marks the `.pth` files as containing pickle imports; a safetensors alternative is provided. Prefer inspecting the safetensors route for a future controlled test. This is not a full security audit of either artifact.
- The repository's total size and individual checkpoint sizes make indiscriminate download unnecessary.
- No weights, code, figures or README text are copied into LLM Lab. Link-only handling.

## Decision

Register as an optional Build/A1 checkpoint source, not as a core Understand resource. A bounded future experiment should use one pinned 124M safetensors file, verify tokenizer/configuration and parameter coverage, then compare logits or generation against the established reference with explicit tolerances. Until that experiment is performed, A1 remains partial and no checkpoint-loading capability is claimed.