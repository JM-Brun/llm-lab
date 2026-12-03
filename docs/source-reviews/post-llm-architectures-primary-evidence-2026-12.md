# Primary-source audit — sequence architectures, diffusion language models and JEPA

Date: 2026-12-03
Scope: targeted verification of the technical claims used in the Glukhov overview review. This is a bounded primary-source audit, not a systematic literature review.

## Executive finding

The comparison must not collapse architecture, training objective and inference procedure into one axis.

| Family / example | Sequence-processing architecture | Training target/objective | Inference / output |
|---|---|---|---|
| Transformer autoregressive LM | Causal self-attention | Next-token likelihood / cross-entropy | Left-to-right token sampling or search |
| Mamba LM | Selective recurrent SSM; hardware-aware scan | Can retain autoregressive next-token language modelling | Recurrent autoregressive token generation |
| Mamba-2 | SSM layer designed through structured state-space duality | Can retain autoregressive next-token language modelling | Recurrent/state-space decode; parallel multi-token processing in training/prefill |
| Gated DeltaNet | Gated delta-rule recurrent linear-attention mechanism | Evaluated as language models with standard language-modeling and downstream tasks | Recurrent or hybrid attention/SSM variants |
| Discrete diffusion LM (LLaDA) | Transformer mask predictor; full-sequence masked-token prediction | Denoising/masked-token cross-entropy linked to a likelihood bound | Iterative reverse masking/refinement; conditional likelihood can be estimated with a bound |
| I-JEPA | Context encoder, target encoder and predictor in representation space | Predict target-block representations; non-generative self-supervised learning | Representation extraction / downstream task heads |
| V-JEPA 2 / V-JEPA 2-AC | Video JEPA plus action-conditioned latent predictor for the world-model variant | Predict future latent representations; V-JEPA 2-AC is post-trained with robot interaction data | Video understanding/prediction; action-conditioned planning in demonstrated robot tasks |

This is a conceptual comparison of representative designs, not a claim that every member of each family has identical training or inference semantics.

## 1. Mamba — selective state-space sequence modelling

**Primary source:** Albert Gu and Tri Dao, *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*, arXiv:2312.00752 (submitted 2023-12-01; v2 2024-05-31).  
Link: https://arxiv.org/abs/2312.00752

The paper identifies content-based reasoning as a weakness of earlier subquadratic sequence models and makes SSM parameters input-dependent. The resulting selective mechanism can propagate or forget information according to the current token. The authors also introduce a hardware-aware parallel algorithm in recurrent mode.

**What this supports**
- Mamba is a sequence-processing backbone based on selective state-space layers.
- Its state update is input-dependent rather than a fixed linear time-invariant recurrence.
- The paper's algorithm has linear sequence-length scaling and reports measured throughput/quality results in its own configurations.

**What it does not support**
- A blanket claim that every Mamba implementation is faster than every Transformer.
- An architecture-independent guarantee of constant end-to-end memory or latency.
- A claim that Mamba inherently changes the language-model objective away from next-token prediction.

**Relation to the computational spine:** Mamba can implement the internal function that produces autoregressive next-token logits. It changes the sequence-processing mechanism, not necessarily the probabilistic factorization or the generation/scoring/training branches.

## 2. Mamba-2 — structured state-space duality

**Primary source:** Tri Dao and Albert Gu, *Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality*, arXiv:2405.21060; ICML 2024, PMLR 235.  
Link: https://arxiv.org/abs/2405.21060  
Published proceedings: https://proceedings.mlr.press/v235/dao24a.html

The paper develops theoretical connections between SSMs and variants of attention through structured semiseparable matrices. Its SSD framework motivates Mamba-2, whose core layer is a refinement of Mamba's selective SSM. The paper reports a 2–8× speed improvement for the core layer under its evaluated settings and competitive language-modelling performance.

**What this supports**
- There is a mathematically specific connection between structured SSM computations and certain attention variants.
- The recurrent and attention-like views can yield different algorithms for related structured operators.
- Mamba-2's architecture and implementation exploit this duality.

**What it does not support**
- Arbitrary Transformers are equivalent to arbitrary SSMs.
- All attention layers can be replaced by an SSM without task- or configuration-dependent consequences.
- The paper's core-layer speedup is a universal end-to-end serving speedup.

**Relation to the computational spine:** like Mamba, Mamba-2 can preserve the autoregressive conditional distribution and therefore reuse the existing generation/scoring/training semantics.

## 3. Gated DeltaNet — gating plus delta-rule memory updates

**Primary source:** Songlin Yang, Jan Kautz and Ali Hatamizadeh, *Gated Delta Networks: Improving Mamba2 with Delta Rule*, ICLR 2025.  
Link: https://arxiv.org/abs/2412.06464  
Proceedings: https://openreview.net/forum?id=1eD4YcK9Jj

The paper combines two mechanisms:
- gating for adaptive memory erasure/forgetting;
- delta-rule updates for targeted memory modification.

