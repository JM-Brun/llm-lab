# Interview pilot — tokenization and model behaviour

**Status:** pilot draft; not yet part of a canonical question registry  
**Proposed ID:** `tokenization-model-behaviour`  
**Parent:** [question-bank design](interview-question-bank-design.md)  
**Coverage review:** [pilot coverage review](interview-pilot-coverage-review.md)  
**Related issue:** [#2395](https://github.com/JM-Brun/llm-lab/issues/2395)

## Assessment profile

- **Domain:** `text-tokenization`
- **Difficulty:** intermediate → advanced
- **Duration:** 7–9 minutes
- **Type:** mechanism explanation + evaluation trade-off
- **Concept anchors:** `tokenization`, `tokenizer`, `tokenizer-pipeline`, `tokenizer-training`, `tokenizer-evaluation`, `token-fertility`, `multilingual-tokenization`, `tokenizer-compatibility`

## Prompt — FR

Deux tokenizers encodent le même corpus. Le tokenizer A produit en moyenne des séquences plus courtes, mais possède un vocabulaire plus grand que le tokenizer B. Peut-on en conclure que A est préférable pour entraîner et utiliser un LLM ?

Expliquez les mécanismes qui relient la segmentation au comportement et au coût du modèle. Décrivez ensuite un protocole permettant de comparer les deux tokenizers, notamment sur des usages multilingues. Précisez les résultats qui pourraient vous faire préférer B malgré les séquences plus courtes de A.

## Prompt — EN

Two tokenizers encode the same corpus. Tokenizer A produces shorter sequences on average but has a larger vocabulary than tokenizer B. Can we conclude that A is preferable for training and using an LLM?

Explain the mechanisms linking segmentation to model behaviour and cost. Then describe a protocol for comparing the two tokenizers, including multilingual use cases. Specify which results could make you prefer B despite A's shorter sequences.

## Expected answer — essential elements

1. **Tokenization is a model interface, not cosmetic preprocessing.** Text is normalized/pre-tokenized and segmented into vocabulary entries; token IDs select learned embeddings. The tokenizer, vocabulary, special-token conventions and model weights must remain compatible.
2. **Sequence-length effects:** fewer tokens for the same text can reduce the number of autoregressive steps and, in standard dense attention, the number of pairwise sequence interactions. It can also allow more source text to fit in a fixed token context window. These are potential benefits, not guaranteed end-to-end speedups.
3. **Vocabulary-size effects:** a larger vocabulary increases vocabulary-indexed embedding parameters and can affect output projection/softmax cost and memory. The actual impact depends on architecture, tying, implementation and hardware.
4. **Representation quality is not token count.** Token boundaries need not correspond to words or morphemes. A tokenizer may be efficient on an aggregate corpus but inefficient for a language, script, domain or input type.
5. **Multilingual measurement:** report token fertility or tokens per a clearly defined unit, with denominators and stratification by language/script/domain. Compare distributions and tail behaviour, not only a global mean. Account for Unicode normalization and the distinction between bytes, code points and grapheme clusters where relevant.
6. **Controlled comparison:** hold the model architecture, training data, compute/token budget interpretation, training procedure and downstream evaluation protocol as comparable as possible. State whether the comparison fixes raw text, number of tokens, training FLOPs, wall-clock, or parameter count; these budgets are not interchangeable.
7. **Decision criterion:** evaluate downstream task quality and operational cost on representative held-out data. A shorter sequence alone cannot establish better quality, fairer multilingual performance or lower total cost.

## Strong-answer extensions

- Separates intrinsic tokenizer metrics (coverage, fertility, reversibility/round-trip behaviour, vocabulary size) from model-level outcomes (loss, task performance, robustness, latency, throughput and memory).
- Explains that changing a tokenizer while keeping the same token embedding/output weights is generally not a valid controlled substitution: IDs and vocabulary semantics change, so the model interface and often the learned parameters must be adapted or retrained.
- Discusses trade-offs between fixed-token and fixed-compute budgets. A fixed number of tokens can represent different amounts of source text; a fixed raw-text corpus can produce different token counts and training costs.
- Examines language-level disparities and rare forms without treating one average as a complete fairness measure.
- Distinguishes fewer autoregressive positions from a claim of lossless compression or better predictive compression.

## Follow-up probes

- A has 20% fewer tokens per byte on average, but performs worse on a low-resource language. What would you inspect before deciding that its tokenizer is responsible?
- If you hold the number of training tokens fixed, do both models see the same amount of raw text? What changes if you instead fix the raw-text corpus?
- Could a tokenizer with a larger vocabulary still be cheaper at inference? State the assumptions needed to answer.
- What must change if you replace a tokenizer but retain the original model weights?
- How would you report token fertility without hiding differences between languages or scripts?

## Common failure modes

- Equates fewer tokens with better compression or better model quality.
- Ignores vocabulary-indexed embedding and output-projection costs.
- Reports only corpus-wide mean fertility.
- Treats token boundaries as linguistic morphemes or words by default.
- Compares models under an unspecified budget and attributes all differences to tokenization.
- Assumes token IDs are portable across tokenizers or that pretrained weights can be reused unchanged.

## Scoring rubric

| Dimension | 0 — insufficient | 1 — adequate | 2 — strong |
|---|---|---|---|
| Mechanism and compatibility | Treats tokenization as cosmetic splitting or ignores model interface | Explains segmentation, IDs and embedding lookup | Explains pipeline, vocabulary/weights compatibility and relevant implementation assumptions |
| Sequence and vocabulary costs | Mentions only sequence length or only vocabulary size | Identifies both cost directions | Separates sequence-dependent and vocabulary-dependent costs, with architecture/implementation caveats |
| Multilingual evaluation | Uses a single global average or vague fairness claims | Stratifies by language and reports a relevant fertility measure | Defines denominators, distributional/tail analysis and normalization/script controls |
| Experimental reasoning | Proposes an uncontrolled comparison or treats token count as the outcome | Gives a plausible controlled comparison and downstream evaluation | Makes budget definitions explicit, isolates confounders and links operational metrics to task quality |

**Interpretation:** 0–2 = weak; 3–5 = workable but gaps remain; 6–8 = strong. A strong answer must recognize both sequence-length and vocabulary-size effects; a low token count cannot compensate for a flawed comparison.

## Evidence and links to existing knowledge

### Canonical learning resources

- Concepts link to `fr/en/tokenization-strategies`, `fr/en/tokenizer-design-evaluation`, `fr/en/tokenizer-multilingual-evaluation`, and `fr/en/text-data`.
- Existing source records include:
  - `huggingface-course-tokenizers-chapter6` — tokenizer pipeline and algorithms;
  - `karpathy-minbpe` and `openai-tiktoken-educational-bpe` — inspectable BPE implementations;
  - `ahia-do-all-languages-cost-the-same-2023` — multilingual tokenization cost;
  - `ali-tokenizer-choice-llm-training-2024` — tokenizer choice and training trade-offs;
  - `wegmann-tokenization-language-variation-2025` — language variation;
  - `arnett-explaining-mitigating-crosslingual-tokenizer-inequities-2025` — cross-lingual disparities;
  - `chiu-toklens-acl-srw-2026` — multilingual tokenizer quality measurement.

### Evidence caveats

- The LLM Lab tokenizer pages explain the mechanisms and comparison protocol; they are learning resources, not independent empirical confirmation of every possible tokenizer/model comparison.
- The listed paper records are marked partially scanned in the source catalogue. Their presence does not mean every result, dataset, limitation or appendix has been audited for this question.
- Before setting this question to `reviewed`, inspect the primary papers and verify which metrics, languages, models and training budgets support each claim.
- No universal token-fertility threshold or tokenizer winner should be embedded in the answer key.

## Exercise-overlap boundary

**Overlap is material and confirmed.** The existing tokenizer-strategies exercise already asks candidates to compare two tokenizers on the same text, decide what to measure before claiming better downstream quality, distinguish tokenizer training from model pretraining, and inspect tokenization behaviour across inputs. The interview question must therefore not be treated as a wholly new assessment.

The interview version raises the level from a formative comparison to a constrained model-design decision. It requires the candidate to reason explicitly about vocabulary-indexed parameters and output projection, fixed-token versus fixed-compute budgets, multilingual distributional effects, and downstream model evaluation. The interviewer should use a new scenario and new evidence, not repeat the exercise's example text or ask for its component-by-component pipeline checklist. If the candidate has recently completed the exercise, disclose that the interview prompt extends the same topic and assess transfer to the new constraints rather than recall.

## Calibration status

This is a fully drafted first version, not empirically calibrated. Sample weak/adequate/strong responses, borderline cases and independent reviewer scoring have not yet been added. Do not mark the question as reviewed until those steps and the primary-source check are complete.
