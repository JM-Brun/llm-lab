# Source review — Nathan Lambert, Pushing Frontiers in Open Language Model Post-Training

**Accessed:** 2026-12-03  
**Presentation date:** 2026-11-20  
**Venue:** Cornell University  
**Canonical source:** https://natolambert.com/slides/2026/cornell-post-training/talk#1  
**Source ID:** `nathan-lambert-cornell-post-training-talk-2026`  
**Companion source:** [Interconnects roundup, 2026-11-30](https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post)

## Scope and access

The presentation's indexed text was retrieved and inspected at a high level. It exposes a three-part structure:

1. Post-training recap and history.
2. Concrete problems in post-training.
3. Recursive self-improvement (RSI), the nature of academic research, and conclusions.

The retrieved text includes the author's definition and framing of post-training, examples from 2023–2026, discussion of compute allocation, six open research problems, and concluding reflections on research practice.

This is a **source registration and orientation pass**, not a full technical ingestion. No slide-by-slide evidence extraction, independent reproduction, or integration into the canonical concept graph was undertaken.

## Main topics visible in the presentation

- Post-training as a set of methods and practices for adapting base next-token models, with SFT, preference optimization / RLHF, and RL with verifiable rewards (RLVR) named as major optimization families.
- The increasing resource demands of frontier post-training and RL, including rollout length, context/KV-cache footprint, graders and monitoring overhead.
- The distinction Lambert draws between post-training a core reasoning model and subsequent domain-, efficiency-, capability- or harness-specific adaptation ("post-post-training").
- Six open research problems: harness specialization and design; character training; open-source RL environments; reasoning efficiency in RL; RL scaling laws; and multi-agent scaling laws.
- Research examples named in the talk include TMax, Context Language Models, and Never Give Up. Their papers and claims have not been independently reviewed here.
- Reflections on RSI and the changing allocation of human research effort as LLMs accelerate execution more than understanding.

These are topic-level notes, not validated technical conclusions. Quantitative statements and third-party figures in the slides should be traced to their cited primary sources before reuse.

## Integration decision

- Register the slide presentation as a distinct source, linked conceptually to the Interconnects roundup.
- Keep the source partially scanned and link-only for text and figures.
- Do not create canonical concepts, modify the learning path, or alter the computational knowledge graph from this orientation pass.
- Revisit individual claims only when a concrete post-training lesson, experiment, or research question requires them.

## Remaining work (deferred)

1. Inspect the rendered slides and visual arguments where a specific claim needs them.
2. Verify cited papers, datasets, model reports and compute estimates against primary sources before relying on them.
3. Reconstruct methods and experimental protocols only when selected for a concrete LLM Lab learning or practice objective.
4. Check any figure or text reuse permissions before reproducing presentation material.

## Reference

- Nathan Lambert, *Pushing Frontiers in Open Language Model Post-Training*, Cornell University, 2026-11-20. [Slides](https://natolambert.com/slides/2026/cornell-post-training/talk#1).
