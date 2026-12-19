# Source review — Mistral AI, “Mistral 5. Nano and Flash”

**Source ID:** `mistral-5-nano-flash-2026-12`  
**Creator / publisher:** Mistral AI  
**Publication date:** 17 December 2026  
**Review date:** 19 December 2026  
**Canonical URL:** https://mistral.ai/news/mistral-5/  
**Source type / language / audience:** Company research announcement / English / practitioners and researchers

## 1. Scope, provenance and scan status

The publisher's complete article text, both official Hugging Face model cards, Mistral's model documentation and the official license file were inspected. Model weights/configuration tensors, original benchmark protocols and comments were not independently audited. The article's original charts and embedded media were not inspected as assets.

| Component | Status | Coverage and evidence | Limitations |
|---|---|---|---|
| Author-authored text | scanned | Complete article text, including embedded model summaries | Vendor claims not independently reproduced |
| Figures/media | not-inspected | Captions and surrounding descriptions only | Original assets and chart data not audited |
| Code/data | not-inspected | No benchmark datasets or model weights retrieved | No local reproduction |
| Comments/community | not-inspected | None | No discussion scan |
| Linked resources | partially-scanned | Both official model cards, Mistral model documentation and the official license file inspected | Underlying weights/configuration tensors and original benchmark protocols not audited |
| Metadata/version | partially-scanned | Title, author and publication date verified | No version/revision identifier |
| Licence/reuse rights | scanned | Full `LICENSE.md` inspected in the official Nano model repository | Legal interpretation/application to a particular organization still requires counsel |

**Overall status: partially-scanned.** The article, model cards and license text were inspected; original visual assets, underlying model files and benchmark protocols remain unverified.

## 2. Atomic contribution inventory

Structured extraction: [`data/extractions/mistral-5-nano-flash-2026-12.yml`](../../data/extractions/mistral-5-nano-flash-2026-12.yml).

| Item | Contribution | Evidence confidence | Disposition |
|---|---|---|---|
| Model specifications | Nano 95.2B/6.7B active; Flash 422.1B/24.1B active; hybrid GDP linear-attention + sparse MQA, sparse MoE routing and serving reference requirements | model-card-reported | case-study |
| Internal agentic evaluation | 77% pass@1 on 200 held-out PR tasks; separate 301-task multi-turn benchmark | unverified | case-study |
| External coding evaluations | Surge AI win rates and FrontierCode 2.0 summary | unverified | defer |
| Science and engineering | Physics, RTL chip design and mechanical CAD claims | unverified | defer |
| Cybersecurity and refusal | Artificial Analysis defensive Cyber Index results and malicious-request refusal claims | preliminary model-card results | case-study |
| License and pricing | Preview API prices and license summary | unverified | defer |

### Three-level editorial reading

- **Information:** the announcement presents two sparse MoE models with different reported parameter scales, workload positioning and preview API prices.
- **Understanding:** it connects model selection to active parameter count, inference cost, latency, agentic task performance and infrastructure control. The distinction between total and active parameters is the most reusable technical point, but it does not determine the complete memory footprint.
- **Perspective:** Mistral frames open-weight efficiency as a route to organization-controlled AI for coding, scientific/industrial work and cyber defense. This is a strategic position, not proof of universal superiority or comprehensive safety.

## 3. Technical assessment

### What is useful

- Nano is reported at 95B total parameters and 7B active; Flash at 422B total and 24B active. Both are described as open-weight MoE models.
- The article distinguishes static public benchmarks from task-oriented, multi-turn evaluations based on internal engineering work.
- The 200 held-out merged PR tasks provide a useful example of building an evaluation from verifiable work products, subject to protocol scrutiny.
- The use cases span software engineering, financial knowledge work, theoretical physics, chip design, CAD and defensive cybersecurity.

### Claims requiring qualification

- **Active parameters are not memory footprint.** Weight storage, quantization, KV cache, runtime overhead, context length and throughput targets affect deployment requirements.
- **Single-Hopper deployment:** Nano's model card specifies MXFP4 weights and one H100 or H200 (the table labels the hardware requirement FP8); its serving example enables a 1,048,576-token context. This is a vendor reference configuration, not a guarantee of production throughput or memory headroom. Flash is listed for 8 H100, 4 H200, 2 B200 or 2 B300.
- **Internal coding benchmark:** the reported 77% pass@1 is not comparable without task selection, harness, tool permissions, retry policy, scoring rubric and contamination controls.
- **Multi-turn benchmark:** a strict task-specific rubric is useful, but the article does not publish enough detail to audit grading reliability or task distribution.
- **Third-party win rates:** the article's Surge AI results are publisher summaries; inspect the original report and exact model versions.
- **Safety:** refusal rates do not establish comprehensive cyber safety. Measure legitimate defensive-task coverage, false refusals and robustness as well.
- **License:** the official `LICENSE.md` was inspected. It sets attribution and commercial-use conditions, including a separate-agreement trigger for specified large organizations and model-as-a-service operators. Whether those conditions apply to a particular organization or product still requires legal interpretation.

