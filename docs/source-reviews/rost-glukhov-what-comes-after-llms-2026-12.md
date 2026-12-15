# Rost Glukhov — What Comes After LLMs? Mamba, Diffusion & World Models

Date: 2026-12-03

## Verdict

Useful **intermediate-level architecture landscape and research lead**, not a canonical technical reference. Its strongest contribution is to place three distinct alternatives to, or complements for, autoregressive Transformer language models in one comparative frame:

1. selective state-space sequence models (Mamba, Mamba-2 and related gated delta-rule networks);
2. diffusion language models;
3. joint-embedding predictive architectures (JEPA) and world-model research.

The article also points toward hybrid architectures. Its central framing — a coming “post-transformer era” — is a forecast, not an established replacement trajectory. The source should be retained as a comparative overview and discovery aid; technical lessons must be grounded in primary papers and carefully scoped claims.

## Access and provenance

- Requested French URL: https://www.glukhov.org/fr/ai-models/architectures/what-comes-after-llms/
- English canonical counterpart inspected through indexed search content: https://www.glukhov.org/ai-models/architectures/what-comes-after-llms/
- Author: Rost Glukhov.
- Publisher/site: Rost Glukhov | AI Systems & Infrastructure.
- Access date: 2026-12-03.
- Scan status: partially scanned.

### Inspection limitations

- Direct retrieval of the requested French URL failed in the web reader.
- The English counterpart was available as indexed article content in two result segments; this supports a broad reconstruction of the argument but is not equivalent to a fresh direct retrieval of the French page.
- Publication and update dates were not independently established.
- Embedded figures and their creators/licences were not inspected.
- The complete reference list was visible in indexed content, but not every cited item was opened or audited.
- No text, figure, code or data reuse rights were established. Link-only reuse is appropriate.

## Article structure and extracted argument

### 1. A proposed architectural transition

The author sketches a recurring three-year innovation cycle and forecasts hybrid post-Transformer systems for 2027–2028. This is a rhetorical organizing device, not a validated temporal law. Historical transitions among RNNs, CNNs, Transformers, diffusion models and LLMs are not clean one-for-one replacements: model families coexist and serve different modalities and tasks.

### 2. Four pressures on Transformer-based LLMs

The article identifies:
- quadratic cost of dense self-attention with sequence length;
- limits and quality risks in available training data, including synthetic-data feedback;
- training and serving energy/cost;
- the gap between next-token prediction and robust causal/world modelling.

These are useful problem statements, but they are not four demonstrated impossibility results. In particular:
- quadratic complexity describes standard dense attention's pairwise sequence interaction, not every Transformer implementation or every attention variant; sparse, local, linearized and memory/compression techniques change the trade-off;
- “the training data is running out” is too categorical without defining data availability, quality, deduplication, modality, licensing and compute-efficient use;
- synthetic-data degradation is conditional on data generation, filtering, diversity and training regime, not an inevitable outcome of every synthetic dataset;
- “pattern matching rather than understanding” is an interpretive/philosophical framing, not a measurable architectural theorem.

### 3. State-space models

The article explains the SSM family as maintaining a recurrent compressed state instead of materializing pairwise attention over all previous tokens. It highlights Mamba's input-selective state parameters and hardware-aware parallel scan, then Mamba-2's state-space duality (SSD) connection to structured forms of attention.

Primary-source qualification:
- Mamba's paper presents selective SSMs, linear sequence-length scaling and a hardware-aware parallel algorithm; results are tied to the paper's model sizes, tasks and experimental setup.
- Mamba-2's SSD framework establishes a specific mathematical relationship between selective SSMs and structured attention-like computations. “Transformers are SSMs” is the paper title, not a licence to claim that all Transformers and all SSMs are interchangeable.
- A compressed recurrent state creates a different memory/retrieval trade-off from explicit token-addressable KV representations. It is not accurate to say that SSMs categorically cannot retrieve exact details; the practical question is what information survives the state update and what the task requires.
- The article's “constant memory per token” wording is imprecise. State size can be independent of total sequence length for a given configuration, but memory and compute still depend on model dimensions, layers, batch size, implementation and other runtime state.

Gated DeltaNet should be treated as a related gated delta-rule / recurrent-linear-attention family, not merely described as a direct Mamba-2 upgrade. Its exact formulation and relation to Mamba-2 require the original paper.

### 4. Diffusion language models

The article contrasts left-to-right autoregressive decoding with iterative refinement of partially specified/noisy token sequences, potentially updating multiple positions per iteration.

