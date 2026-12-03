# EXP-04 — Teacher forcing, observed-target scoring, and free generation

## Question and hypothesis

How do three uses of the same next-token conditional distribution differ operationally when they start from the same prompt and fixed parameters?

**Hypothesis:** observed-target scoring and teacher-forced training use the same reference continuation as targets, but only training computes a parameter gradient and applies an update. Free generation instead feeds model-selected tokens back into its context. Prefill is an inference execution phase over the supplied prompt; it is not teacher forcing.

## Model and data

This controlled experiment uses a deterministic synthetic first-order (bigram) language model. Its context is one token, and a small matrix maps each context token (including BOS) to three next-token logits. The prompt is `[BOS, A]`; the observed continuation is `[B, C, A]`.

There is no corpus, tokenizer, pretrained checkpoint, train/test split, or external service. The matrix is explicitly specified in `run.py`; all operations are deterministic. Python, NumPy, platform, logits, tokens and measured values are recorded in the machine-readable report.

## Three branches, one conditional distribution

1. **Inference prefill:** process the prompt positions in one forward call. The final prompt position provides the distribution from which the first generated token is selected. In this experiment, greedy decoding is used.
2. **Observed-target scoring:** condition on the observed prefix and score `[B, C, A]`. The contexts are `[A, B, C]`; all three target positions are evaluated together with unchanged parameters. The report records each target probability, its log-probability, sequence log-likelihood and sequence NLL.
3. **Teacher-forced training:** use those same contexts and targets to compute mean cross-entropy, its analytic gradient with respect to the toy context-to-logits matrix, and one explicit SGD update. The update is separate from the forward pass and loss calculation. For a mean loss over N target positions, the per-position logit gradient is \(\partial L/\partial z_i = (p_i - e_{y_i})/N\). Contributions are accumulated into the matrix row for the corresponding context; the explicit update is \(W \leftarrow W - \eta\nabla_W L\).

The two sequences need not match: greedy generation produces `[B, C, B]`, whereas scoring evaluates the observed `[B, C, A]`. This is the intended contrast between model-selected feedback and observed-token conditioning.

## Results

| Measurement | Result |
|---|---:|
| Observed continuation sequence log-likelihood | -2.5563 nats |
| Observed continuation sequence NLL (sum) | 2.5563 nats |
| Mean training NLL before update | 0.8521 nats/token |
| Mean training NLL after one SGD step | 0.7694 nats/token |
| Gradient L2 norm | 0.4125 |
| Parameter-change L2 norm | 0.2062 |
| Greedy generated continuation | `B, C, B` |
| Observed continuation | `B, C, A` |

The scoring and generation paths leave the original parameter matrix unchanged. Only the explicit training update creates a new parameter matrix. The lower post-update loss is an in-sample result on the same three targets used to compute the gradient; it is not evidence of generalization.

## Reproduction

From the repository root, after `uv sync --locked --dev`:

```bash
uv run --locked python experiments/teacher-forcing-scoring-generation/run.py
```

The command prints the JSON report and refreshes [the machine-readable report](../../reports/teacher-forcing-scoring-generation.json). Regression tests run with:

```bash
uv run --locked pytest tests/unit/test_teacher_forcing_scoring_generation.py
```

## Interpretation and limitations

- **Prefill** is the inference pass over the supplied prompt. It does not imply a reference target is used to update weights.
- **Teacher forcing** describes which preceding tokens are supplied when constructing training examples: the observed reference tokens. It is not itself a loss function or an optimizer.
- **Scoring** evaluates observed targets with fixed parameters. It does not select or feed back a model-generated continuation.
- **Loss** is a scalar objective; **gradient** describes its local sensitivity to parameters; **SGD** is the explicit update rule applied afterward.
- The analytic gradient is for a one-token-context matrix, not for Transformer attention, embeddings, layer normalization or a GPT model.
- The experiment has one synthetic sequence and one update. It does not test convergence, held-out performance, model quality, calibration, or generalization.
- The reference GPT in `src/llm_lab/foundations/gpt.py` remains inference-only; this experiment does not imply that it has been trained.