### Not established by this review

No independent conclusion is made about superiority over competing models, frontier status, safety leadership, production throughput or exact production memory requirements. The model cards provide reference hardware and checkpoint details, not independently measured production profiles. The 40.4 Artificial Analysis Intelligence Index score is recorded as a publisher-reported figure, not independently verified here.

## 4. Source-local knowledge model

The article's implicit decision chain is:

`architecture and active capacity → workload-specific capability → inference cost and deployment constraints → operational suitability`

Its evaluation chain is:

`task construction → agent execution → task-specific scoring → comparative claim`

These are reviewer reconstructions, not formal models published by Mistral. They must remain distinct from the canonical LLM Lab concept graph.

## 5. Source teaching route

1. Introduce Nano and Flash and their reported parameter scales.
2. Frame efficiency as intelligence relative to model size, cost and deployment footprint.
3. Examine Mistral's internal PR and multi-turn evaluations.
4. Compare coding and professional knowledge-work task families.
5. Review the science and engineering claims.
6. Discuss defensive cybersecurity, refusal behavior and access controls.

The article is a product/research announcement, not a tutorial. It does not derive MoE routing, explain active parameter accounting, provide a reproducible inference setup or publish complete benchmark protocols.

## 6. Differential comparison with existing LLM Lab resources

A targeted inspection of the current repository establishes substantial overlap for the architecture and inference claims. This is a bounded comparison of the most relevant resources, not an exhaustive audit of every page.

| Learner question | Existing canonical treatment | What Mistral adds | Decision |
|---|---|---|---|
| What do total and active MoE parameters mean? | `site/fr/hybrid-llm-architectures.qmd` (and bilingual counterpart) already explains expert routing, total versus active parameters, and why inactive experts still have to be stored or made accessible. It also covers communication and memory implications. | A contemporary scale contrast: Nano 95B/7B and Flash 422B/24B, subject to model-card verification. | **Do not duplicate the mechanism.** Keep the two models as a dated industry case study; verify exact parameter accounting before adding numerical examples to the lesson. |
| What determines actual inference memory? | `docs/source-reviews/raschka-llm-memory-calculator-2026-12.md` distinguishes resident weights, KV cache, precision and omitted runtime/activation/workspace overhead. `docs/source-syntheses/model-compression-2026-11.md` separates checkpoint compression, execution memory and acceleration. | The Nano single-Hopper positioning and cost claims invite a deployment comparison, but do not publish enough configuration detail to calculate a reproducible footprint. | **No memory estimate from active parameters alone.** Compare full resident weights, quantization metadata, KV cache, runtime buffers, context, batch and device placement. |
| How do prefill and decode differ? | `docs/audits/training-inference-concepts-2026-11-06.md`, `site/fr/revision-inference-generation.qmd` and the generation lesson already distinguish prefill, incremental decode and KV caching. | The announcement markets inference efficiency and model size/cost, without an operational breakdown of TTFT, TPOT or workload-specific throughput. | Reuse existing definitions. If deployment evidence becomes available, add measurements to a model-comparison case study, not a second explanation of inference phases. |
| How should an agentic coding benchmark be designed? | `docs/experiments/knowledge-update-behavioural-benchmark-protocol.md` is a project protocol for behavioural knowledge-update tests, not a coding-agent benchmark. The existing evaluation lessons provide general experimental framing but do not independently validate Mistral's task suite. | 200 held-out merged-PR tasks, 77% pass@1, and a separate 301-task multi-turn coding/knowledge-work suite. | **Genuine complementary case study.** Retain task-level claims, but require task sampling, repository contamination controls, agent harness, tool permissions, retries, budget, rubric, grader reliability and uncertainty before comparison. |
| What do third-party win rates establish? | Existing evaluation resources emphasize task definition and reproducibility; no inspected project resource independently reproduces the cited Surge AI comparisons. | Reported blind-reviewer win rates and summaries of FrontierCode 2.0 and other suites. | Keep as publisher-reported evidence. Inspect original reports, exact model versions, judge protocol, tie handling and confidence intervals. |
| How should cyber safety be evaluated? | Existing project safety/evaluation material treats safety claims as protocol-dependent; no direct independent reproduction was found in this bounded pass. | Refusal and defensive-cyber benchmark claims, plus gated access for selected security users. | A possible critical-evaluation example only. Measure defensive-task completion, false refusals, robustness and misuse resistance separately. |

### Key distinction: active compute is not resident memory