Important distinctions:
- “multiple tokens per forward pass” is not equivalent to one-pass generation; diffusion decoding commonly requires multiple refinement iterations;
- parallelism is a property of the generation procedure and model objective, but total latency depends on iteration count, sequence length, hardware utilization, sampler, batching and quality target;
- quality trade-offs are task- and model-dependent; no universal claim that diffusion is better for creative tasks or autoregression for technical tasks follows from the architecture alone;
- speculative decoding is an inference-time draft/verify method that can preserve the target autoregressive distribution under its assumptions, whereas diffusion changes the model's generation formulation. They should not be collapsed into one technique.

Google's Gemini Diffusion page confirms an experimental text-diffusion model with iterative refinement and block generation. NVIDIA's Nemotron-Labs-Diffusion paper describes a tri-mode model combining autoregressive, diffusion and self-speculation modes; its reported speed and accuracy comparisons are benchmark- and hardware-specific.

### 5. JEPA and world models

The article introduces JEPA as predicting target representations in latent space rather than reconstructing every raw pixel or token. This can reduce pressure to model unpredictable surface-level detail and may support latent-space prediction/planning.

Corrections and boundaries:
- JEPA is a family/design principle, not one single universal architecture.
- The target encoder, predictor, representation objective and anti-collapse mechanisms must be described for the particular JEPA variant.
- “No decoder” is too categorical. VL-JEPA's paper explicitly includes a lightweight text decoder that is invoked when text output is needed; its central prediction target is nevertheless a continuous text embedding.
- A latent predictor is not automatically a world model with causal understanding, nor does latent prediction alone establish planning competence or continual learning.
- The article's analogy to human cognition is motivational, not evidence that the architecture reproduces human cognitive mechanisms.
- JEPA should be presented as a complementary representation/prediction approach, especially relevant to multimodal and embodied settings, not as a drop-in chatbot replacement.

### 6. Hybrid architectures

The article's strongest systems-level conclusion is that a single architecture need not dominate every workload. Hybrid systems can combine attention, recurrent/SSM components, sparse or linear attention, MoE routing, autoregressive decoding and diffusion-like generation.

The examples cited by the author (Jamba, Qwen3.5 and other vendor releases) require model-card and paper-level verification before their exact component composition, release status or measured advantages are taught as facts. Architecture labels alone do not establish comparative superiority.

## Claim-level evidence checks

