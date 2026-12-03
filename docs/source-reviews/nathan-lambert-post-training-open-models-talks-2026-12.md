# Source review — Nathan Lambert, recent talks on post-training and open models

**Accessed:** 2026-12-03  
**Publication date:** 2026-11-30  
**Canonical source:** https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post  
**Source ID:** `nathan-lambert-interconnects-post-training-open-models-talks-2026`

## Scope and access

**Review status:** partial article-level scan; linked talk materials remain unreviewed. This distinction is also recorded in the canonical source catalogue and extraction metadata.

The exact article was retrieved through its indexed full-body result. Direct page retrieval was unavailable. The indexed author-authored body includes the introduction, three talk descriptions, six numbered research questions and closing notes.

This is a **pointer/roundup post**, not a paper or a technical tutorial. The three linked talks, slide decks, recordings, embedded Slide 18 and related economic article were not inspected in this pass. Their content must not be inferred from the short descriptions.

## Extracted contribution

### 1. Post-training research agenda

The first talk, *Pushing Frontiers in Open Language Model Post-Training*, identifies six areas that Lambert considers underexplored:

1. Harness specialization and design for context management.
2. Character training and its effects on safety, trust and diffusion.
3. Open-source RL environments and scalable open-data methods.
4. Reasoning efficiency in RL.
5. Principled scaling laws and experimental methodology for RL.
6. Scaling laws and research axes for multi-LLM systems.

The list is useful as an **author-attributed research agenda**. It is not evidence that these topics are absent from the literature, nor a systematic ranking of field-wide priorities.

Lambert also characterizes post-training as having moved from a relatively lightweight step to a core lever of frontier progress over roughly 18 months. The article provides no quantitative decomposition or supporting experiment; retain this as his retrospective assessment, not an established quantitative result.

### 2. Open-model dimensions

The second talk is described as covering:

- What open models are.
- Licensing and changes in licensing models, including revenue-share arrangements.
- Technical competitiveness.
- Evidence of actual use.
- Distillation.
- Risks and benefits of openness.

This is a useful decomposition for source curation. The roundup supplies no actual license terms, model-by-model comparison or adoption dataset. Do not derive licensing or model-selection advice from it.

### 3. Open-model economics

The third talk frames the open-model economy around the convergence of post-training and inference products, fragmented economics, and uncertainty about how future generations of open models will be funded.

The article points to Slide 18 as the central synthesis, but the embedded visual was not inspectable. No market size, cost, revenue or margin figure is extracted.

## Relevance to LLM Lab

| Existing area | Contribution | Decision |
|---|---|---|
| Post-training | Six research questions and a field-level framing | Link as a research agenda; compare with the existing post-training lesson before adding claims |
| RL / reasoning | Harness design, environments, reasoning efficiency and scaling questions | Candidate Deepen/Practice projects, not new canonical concepts yet |
| Evaluation and experimentation | Need for principled RL scaling methodology | Useful prompt for experimental-design material; requires primary sources |
| Open models | Multi-dimensional view of openness | Use as a checklist; definitions and license details require authoritative sources |
| Inference and economics | Post-training/inference product convergence and funding questions | Defer economic claims until the slides and linked research are reviewed |

The source does not justify changing the canonical computational spine or the inference/scoring/training branches. It concerns research directions and ecosystem structure rather than the mechanics of the forward pass, objective, optimization or decoding.

## Integration decision

- Register the article and preserve the six research questions as source-scoped extraction items.
- Link it from the post-training research context rather than copying the article's framing as settled fact.
- Do not create six new canonical concepts or six separate issues.
- Do not copy slides, diagrams or article prose; reuse remains link-only.
- Keep the article `partially-scanned` and integration `reviewed`.

## Remaining work

1. Inspect the three linked slide decks and recordings, if accessible, recording exact slide numbers and timestamps for any retained claims.
2. Inspect the linked article *How big is the open model economy today?* separately before extracting any economic measurements or definitions.
3. Verify whether the six research questions overlap with existing LLM Lab research/Practice content and existing source records; promote only demonstrated gaps.
4. If a candidate question is selected for a lesson or experiment, trace it to primary papers, datasets, environments and reproducible protocols.
5. Revisit open-model licensing only against the actual license texts and dated model releases; the roundup is not a licensing authority.

## References

- Nathan Lambert, [My recent talks on the state of post-training & open models](https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post), 2026-11-30.
- Linked talks and slide decks are discoverable from the source article but were not inspected in this review.