It derives a parallel training algorithm and evaluates Gated DeltaNet against Mamba-2 and DeltaNet across language modelling, commonsense reasoning, in-context retrieval, length extrapolation and long-context understanding. It also explores hybrid variants that add sliding-window attention or Mamba-2 layers.

**Editorial correction:** this is not simply “Mamba-2 with a better gate” or a direct version upgrade. The delta rule changes the memory-write/update mechanism; gating and delta updates are described as complementary.

**Evidence boundary:** reported benchmark advantages belong to the paper's model sizes, training setup, tasks and evaluation protocol. They do not establish universal superiority.

**Relation to the computational spine:** Gated DeltaNet is another candidate internal sequence-processing mechanism for autoregressive language modelling. It does not by itself define a new model-distribution factorization.

## 4. Discrete diffusion foundations — D3PM

**Primary source:** Jacob Austin et al., *Structured Denoising Diffusion Models in Discrete State-Spaces*, arXiv:2107.03006 (2021).  
Link: https://arxiv.org/abs/2107.03006

D3PM generalizes discrete diffusion by defining categorical transition matrices for the forward corruption process. The paper considers transition structures inspired by continuous Gaussian kernels, embedding-space neighbors and absorbing states. It explicitly connects discrete diffusion choices with autoregressive and mask-based generative models.

**What this supports**
- Diffusion over discrete token spaces requires a discrete corruption/noising process, not simply continuous Gaussian noise applied to token IDs.
- The transition matrix/noise process is a substantive modelling decision.
- Absorbing-state masking provides one route to connect discrete diffusion and masked-token prediction.

**What it does not support**
- One unique universal diffusion-language-model objective.
- The claim that all diffusion LMs use the same mask schedule, reverse process or sampler.
- A guarantee that iterative generation is faster than autoregressive decoding.

## 5. LLaDA — large-scale masked diffusion language modelling

**Primary source:** Shen Nie et al., *Large Language Diffusion Models*, arXiv:2502.09992; NeurIPS 2025.  
Link: https://arxiv.org/abs/2502.09992  
Proceedings: https://proceedings.neurips.cc/paper_files/paper/2025/hash/48b383b24230e0e6e649d9c98dae4d8c-Abstract-Conference.html

LLaDA defines a model distribution through a forward masking process and a reverse generation process. A Transformer mask predictor predicts all masked positions from a partially masked sequence. Its training objective is cross-entropy on masked tokens, with a stated likelihood-bound interpretation. Inference starts from a fully masked response and iteratively predicts/refines masked positions. The number of sampling steps and generation length are hyperparameters that affect the efficiency/quality trade-off. The paper also describes conditional-likelihood evaluation using a bound/estimator.

**Important distinction**
- The underlying predictor is Transformer-based, but the generative factorization is not the standard left-to-right autoregressive factorization.
- “Parallel token prediction” does not mean one-pass generation: the reverse process is iterative.
- LLaDA shows that a diffusion LM can be trained and evaluated as a probabilistic generative model; it does not imply that every JEPA or latent predictor defines a text distribution.
- Comparisons with autoregressive models are tied to the authors' baselines and benchmarks.

**Relation to the computational spine:** LLaDA requires a separate generative-model branch. It still has training, inference and likelihood/scoring questions, but these must be defined around its forward corruption and reverse denoising process rather than copied from the autoregressive next-token spine.

## 6. I-JEPA — non-generative representation prediction

**Primary source:** Mahmoud Assran et al., *Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture*, CVPR 2023; arXiv:2301.08243.  
Link: https://arxiv.org/abs/2301.08243  
Publisher: https://openaccess.thecvf.com/content/CVPR2023/html/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.html

I-JEPA predicts representations of target image blocks from a context block. The paper describes it as a non-generative self-supervised learning approach. Its masking strategy is chosen to encourage semantic representations through sufficiently large target regions and informative spatially distributed context.

**What this supports**
- JEPA's prediction target can be a representation rather than raw pixels or text tokens.
- The learning objective and representation architecture matter; “predict in latent space” is not a complete specification.
- I-JEPA is not, by itself, a general text-generation model.

**What it does not support**
- A claim that every JEPA model has no decoder or no downstream generative component.
- A claim that latent prediction alone proves causal understanding or planning.

## 7. V-JEPA 2 — prediction and action-conditioned planning

**Primary source:** Mido Assran et al., *V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning*, arXiv:2506.09985 (2025).  
Link: https://arxiv.org/abs/2506.09985  
Official research page: https://ai.meta.com/research/publications/v-jepa-2-self-supervised-video-models-enable-understanding-prediction-and-planning/

The work first pretrains an action-free V-JEPA 2 on video and image data. It then post-trains an action-conditioned world-model variant, V-JEPA 2-AC, using robot interaction/video data. The paper reports planning and pick-and-place demonstrations on Franka arms in two labs.

**Correction to broad JEPA scepticism:** JEPA does not automatically imply a world model or planning capability, but V-JEPA 2-AC is evidence that a JEPA-derived latent predictor can be extended into an action-conditioned world model and used for planning in specific physical tasks.

**Evidence boundary:** this is a demonstrated research system under the paper's training and evaluation conditions, not evidence of general-purpose causal reasoning or universal robotic competence.