| Article claim | Primary/official evidence checked | Editorial disposition |
|---|---|---|
| Mamba uses selective SSMs and linear-time sequence scaling | Gu & Dao, [Mamba (2023)](https://arxiv.org/abs/2312.00752) | Retain with paper-specific scope and benchmark caveats |
| Mamba-2 connects SSMs and structured attention through SSD | Dao & Gu, [Mamba-2 / SSD (2024)](https://arxiv.org/abs/2405.21060) | Retain; avoid universal equivalence |
| JEPA predicts in representation space | Chen et al., [VL-JEPA (2025/2026)](https://arxiv.org/abs/2512.10942) | Retain; distinguish variant and target representation |
| VL-JEPA has no decoder | VL-JEPA paper abstract | Correct: a lightweight text decoder is used when required |
| Diffusion text generation is an active research direction | [Google DeepMind Gemini Diffusion](https://deepmind.google/models/gemini-diffusion/) | Retain as experimental model; vendor-reported results |
| AR, diffusion and self-speculation can coexist in one model | Fu et al., [Nemotron-Labs-Diffusion (2026)](https://arxiv.org/abs/2607.05722) | Retain as a specific demonstrated tri-mode design; qualify performance |
| A three-year cycle predicts a post-Transformer transition | No supporting primary evidence identified | Do not integrate as a factual claim |
| Internet text is exhausted / scaling has hit a hard ceiling | Article-level synthesis; no adequate evidence audited here | Keep as a debated constraint, not a fact |
| JEPA implies causal world understanding, planning or continual learning | Not established by the inspected VL-JEPA evidence | Do not promote without task-specific evidence |

## Audit of existing LLM Lab coverage

The source is not being integrated into an empty architecture area. The current bilingual corpus already contains:

- `site/fr/hybrid-llm-architectures.qmd` / `site/en/hybrid-llm-architectures.qmd`: a Deepen case study of Nemotron 3/3.5, including Mamba-2, attention, MoE, GQA, MTP, precision and inference trade-offs. This is the natural existing destination for the SSM/hybrid part; the Glukhov article should not duplicate its explanation.
- `site/fr/jepa-platonic-representation.qmd` / `site/en/jepa-platonic-representation.qmd`: a dedicated JEPA/Platonic Representation Hypothesis treatment grounded in Balestriero–LeCun. The existing source review and primary-paper record already preserve this research line. Glukhov is a secondary overview, not a reason to create a second JEPA page.
- `site/fr/transformer-architectures.qmd` / `site/en/transformer-architectures.qmd`: a comparison of encoder, encoder–decoder and decoder-only Transformer configurations. It provides a baseline link, but does not itself cover all post-Transformer candidates.

The source catalogue already contains the Mayank Kejriwal JEPA overview and the Balestriero–LeCun primary paper. However, the bilingual JEPA/Platonic Representation page is specifically about the Balestriero–LeCun conditional-convergence theorem and spectral representation geometry; it is not a general JEPA architecture survey and does not currently cover I-JEPA or V-JEPA 2. The bilingual hybrid-architecture page does already cover Mamba-2 and Gated DeltaNet. The primary-source dossier records this narrower destination audit. No page is marked integrated solely because its title shares the term JEPA. Diffusion language models also lack a dedicated lesson in the audited destinations.

At the current registry snapshot, no dedicated canonical concept IDs were found for Mamba/SSMs, diffusion language models, JEPA as an architecture family, or world models. The source-level concept associations therefore reuse only existing comparison anchors (next-token prediction, self-attention, autoregressive generation, contextualized representation and the Platonic Representation Hypothesis). This is a source association, not approval to create or rename concepts.

## Primary-source verification and model-computation profiles

The follow-up primary-source audit is recorded separately in [the architecture evidence dossier](post-llm-architectures-primary-evidence-2026-12.md). It verifies Mamba, Mamba-2, Gated DeltaNet, D3PM, LLaDA, I-JEPA and V-JEPA 2 against their papers/publisher pages.

A material conceptual distinction emerged: **architecture, training objective and inference procedure are different axes**. Mamba, Mamba-2 and Gated DeltaNet can implement autoregressive next-token language models and therefore retain the existing conditional-distribution spine. LLaDA uses a discrete diffusion model distribution with a forward masking process and iterative reverse generation. I-JEPA predicts target representations and is explicitly non-generative; V-JEPA 2-AC adds an action-conditioned world-model component for demonstrated planning tasks.

The existing p_theta(x_t | x_<t) spine from the supplied architecture note should therefore remain canonical for the autoregressive language-model profile, not be generalized to all predictive architectures. The primary-source dossier proposes a small profile comparison abstraction (state-processing mechanism, prediction target, factorization/latent contract, objective, inference and scoring semantics, optional decoder/action head) that reuses the existing computational graph and does not create a parallel graph schema.

## Conceptual contribution to LLM Lab

The source exposes a useful architectural comparison space that is not represented by the current canonical concept registry as dedicated concepts:
- selective state-space models and recurrent state updates;
- diffusion-based language generation;
- joint-embedding predictive architectures;
- latent-space/world-model prediction;
- hybrid attention–SSM and multi-objective decoding designs.

These are **candidate concepts**, not canonical IDs. No concepts, domains, page IDs or route stages are created by this ingestion. Existing concepts such as next-token prediction and contextualized representations can provide comparison anchors after a proper page/registry audit.

## Recommended pedagogical integration

Do not insert this overview into the mandatory “build a GPT from scratch” path. It belongs in an optional Deepen / architecture-comparison resource.

A future learning sequence should make the shared comparison axes explicit:
1. What is the model's state at step t?
2. What information from the past remains directly accessible?
3. What object is predicted: next token, recurrent state, masked token set, or latent representation?
4. Is generation autoregressive, iterative-refinement, or not inherently text-generative?
5. What is parallelized: sequence processing, token prediction, expert activation, or verification?
6. What are the memory, compute, latency and fidelity trade-offs?
7. Which empirical task and evaluation protocol justify the claimed advantage?

The article should be linked as a landscape overview; the primary papers should own formal definitions, algorithms and empirical claims.

**Follow-up status (2026-12-03):** the seven academic primary papers used for the architecture comparison (Mamba, Mamba-2/SSD, Gated DeltaNet, D3PM, LLaDA, I-JEPA and V-JEPA 2) are now separately registered in `data/sources.yml` and covered by the [primary-source evidence dossier](post-llm-architectures-primary-evidence-2026-12.md). Official vendor/model pages used for additional model-specific checks remain link-only verification references in this review; they are not promoted to separate source records because no independent learner-facing claim currently depends on them.

## Distinctive explanatory perspectives worth preserving

The article contains several useful teaching intuitions that were not explicit in the initial seven-item extraction. They are not all new scientific results; their value is in making architectural differences visible and memorable. The formulations below are editorial paraphrases, not quotations.

### 1. Attention and selective recurrence both filter information, but they do not filter it in the same way

**Source locator:** “State space models”, paragraph beginning “The mechanism behind that efficiency is worth understanding”.

The author compares Mamba's input-selective state updates to the way attention's softmax decides what to emphasize. This is a productive bridge for a learner who already understands Q/K/V attention:

- In standard attention, query–key compatibility scores are normalized by softmax into weights. Those weights determine how much each position's value vector contributes to the current output.
- In a selective SSM, the current input controls parts of the recurrent state update: information can be written, propagated or forgotten as the sequence advances.
- Both mechanisms make information processing content-dependent. But attention forms a query-conditioned, position-addressable weighted read; a selective SSM updates a compressed recurrent memory. The analogy is about *selectivity*, not mathematical or operational equivalence.

**Pedagogical value:** connect a familiar attention intuition to a genuinely different sequence mechanism without suggesting that Mamba secretly computes ordinary softmax attention.

**Placement:** short comparative remark in the existing bilingual hybrid-architecture case study, adjacent to the Mamba explanation. Keep the full recurrence and derivation in the existing Deepen/Build material, not in the mandatory first-pass route.

### 2. The central SSM trade-off is not simply “fast versus slow”; it is compressed memory versus addressable history

**Source locator:** “State space models”, paragraph beginning “The tradeoff is structural, not just a training artifact”.

The article makes a concrete task-level distinction: a recurrent state summarizes the past, whereas attention-based KV representations can preserve individual past positions as addressable entries. This reframes the comparison from a headline complexity result to an information-access question.

The useful question is not whether an SSM can *ever* reproduce a detail. It is whether the information needed later survives the state update with enough fidelity for the task. Exact copying, quotation and citation impose different retrieval demands from summarization or extracting the gist of a long document. This is a tendency to evaluate, not a categorical ranking: actual performance depends on model, training, context, retrieval setup and implementation.

**Pedagogical value:** make the memory representation—not just asymptotic complexity—the explanatory center of the architecture comparison. It also gives learners a practical test for choosing evaluation tasks: include exact-retrieval and gist-oriented tasks separately.

**Placement:** integrate as a compact design trade-off in the existing hybrid-architecture page; link to the relevant retrieval/context evaluation material if a verified destination exists. Do not claim that all Transformers always win exact retrieval or that all SSMs lose it.

### 3. “Parallel tokens per pass” is not the same kind of parallelism as speculative decoding

**Source locator:** “Diffusion language models”, final paragraph beginning “It is worth separating this from inference-time tricks”.

This is one of the article's clearest distinctions. Speculative decoding is an inference-time acceleration strategy around an autoregressive target model: a draft is proposed and verified, with the target distribution preserved under the method's assumptions. Diffusion language modelling instead makes iterative denoising/refinement part of the generative model and its sampling procedure.

The shared surface description—several tokens can be processed in a forward pass—hides a different location in the system:
- speculative decoding changes how inference work is scheduled;
- diffusion changes the generative formulation and uses a reverse refinement process.

Neither should be described as “one-pass generation” merely because multiple positions are processed together.

**Pedagogical value:** teach learners to ask *where* parallelism enters: architecture/objective, sequence algorithm, expert activation, or inference optimization. This distinction prevents a common category error when comparing throughput claims.

**Placement:** concise contrast in an optional architecture-comparison resource or Deepen material. The full diffusion objective remains deferred until a dedicated learning objective and lesson scope are approved.

### 4. Latent prediction can avoid spending capacity on details that the task does not need

**Source locator:** “World models and JEPA”, paragraph beginning “The architectural difference from both transformers and diffusion models”.

The article's strongest JEPA intuition is not simply “predict meaning instead of words”. It is that a representation-prediction objective can focus learning on selected structure in a learned latent space rather than requiring reconstruction of every surface-level pixel or token. In principle, this can make prediction useful for downstream tasks such as planning without rendering every hypothetical future into a complete observation.

This intuition needs three qualifications:
- “meaning” is not guaranteed by the word *embedding*: the target representation and training objective determine what information is retained;
- ignoring surface detail is beneficial only when that detail is irrelevant to the downstream task; it can be harmful when exact reconstruction or fine-grained evidence matters;
- latent prediction alone does not establish a causal world model, planning competence or continual learning. Those require a specified action-conditioned model and task-level evidence.

The article's “missing decoder” contrast is also too categorical: the existing primary-source review records that VL-JEPA has an optional lightweight text decoder for producing text when needed.

**Pedagogical value:** expose the modelling choice hidden inside a prediction target: what information should the representation preserve, and what can safely be treated as nuisance variation?

**Placement:** a bounded extension to the existing JEPA/representation discussion, not a new general JEPA lesson. Preserve the distinction between representation prediction and action-conditioned world modelling.

### 5. Hybrid design is a workload-allocation problem, not merely a transitional compromise

**Source locator:** “What production systems are doing: hybrid architectures”, especially the paragraphs beginning “Different tasks have different requirements” and “A single architecture will not solve everything”.

The article's most durable systems-level perspective is that architectural components can be allocated according to the computation a workload needs: attention for addressable dependencies, recurrent mechanisms for efficient state evolution, sparse expert routing for conditional capacity, or iterative refinement for a different generation objective. The relevant unit of comparison is therefore not always “which model family wins?” but “which operation is expensive or valuable for this workload, and which mechanism implements it?”

This is a design hypothesis, not proof that any named hybrid is superior. A hybrid can also add routing, synchronization, memory and implementation costs. Every claimed benefit needs a task, baseline, hardware setup and evaluation protocol.

**Pedagogical value:** shift from a winner-takes-all architecture narrative to a decomposition of workload requirements and computational mechanisms.

**Placement:** synthesis point in the existing hybrid-architecture Deepen page. Avoid adding vendor-specific claims unless their model cards or primary evaluations are checked.

### Editorial disposition summary

| Insight | Keep as the learner-facing contribution | Destination decision |
|---|---|---|
| Attention selectivity vs recurrent selectivity | Shared intuition, different memory/read operations | Short remark in hybrid-architecture page |
| Compressed state vs addressable history | Retrieval fidelity is part of the architecture trade-off | Hybrid-architecture page; link to verified evaluation material |
| Diffusion vs speculative decoding | Same surface parallelism, different system layer and semantics | Optional comparison / Deepen; diffusion lesson remains deferred |
| Latent prediction vs surface reconstruction | Prediction target determines which information the model is trained to retain | Bounded JEPA extension |
| Hybrid design as workload allocation | Compare mechanisms against workload requirements, not only model labels | Hybrid-architecture synthesis |

These five points are **editorial syntheses of the inspected article**, not five additional primary-source claims. The technical boundaries above remain governed by the primary-evidence dossier. The article's forecasts about a three-year cycle, inevitable data exhaustion, or a categorical transition from pattern matching to understanding are not promoted as teaching facts.

## Next steps

- Audit the existing FR/EN Transformer and hybrid-architecture pages before proposing any page additions.
- Inspect existing Mamba, diffusion, JEPA and MoE references already present in the source register; avoid duplicate source records.
- Verify any remaining vendor-specific claims against the official model pages; register them separately only if a future lesson depends on their claims as independent evidence.
- Propose canonical concepts only after checking the concept registry and typed relation model with the owners of #416 and #1554.
- Keep the computational graph (#575) focused on actual operations and data dependencies; do not model an entire research taxonomy as one execution graph.
- Validate extraction and source-catalogue contracts, then inspect bilingual rendered pages before declaring pedagogical integration complete.

## Ingestion post-mortem

- **Access:** indexed retrieval of the English counterpart recovered enough structure to reconstruct the main argument, but not enough to claim a complete scan of the requested French version. Keeping the record partially scanned is the correct outcome.
- **Scientific correction:** primary-source checking caught a material overstatement about JEPA decoders. This demonstrates why the article cannot be used as the technical authority for its own architecture claims.
- **Deduplication:** the repository already has bilingual JEPA/Platonic Representation pages and a Nemotron/Mamba-2 hybrid-architecture case study. Mapping to these destinations avoids creating parallel lessons.
- **Coverage gap:** diffusion language models are not yet represented by a dedicated canonical lesson in the audited destinations. The extraction defers integration rather than forcing the topic into an unrelated page.
- **Model boundary:** no new concept, domain, computational node or curriculum stage was added. The article's explanatory graph remains source-local.
- **Validation:** an initial CI run caught malformed quoted inline mappings in the seven new primary-source identifiers; the YAML syntax was corrected. The source-catalogue validator, Python quality/domain checks and test suite then passed (876 passed, 1 skipped, 1 warning). The final follow-up commit changed only this source-review prose; no `site/` page or rendering input was modified. The Quarto run on the preceding equivalent site tree was cancelled during full-site rendering when that documentation-only commit arrived. No page-render/browser result is claimed for this source-only PR; this is not a learner-page change.

## Rights

No permission to reproduce article text, figures, code or datasets was established. Preserve concise paraphrase, attribution and outbound links only.