For sparse MoE models, active parameters are primarily a per-token computation descriptor. They do not imply that only those weights need to be resident: the router may select different experts across tokens, and deployment may require all experts or a distributed/offloaded subset to remain accessible. Actual memory depends on total stored weights and their representation, plus KV cache and runtime state. This is already stated in the hybrid-architecture lesson and is reinforced by the Raschka memory-calculator review. The Mistral figures therefore illustrate the distinction; they do not add a new mechanism.

### Evaluation protocol gap

The Mistral announcement's held-out PR tasks are a useful candidate for a practical agentic-evaluation case study, but a percentage alone is not a portable capability measure. At minimum, a reproducible comparison needs:
- benchmark version, task sampling and exclusion rules;
- repository/task contamination controls and time boundary;
- exact model snapshot, system prompt and agent harness;
- tool availability, execution environment, time/token/compute budget and retry policy;
- pass/fail rubric, grader type, adjudication and inter-rater reliability;
- number of independent runs, uncertainty and per-task error analysis.

The reported 77% pass@1 must not be compared directly with a static coding benchmark or a different agent harness. The 301-task multi-turn suite is a separate evaluation and should not be pooled with the PR benchmark.

### Differential conclusion

The MoE and inference explanations are **already covered** by the hybrid architecture, generation and memory resources. The Mistral source contributes fresh product-specific specifications and a concrete, vendor-reported agentic-evaluation example. Its best project role is therefore a dated industry case study and a prompt for protocol inspection—not a new MoE lesson, inference concept, memory formula or learner-route stage.

## 7. Integration decision

Register the release and preserve its claims with explicit vendor provenance. Retain the internal agentic-evaluation design as a potential case study. The targeted comparison found no justification for a new canonical MoE or inference lesson. Defer any learner-facing addition until benchmark protocols and reproducibility conditions have been checked; model cards and license text have now been inspected.

## 8. Visual assets and rights

The page contains charts and embedded images, but original assets, creators and reuse terms were not inspected. Link-only treatment is retained. No existing project visual is changed or removed.

## 9. Validation evidence

The source record, structured extraction and review are committed on the ingestion branch. No schema validator, Quarto build, bilingual render or independent benchmark reproduction was run. These checks remain pending.

## 10. Open questions and next actions

1. Inspect primary protocols for Mistral's internal PR and 301-task suites, Surge AI, FrontierCode, CritPt, NVIDIA CVDP and Agentic CAD-QA.
2. Check exact model snapshots, harnesses and evaluation conditions behind the Artificial Analysis indexes and vendor comparisons, including the distinction between FrontierCode 2.0-AA and FrontierCode 2.0.
3. Inspect the published vLLM fork/configuration and, if useful, reproduce serving on suitable hardware; no deployment experiment is part of this ingestion.
4. If primary protocols become available, add a separate protocol-level comparison; do not reopen the completed content-overlap review unless canonical lessons change.


## 11. Model-card and serving evidence addendum (19 December 2026)

Both official Hugging Face model cards and Mistral's model documentation were inspected after the initial article review.

### Model configuration and architecture disclosed by the cards and official serving repository

| Property | Nano Preview | Flash Preview |
|---|---:|---:|
| Total parameters | 95.2B | 422.1B |
| Active parameters | 6.7B | 24.1B |
| Context / maximum output | 1M / 256K tokens | 1M / 256K tokens |
| Input/output modalities | Text + image / text | Text + image / text |
| Tokenizer | n4-v6, ~262K vocabulary | n4-v6, ~262K vocabulary |
| Reasoning effort | Low / High / Max (High default) | Low / High / Max (High default) |
| Checkpoint size (official serving repo) | ~58 GiB MXFP4 | ~241 GiB MXFP4 |
| Reference hardware (official serving repo) | 1x H100/H200 or 1x Blackwell | 8x H100, 4x H200, 2x minimum / 4x recommended Blackwell |
| Serving parallelism | TP=1 | TP=8 on H100, TP=4 on H200/4x Blackwell, TP=2 minimum on 2x Blackwell |

The cards describe both models as pretrained from scratch with no base model, using a two-phase 70/30 data curriculum; Nano reports 21T training tokens and Flash reports 30T tokens, both at sequence length 8,192. Flash additionally discloses a pretraining mix of 91.31% Mistral data and 8.69% NVIDIA data. Both use a hybrid architecture with 512 routed experts, top-10 expert selection, a shared expert, shortcut MoE, multi-token prediction (MTP), and a GDP linear-attention hybrid. The reported depth differs: 72 sublayers for Nano and 92 for Flash. The cards state MXFP8 training precision; Nano's checkpoint is listed as MXFP4, while its hardware line specifies H100/H200 (FP8). Flash's card does not provide a matching single precision field in the specification table. These distinctions must not be collapsed into one generic "model precision" value.