## 8. Implications for LLM Lab's canonical computational model

The existing computational spine in the uploaded architecture note is sound as an **autoregressive language-model profile**:

\[
p_\theta(x_t\mid x_{<t}) =
\operatorname{softmax}(f_\theta(x_{<t}))
\]

Its generation, observed-target scoring and training branches are siblings around the same next-token conditional distribution.

It should not be labelled as a universal computational spine for every predictive architecture.

### Required architecture profiles

**A. Autoregressive token model**

\[
p_\theta(x_{1:T}) = \prod_{t=1}^{T}
p_\theta(x_t\mid x_{<t})
\]

- Transformer, Mamba, Mamba-2 and Gated DeltaNet can differ in internal sequence processing while retaining this factorization.
- Generation, scoring and training reuse the existing shared-distribution semantics.
- Hybrid attention/SSM/MoE designs can still instantiate this profile.

**B. Discrete diffusion language model**

\[
x_T \sim q(x_T\mid x_0),\qquad
p_\theta(x_0) \text{ induced by a learned reverse process}
\]

- Training defines a corruption process and denoising objective.
- Inference simulates a reverse iterative process.
- Scoring requires the model's likelihood or a documented bound/estimator.
- Do not map the autoregressive token-by-token loop onto this profile.

**C. Joint-embedding predictive architecture**

\[
\hat z_{\mathrm{target}} =
g_\theta(z_{\mathrm{context}}, c)
\]

- Training predicts a target representation under a particular anti-collapse/teacher-target design.
- The output is a latent representation, not inherently a normalized vocabulary distribution.
- A downstream decoder or aligned model may support text output, but it is an additional component and must be represented explicitly.
- World-model planning requires a transition/predictor conditioned on actions or controls and an evaluation protocol for planning; it is not implied by JEPA's name alone.

### Modelling recommendation

Keep the existing autoregressive computational spine and its generation/scoring/training branches intact. Introduce a small **model-computation profile** abstraction that records, for each family:
1. sequence/state-processing mechanism;
2. prediction target;
3. probabilistic factorization or latent prediction contract;
4. training objective;
5. inference procedure;
6. scoring/evaluation semantics;
7. optional decoder, action model or other downstream head.

Do not force all families into one universal token-distribution graph. The shared abstraction should compare profiles while each profile retains its own mathematically valid computation graph.

This should be coordinated with the existing computational-graph work (#575 and its implementation follow-ups), not implemented as a parallel graph schema. The profile is a comparison/projection layer, not a replacement for the canonical computational graph.

## 9. Integration decisions

| Topic | Existing destination / decision |
|---|---|
| Mamba / Mamba-2 | Reuse the existing bilingual hybrid architecture case study; distinguish layer mechanism from objective |
| Gated DeltaNet | Coordinate with existing issue #266 candidate on hybrid memory/attention/experts; no new parallel source-curation issue |
| Diffusion LM / LLaDA | No dedicated lesson identified in the audited bilingual destinations; defer page creation pending a specific learning objective |
| D3PM | Primary mathematical foundation for the discrete-diffusion candidate; defer learner-page mapping |
| I-JEPA | Reuse existing bilingual JEPA/Platonic Representation treatment |
| V-JEPA 2 / world models | Extend the existing JEPA review only if its current scope needs the action-conditioned world-model distinction; do not silently broaden its claims |
| Glukhov overview | Keep as secondary landscape reading, not the technical authority |

## 11. Audit of current LLM Lab destinations

The bilingual hybrid architecture case study already covers the relevant Mamba-2 / attention / MoE trade-offs and explicitly mentions Gated DeltaNet in its current content. Therefore, the Glukhov article and these primary sources should enrich that existing treatment rather than create a parallel Mamba/DeltaNet lesson.

The bilingual JEPA/Platonic Representation page has a narrower scope than a general JEPA survey: it develops the Balestriero–LeCun conditional-convergence theorem, positive-pair graphs and spectral representation geometry. It does **not** currently discuss I-JEPA's original image-block prediction design or V-JEPA 2's video/world-model/action-conditioned planning results. Do not mark those sources as already integrated merely because the page title contains JEPA.

Consequently:
- Mamba, Mamba-2 and Gated DeltaNet can be associated with the existing hybrid architecture pages.
- D3PM and LLaDA remain reviewed primary evidence without a learner-page destination until a diffusion-LM learning objective and lesson scope are approved.
- I-JEPA and V-JEPA 2 remain reviewed primary evidence without a page destination. Their possible use in a future JEPA/world-model comparison requires a separate scope decision.
- No learner-facing page was modified in this ingestion PR.

## 10. Limits of this audit

- This is a focused primary-source audit based on the accessible paper abstracts, selected paper sections and official publisher/research pages. It is not a full reproduction of experiments.
- No code, weights, training runs or benchmark results were independently executed.
- Hardware speedups and model-quality comparisons remain paper-reported.
- No claims about current production adoption are inferred from these research papers.
- Licence and reuse rights for figures/code are not established by this technical review.
