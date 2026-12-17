# Experiments

Store small, reviewable experiment definitions here—not model weights, raw datasets, or large generated outputs.

Each experiment should include a stable identifier, hypothesis, baseline, configuration, command, data provenance, metrics, environment, results, and limitations. Follow [the experiment protocol](../docs/experiment-protocol.md).

The [language-model surprisal and BPC protocol](language-model-bpc/README.md) (with a [French version](language-model-bpc/README.fr.md)) specifies a future causal-LM evaluation; it is a protocol only, not an executed benchmark.

Experiment definitions and runnable examples include [information theory: entropy, cross-entropy, KL and coding](information-theory/README.md), [predictive compression](predictive-compression/README.md) with an exact-rational demonstration and a separately framed quantized-probability bitstream, [synthetic decoding distributions](decoding-distribution/README.md), [teacher forcing, observed-target scoring and free generation (EXP-04)](teacher-forcing-scoring-generation/README.md) (with a [French guide](teacher-forcing-scoring-generation/README.fr.md)), [RAG information-flow boundaries (EXP-05)](rag-information-flow/README.md) (with a [French guide](rag-information-flow/README.fr.md)), [knowledge update surfaces and persistence (EXP-06)](knowledge-update-surfaces/README.md) (with a [French guide](knowledge-update-surfaces/README.fr.md)), [sequence compression](sequence-compression/README.md), [forward/reverse compression and two-part MDL](forward-reverse-compression/README.md), and [soft-target distillation](soft-target-distillation/README.md) (with a [French guide](soft-target-distillation/README.fr.md)). The [Hugging Face Jobs remote-training recipe](huggingface-jobs/README.md) (and [French version](huggingface-jobs/README.fr.md)) documents an optional managed-GPU workflow; it is a static source-based recipe, not a reproduced experiment.

Suggested layout:

```text
experiments/
  README.md
  configs/
  scripts/
```

Prefer configurations and scripts that call reusable code from `src/llm_lab`. Notebooks can explain an experiment, but should not be the only place where critical logic exists.