The model cards recommend Mistral's maintained vLLM fork. Its official README reports approximate MXFP4 checkpoint sizes of 58 GiB for Nano and 241 GiB for Flash. The README lists Nano at one Hopper or Blackwell GPU (TP=1), and Flash at 8x H100, 4x H200, or 2x minimum / 4x recommended Blackwell GPUs. It describes a hybrid GDP + sparse-MQA design, 512 routed experts (10 active plus one shared), and built-in three-token MTP. It also documents an FP8 KV-cache default and provides illustrative full-context concurrency figures on GB300. These are reference implementation claims, not independently measured production SLAs; actual memory headroom, throughput, latency, concurrency and cost still depend on serving settings and workload.

### Benchmark evidence clarified by the cards

The model cards publish Artificial Analysis Index v5.0.2, Coding Agent Index v2.1 and preliminary Cyber Index v1 tables. The scores are useful as dated, externally hosted benchmark evidence, but the model cards themselves are authored by Mistral and the benchmark tables remain subject to the benchmark provider's methodology and harness choices.

- Flash: Intelligence Index 40.4; Coding Agent Index 43.1; preliminary Cyber Index 65.0.
- Nano: Intelligence Index 35.7; Coding Agent Index 31.1; preliminary Cyber Index 64.4.
- The Coding Agent Index is defined as an equal-weight average of Terminal-Bench 4.1, SWE-Atlas-QnA-AA and FrontierCode 2.0, each executed in an agent harness. The cards explicitly identify differing harnesses for competing models in some comparisons. Do not treat the index as a model-only measurement independent of its harness. The separate Intelligence Index table reports FrontierCode 2.0-AA values (Nano 28.2, Flash 24.9), while the Coding Agent Index table reports FrontierCode 2.0 values (Nano 19.2, Flash 24.7). A Hugging Face discussion explains that these are different benchmark variants; do not interpret the differing values as a direct contradiction or combine them.
- The Cyber Index is marked preliminary and averages three defensive source-code evaluations: CWE-Bench-AA, DeepsecBench-AA (F2) and CyberGym-E2E-AA. It is not a general measure of cyber safety or offensive capability.
- The cards report 97.7%–100% refusal rates on malicious cyber-request subsets from StrongREJECT, JailbreakBench and AgentHarm. External red teaming is still ongoing; the cards acknowledge limitations and recommend human review for high-impact agentic actions.

These disclosures sharpen the earlier assessment: there is more benchmark detail than the launch article alone provides, but task definitions, model snapshots, harness versions, statistical uncertainty and full external reports still need inspection. The refusal-rate figures must remain separate from defensive-task completion and false-refusal performance.

### License status

The full `LICENSE.md` in the official Nano repository was inspected. It grants broad rights to use, copy, modify, distribute, sublicense, sell, deploy and further train the model, subject to attribution and a commercial-agreement trigger. A separate agreement is required before any use of the model or derivatives for a licensee/affiliate operating a Model-as-a-Service business, or where aggregate revenue exceeds USD 1B over any consecutive 12 months. The definition of Model-as-a-Service requires third-party access for inference or post-training with meaningful control over inputs, parameters or training data; it excludes end-user products whose model capability is embedded solely in specific features/harnesses and mere relaying to models hosted by others. The trigger does not apply to temporary internal testing/evaluation/benchmarking that does not expose the model to third parties, or use through Mistral's official products. The license includes an attribution requirement, third-party-rights restriction and an as-is/no-warranty/liability disclaimer. This is a modified MIT license, not an unrestricted MIT grant; do not equate it with OSI approval. The legal effect for a particular organization remains a counsel question.

### Integration decision after model-card inspection

The cards provide enough architecture and serving detail for a richer dated case study, but not a reason to duplicate the existing MoE, inference-memory or generation lessons. The new reusable comparison is the combination of hybrid linear attention + sparse MoE + MTP, tied to concrete serving constraints and evaluation harnesses. Preserve it in this source review only. No canonical concept, page or learner route is added.


### License text verification record

Primary license source: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md (official Mistral model repository). The file is shared by the Nano and Flash repositories as the named Mistral 5 license. Its exact operative conditions are summarized above. This review records the text but does not provide legal advice.


The official serving implementation also resolves the approximate checkpoint-storage question: it reports ~58 GiB for Nano and ~241 GiB for Flash in MXFP4. This is the weight checkpoint footprint, not the complete runtime memory budget. Its README says the default KV cache is FP8 and gives example full-context concurrency on GB300; those figures are hardware- and configuration-specific and should not be generalized to other accelerators or workloads. Source: https://github.com/mistral/Mistral5-NemoChonk-Preview.
