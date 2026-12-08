# Visual research and pedagogical allocation — embedding space (2026-12-08)

**Target lesson:** [FR — Des identifiants aux vecteurs : les embeddings](../../site/fr/embedding-space.qmd)  
**Paired lesson:** [EN — From IDs to vectors: embeddings](../../site/en/embedding-space.qmd)  
**Related route pages:** text and tokenization, positional encoding, contextualized representations, cosine similarity, linearity of embeddings, embedding exercises, GPT model walkthrough.  
**Related contracts:** [Pedagogical visual design process](../pedagogical-visual-design-process.md), [visual asset register](../visual-assets-register.md), [learning path](../learning-path.md), [knowledge and learning ecosystem architecture](../llm-lab-knowledge-learning-architecture.md).  
**Status:** source research and allocation proposal; no new figure is embedded by this document.  
**Evidence boundary:** external pages and their textual explanations were inspected; this is not a browser audit of the published LLM Lab page, not a licence opinion, and not evidence of learner outcomes.

## 1. Purpose

Identify useful visual resources for teaching embeddings, then allocate each resource to the learning space where it contributes most:

- **Understand / main path:** establish the minimum mental model required to follow the model's computation.
- **Deepen:** explore geometry, historical word embeddings, analogy properties and projection caveats without burdening the core path.
- **Build:** inspect the actual implementation, tensor shapes and learned parameter table.
- **Practice:** manipulate IDs, table rows, vectors, similarity and projections in controlled exercises.
- **Review / synthesis:** provide compact recall aids and connect the concepts across the route.
- **Stories / calendar:** use a visual only when an editorial story has a genuine conceptual connection; do not force a calendar insertion simply because a resource is available.

The objective is not to maximize the number of images on `embedding-space.html`. It is to preserve one coherent model of the dataflow and distribute richer visual material across the learning ecosystem.

## 2. Current page baseline: avoid duplicating the lookup figure

The current French lesson already explains:

1. an ordered sequence of token IDs;
2. the distinction between sequence position, token ID, matrix row address and vector;
3. lookup as row selection from \(E\in\mathbb{R}^{V\times d}\);
4. preservation of sequence order and repeated IDs;
5. the difference between initial embeddings and later contextualized hidden states.

It already contains an original project-authored lookup figure (`embedding-lookup-fr.svg`) and a responsive mobile composition (`embedding-lookup-fr-mobile.svg`). The corresponding English assets exist as well. The figure's role is specifically to distinguish the integer row address from the vector stored in that row and its geometric interpretation.

This was previously reviewed in [Visual audit pilot — representations and Transformer architecture (2026-11-26)](visual-audit-third-pilot-2026-11-26.md). That audit decided to retain the lookup figure and add a mobile composition. Therefore:

- **Do not add another generic Token ID → matrix row → vector flowchart.**
- Do not add a generic “embedding pipeline” that repeats the current figure and the next positional/contextualization lessons.
- Any new main-path visual must teach a genuinely different property: numerical structure, table dimensions, geometry, neighborhood or a carefully qualified projection.
- Keep the existing figure and its assets intact; this research is not a reason to remove or replace them.

The current page uses a toy sequence and one illustrative two-dimensional vector. It does not claim that actual GPT-2 embeddings have two dimensions. New material must preserve this distinction between a didactic toy and actual model parameters.

## 2.1 Existing material across the learning ecosystem

A source-level inspection of the paired English lesson and the relevant French Deepen/Practice pages changes the allocation materially. Several ideas that might otherwise look like new proposals are already taught.

| Existing destination | Existing content found | Consequence for this research |
|---|---|---|
| `site/fr/embedding-space.qmd` and EN counterpart | Bilingual lookup figure, desktop/mobile variants, ordered ID-to-row example, matrix shape and contextualization boundary | No new lookup flowchart. The current lesson's main visual job is already covered. |
| `site/fr/deepen.qmd` | A geometry section already explains that 2D views are projections, distinguishes initial token embeddings, contextualized states and sentence/document embeddings, and links to the relevant advanced pages | Do not add a second generic projection warning or create another geometry hub. |
| `site/fr/embeddings-deep-dive.qmd` | A standalone dossier already covers sparse/dense families, Word2Vec, contextualized and sentence/document embeddings, learning objectives, geometry and projection pitfalls. It already links the Hesam Sheikh Hessani visual guide and Apple Embedding Atlas, and distinguishes the source's third-party figure credits from its Apache-2.0 Space-level declaration. | This is the natural home for deeper historical and comparative material. Enrich selectively rather than creating another deep-dive page or duplicating the Atlas integration. |
| `site/fr/cosine-similarity.qmd` | A dedicated treatment of cosine, anisotropy, hubness, metric choice and the difference between geometric proximity and semantic equivalence | Do not duplicate cosine geometry or turn the core embedding lesson into a similarity tutorial. |
| `site/fr/linearite-embeddings.qmd` | Advanced treatment of linear probes, representation geometry, superposition and multidimensional feature structure | Keep analogy/linearity research carefully scoped; a Word2Vec analogy is not evidence for a general linear feature hypothesis in LLM internals. |
| `site/fr/exercises/embedding-space.qmd` | Existing questions on projection interpretation; revision cards; code exercise for lookup and cosine neighbours; an introductory exploratory activity with provenance and metric recording | Do not create duplicate lookup, neighbour or projection questions. This page already has a meaningful introductory activity. |
| `site/fr/exercises/embeddings-deep-dive.qmd` | A dedicated Apple Embedding Atlas protocol: document dataset/model/preprocessing/metric, predict metadata relationships, filter, inspect original-space neighbours, vary projection/clustering settings and record reproducibility | This is already the advanced interactive exploration destination; strengthen or reuse it rather than introducing TensorFlow Projector as a second overlapping tool. |

The EN lesson was inspected at source level and follows the same main lookup structure, while using a different running example. This dossier does not claim that every Deepen page, exercise rendering or responsive state was browser-inspected.

### Consequence: the gap is curation and coherence, not lack of material

The current ecosystem already covers much of the proposed teaching sequence. The most useful next work is therefore:

1. curate and cross-link the best external references from the existing Deepen dossier, rather than adding a new page;
2. inspect the existing Practice experiment and decide whether its instructions already make the distinction between original-space neighbours and projected positions sufficiently operational;
3. ensure the existing projection figure and its caption are not interpreted as empirical evidence about the LLM Lab model;
4. decide whether a small numerical heatmap adds a distinct learning outcome. The source comparison below now supports rejecting it for the current main lesson: the page already includes a concrete toy vector, the matrix notation and a lookup figure; the Deepen page now links to a source that already provides the richer static-vector heatmap.

## 3. Candidate source review

### 3.1 Jay Alammar — The Illustrated Word2vec

**Source:** Jay Alammar, [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/).

**Inspected content and visual ideas:**

- A trained GloVe vector for “king” is printed as 50 real-valued components.
- The same vector is shown as a row whose cells are colour-coded by numerical value.
- Several word vectors are compared as a heatmap, making repeated value patterns visible.
- The article discusses word analogies such as king − man + woman and nearest-neighbour retrieval.
- It also explains the distributional training intuition using context windows.

**Best pedagogical contribution:** the heatmap is a strong bridge between “a vector is a list of real numbers” and “many vectors can be compared component by component”. It makes dimensionality and numerical values concrete without pretending that each coordinate is a human-readable semantic feature.

**Limitations to preserve:**

- The examples are static word embeddings (GloVe / Word2Vec-style), not contextual token representations inside a modern decoder-only Transformer.
- A visual pattern in a coordinate column does not establish a stable, interpretable semantic feature.
- The analogy example is an empirical property of particular embedding spaces, not a universal algebraic law.
- The article's illustrative vectors must not be presented as GPT-2 or LLM Lab model weights.

**Allocation:**
- Main path: use the *visual idea*, not a copied figure, for a small matrix/heatmap if it clarifies the meaning of the vector's components beyond the existing lookup diagram.
- Deepen: link the full article in a section on static word embeddings, their geometry and historical analogies.
- Review: a tiny heatmap can support a recall card asking what rows and columns mean.
- Build: do not use the article's sample values as implementation evidence.

**Reuse status:** source link and inspiration may be cited. No permission to copy or redistribute the article's figures is established by this review. Attribution alone is not permission.

### 3.2 Stanford CS224N — Word vectors

**Sources:**
- [Stanford CS224N course materials](https://web.stanford.edu/class/cs224n/).
- [Stanford CS224N 2018 lecture 2 slides, word vectors](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1184/lectures/lecture2.pdf), especially the slide showing an eight-component vector.
- [Stanford CS224N 2024 lecture 18 slides](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/slides/cs224n-spr2024-lecture18-nlp-linguistics-philosophy.pdf), for the Word2Vec context-window illustration.

**Inspected content and visual ideas:**

- A word is explicitly represented as a dense vector of real values.
- The slides show a compact numerical vector, suitable for explaining vector notation.
- The Word2Vec training diagram shows a center word and a surrounding context window, making the learning signal visible.

**Best pedagogical contribution:** a concise numerical vector is useful for mathematical notation; the context-window diagram belongs to an explanation of how certain static word embeddings are learned, rather than to the mechanics of lookup itself.

**Allocation:**
- Main path: a compact numerical example can support the definition of a vector, but it may be redundant with the existing toy vector and matrix formula.
- Deepen: use the context-window diagram or a project-authored equivalent when explaining Word2Vec/CBOW/Skip-gram and distributional learning.
- Calendar: possible source for a future editorial story about “you shall know a word by the company it keeps”, only if the calendar theme independently calls for it.
- Review: a context-window sketch is useful when revising the difference between a static embedding training objective and Transformer next-token training.

**Reuse status:** use as a cited learning source. Do not copy slides or figures without checking the exact terms for the specific asset.

### 3.3 TensorFlow / TensorBoard Embedding Projector (alternative, not a new integration priority)

**Sources:**
- [TensorBoard — Visualizing Data using the Embedding Projector](https://www.tensorflow.org/tensorboard/tensorboard_projector_plugin).
- [TensorFlow — Word embeddings](https://www.tensorflow.org/text/guide/word_embeddings).
- [Open the interactive projector](https://projector.tensorflow.org/).
- [Smilkov et al. (2016), Embedding Projector: Interactive Visualization and Interpretation of Embeddings](https://arxiv.org/abs/1611.05469).

**Inspected capabilities and examples:**

- Visualize high-dimensional embedding tables in two or three dimensions.
- Search for a point and inspect nearest neighbours.
- Inspect labels and metadata associated with vectors.
- Compare projections. The TensorBoard documentation describes PCA and t-SNE; the interactive tool may evolve, so verify the currently available methods before publishing interface-specific instructions.
- The TensorFlow tutorial builds a small learned embedding layer for an IMDB classification example and exports vectors plus metadata for inspection.

**Best pedagogical contribution:** learners can search a token/word and inspect its nearest neighbours, while seeing that a displayed 2D/3D point is a projection of a higher-dimensional vector. This is a genuine exploratory activity, not just another static scatter plot.

**Critical qualifications:**

- The Projector's demonstration Word2Vec vectors are static word-type embeddings, not GPT-2 token embeddings or contextualized hidden states.
- The nearest-neighbour list and its distances must be interpreted in the original vector space / selected metric, not inferred from apparent distances in the 2D projection. Verify the tool's current behavior and metric settings when preparing an exercise.
- The interface, built-in datasets and available projection methods can change. Avoid hard-coded UI directions in durable prose unless rechecked.
- A visually convincing cluster is not evidence that the model has learned a human-defined semantic category.

**Allocation:**
- Main path: one small screenshot may motivate exploration, but an embedded interactive tool is not necessary to understand the lookup contract.
- Deepen: primary destination for an optional “Explore a static embedding space” activity, with a clear dataset/model label and projection caveats.
- Practice: use a guided task: search a term, inspect neighbours, compare the neighbour list with its 2D/3D location, then change projection.
- Build: later, export an actual embedding table and metadata from a reproducible LLM Lab model only when the implementation contains meaningful trained weights. Do not imply that random initialization reveals learned semantic structure.
- Review: link to the tool as an optional experiment, not as a required memorization aid.

**Reuse status:** link to the official interactive tool and documentation. A screenshot is a third-party interface capture; do not copy it into the repository without checking applicable terms. Prefer an original screenshot captured for a documented teaching purpose only after verifying reuse permissions, or a project-authored schematic that explains the interaction.

### 3.4 Wattenberg, Viégas and Johnson — How to Use t-SNE Effectively

**Source:** [How to Use t-SNE Effectively](https://distill.pub/2016/misread-tsne/), Distill, 2016.

**Inspected contribution:** a careful visual investigation of common misreadings of t-SNE, including sensitivity to perplexity and optimization, misleading cluster sizes, unreliable distances between clusters, apparent clusters from random noise, and the need for multiple views in some cases.

**Best pedagogical contribution:** this is the strongest source for teaching critical interpretation of embedding visualizations. It explains why a 2D projection must not be mistaken for the original geometry.

**Allocation:**
- Main path: at most one concise warning adjacent to a projection visual, if that visual is introduced in the core lesson.
- Deepen: primary home for the detailed treatment of PCA/t-SNE/UMAP and projection interpretation.
- Practice: ask learners to compare the same dataset under more than one projection or t-SNE setting and record what remains stable versus what changes.
- Review: a short “what can I infer / what can I not infer?” card is valuable.
- Calendar: potential source for an independent story about how visualizations can mislead, if a calendar theme is already planned around visual evidence or dimensionality reduction.

**Critical qualifications:** the article is specifically about t-SNE; do not transfer every t-SNE caveat mechanically to PCA or UMAP. Explain each method's objective and limitations separately. The source's examples are methodological demonstrations, not embeddings from an LLM.

**Reuse status:** cite and link the article. Its interactive and static figures are not automatically available for republication; no asset-level reuse permission is established here.

### 3.5 UMAP documentation

**Source:** [UMAP documentation — interactive visualizations](https://umap-learn.readthedocs.io/en/latest/).

**Best pedagogical contribution:** optional comparison with PCA and t-SNE when the learner is ready to see that different dimensionality-reduction methods preserve different aspects of structure.

**Allocation:** Deepen and Practice only. UMAP is not needed to understand what an embedding vector is or how the lookup works. Do not put three projection algorithms into the core lesson before learners have a concrete reason to compare them.

### 3.6 Existing LLM Lab sources: Hesam Sheikh Hessani and Apple Embedding Atlas

**Existing dossier:** `site/fr/embeddings-deep-dive.qmd` already links the [Hesam Sheikh Hessani visual guide](https://huggingface.co/spaces/hesamation/primer-llm-embedding) and its [code repository](https://github.com/hesamsheikh/primer-llm-embeddings). It uses the resource as a visual case study while qualifying TF-IDF, checkpoint-specific dimensions, input-table versus contextual-state distinctions, tokenizer/ID mapping and cosine-neighbour limitations. It explicitly avoids copying figures whose credits include third-party material.

The same page already integrates [Apple Embedding Atlas](https://apple.github.io/embedding-atlas/) and links a dedicated [Atlas exploration exercise](../../site/fr/exercises/embeddings-deep-dive.qmd). That exercise already asks learners to document the dataset, model, preprocessing, metric and provenance; compare original-space neighbours with projected positions; filter metadata; vary projection/clustering parameters; and record reproducibility details.

**Decision:** Apple Embedding Atlas is the current project-native choice for the advanced exploration workflow. TensorFlow Projector remains a useful alternative reference and may be useful for a separate, narrowly justified comparison, but adding it as a second default interactive tool would currently duplicate the role already served by Atlas. Do not add a new generic projector exercise.

**Reuse status:** source link only; check exact figure licensing before copying any documentation image.

## 4. Pedagogical allocation across LLM Lab

| Learning space | Learner question | Recommended visual / activity | Decision |
|---|---|---|---|
| Understand — embedding-space | What is stored in one embedding row, and how does an ID select it? | Existing bilingual lookup diagram and matrix notation | **Keep; no duplicate flowchart** |
| Understand — embedding-space | What do the components of a vector look like numerically? | Existing toy vector, matrix notation and lookup figure; use Jay Alammar as an optional richer static-vector visual reference | **No new heatmap: current marginal value is too low** |
| Understand — cosine similarity | How are two vectors compared? | Geometric angle / dot-product illustration tied to the exact similarity definition | **Keep the geometry with the cosine lesson, not duplicated in embedding-space** |
| Understand — contextualized representations | Why can the same initial embedding lead to different hidden states? | Existing same-lookup / different-context figure | **Reuse existing figure; do not duplicate** |
| Deepen — geometry of representations | What did static word embeddings reveal, and what are their limitations? | Jay Alammar heatmap, analogy discussion, Stanford Word2Vec context-window source; project-authored explanatory figures if needed | **Primary destination for richer historical and geometric material** |
| Deepen — dimensionality reduction | What does a 2D projection preserve or distort? | Same dataset compared using PCA and t-SNE, optionally UMAP; explain axes and settings | **High-value candidate** |
| Deepen — exploration | What does a real embedding neighbourhood look like? | TensorFlow Embedding Projector with a named static dataset and explicit instructions | **Link to external interactive tool** |
| Build — GPT walkthrough / implementation | Where is the embedding table in the model and what is its shape? | Code-linked tensor/table view using actual model configuration and weights | **Defer until the displayed model and weights are identified** |
| Practice — embedding exercises | Can I trace IDs, repeated IDs, rows, dimensions and nearest neighbours? | Small reproducible lookup exercise, followed by a separate projection interpretation task | **Good destination; preserve the distinction between exact lookup and exploratory geometry** |
| Review — synthesis | What should I remember about IDs, vectors and projections? | Compact concept map: ID → row lookup → vector; optional branch to geometry and projection caveats | **Candidate for revision material, not another full lesson figure** |
| Stories / calendar | Is there a broader story worth telling with these visuals? | Possible story on distributional semantics or misleading projections, only if aligned to an existing calendar/editorial objective | **Do not schedule by default** |

### 4.1 Main path: minimal additions

The main lesson should remain focused on the lookup contract. The existing figure covers the central operation; the text also gives a concrete toy vector and explains the matrix dimensions. The Deepen page now links to Jay Alammar's heatmap, which already demonstrates component-wise visualization for static word embeddings. **Decision for this revision: do not add a new heatmap to the main lesson.** It would add another numerical view without a sufficiently distinct learning outcome, and a synthetic multi-row matrix could be mistaken for actual GPT weights unless carefully qualified.

Reconsider a project-authored heatmap only if a later lesson needs learners to compare multiple rows, inspect signed values, or understand a concrete trained table. If adopted, it should:
- use a tiny, clearly labelled synthetic matrix or a verified, explicitly sourced example;
- show rows as token IDs / tokens and columns as vector dimensions;
- encode signed values with a diverging colour scale and a visible legend;
- avoid assigning semantic names to individual dimensions;
- state that the values are illustrative unless they are reproducibly extracted from a named trained model;
- have a compact mobile alternative or an accessible table;
- be bilingual and consistent with the existing visual design system.

Do not insert a full t-SNE/PCA gallery into the core lesson. A short link to the optional geometry section is enough.

### 4.2 Deepen: the home for geometric interpretation

Deepen should carry the longer explanation:

1. Static word embeddings and distributional semantics.
2. Numerical vectors and heatmaps.
3. Similarity, angles and nearest neighbours.
4. Historical analogy results and their limitations.
5. High-dimensional spaces and dimensionality reduction.
6. PCA versus t-SNE versus UMAP: distinct objectives, not interchangeable “ways to draw embeddings”.
7. Projection interpretation: what can and cannot be inferred.

This material should distinguish word-type embeddings from contextualized token states and from sentence/document embeddings. These are different objects and should not be mixed into one plot without explicit labelling.

### 4.3 Build: use actual parameters, not illustrative claims

A Build visual should be tied to a specific implementation snapshot:

- model and checkpoint / initialization state;
- tokenizer and vocabulary;
- embedding matrix shape \((V,d)\);
- token-ID to row mapping;
- whether the weights are random, pretrained or trained during the lab;
- extraction code and reproducibility instructions.

**Repository audit: a checkpoint-loading path already exists, but the published checkpoint is not yet validated.** The reference implementation includes `gpt2_weights.py` and `load_gpt2_state_dict`, with a `GPT2_SMALL_CONFIG` for the published GPT-2 small dimensions. The loader maps GPT-2 parameter names and layouts into the NumPy reference model, including the input table `wte.weight`. Its tests currently establish the mapping using synthetic state dictionaries and numerical parity against a locally initialized, random Hugging Face GPT-2. They do **not** establish successful loading or parity with the published GPT-2 checkpoint: the module's own documentation explicitly says that checkpoint has not yet been validated in the repository.

This changes the status from “no loading mechanism” to “loading mechanism implemented; real checkpoint integration still unverified”. The next Build experiment should therefore validate the published checkpoint before creating a trained-weight visual. A narrow table-inspection experiment need not instantiate the entire NumPy GPT: it can extract only `wte.weight` from the checkpoint, then pass that matrix to the existing `embedding_inspection` helpers. This avoids loading and converting all 124M parameters merely to inspect the input table.

The tokenizer must be the GPT-2 tokenizer with the checkpoint's exact ID-to-token mapping, not merely any tokenizer with 50,257 entries. Record the repository/revision, file hash, tokenizer encoding/version, matrix shape and dtype. The existing `TiktokenTokenizer("gpt2")` is the natural candidate, but its ID mapping should be checked against the checkpoint's published tokenizer assets before claiming compatibility.

**Concrete candidate identified:** Hugging Face's [openai-community/gpt2](https://huggingface.co/openai-community/gpt2) repository exposes a `model.safetensors` checkpoint (548 MB), `config.json`, `tokenizer.json`, `vocab.json` and `merges.txt`. The model card declares the MIT licence. The checkpoint file page exposes SHA-256 `248dfc3911869ec493c76e65bf2fcf7f615828b0254c12b473182f0f81d3a707` (file revision `282e17ddc99feebb3443a5904dd65ac6d0b86055`). The published configuration reports V=50,257, d=768, T=1,024, 12 layers and 12 heads, matching the project's `GPT2_SMALL_CONFIG`; the MLP inner width is the usual 4d=3,072. This is a credible, explicitly versionable validation target, not yet a checkpoint validated by LLM Lab.

For a **table-only** inspector, the first implementation should use the Safetensors API to inspect the `transformer.wte.weight` tensor without materializing the full state dictionary. The complete model file is much larger than the input table, and the project's full loader converts all parameters to float64. A separate opt-in integration check can load all weights when validating full-model logits; it should not be part of the ordinary CI path or silently download 548 MB during a lesson.

A random embedding table can demonstrate shape and lookup but cannot support claims about semantic neighbourhoods. A pretrained table can support exploratory analysis only after checkpoint loading, tokenizer compatibility and extraction have been validated.

### 4.4 Practice: separate deterministic mechanics from exploratory interpretation

A good progression is:

- **Task A — exact lookup:** given IDs and a small matrix, return the ordered rows; preserve duplicates; state the output shape.
- **Task B — vector comparison:** calculate dot product, norms and cosine similarity on a small known example.
- **Task C — projection reading:** inspect the same named dataset under different projections; distinguish original-space neighbours from apparent 2D proximity.
- **Task D — critical interpretation:** identify at least one conclusion supported by the projection and two conclusions it does not justify.

Do not combine all four into one overloaded exercise.

### 4.5 Review and synthesis

A compact revision representation can be structured as:

`tokenizer: token \mapsto ID`
`lookup: ID \mapsto E_{ID,:} \in \mathbb{R}^d`
`sequence lookup: (i_0,\ldots,i_{T-1}) \mapsto X \in \mathbb{R}^{T\times d}`
`geometry: compare vectors in the original d-dimensional space`
`projection: map d dimensions to 2 or 3 for display, with information loss/distortion`

The revision card should make four distinctions retrievable: ID is not a vector; row index is not geometric position; initial embedding is not contextualized state; projected location is not the original-space geometry.

### 4.6 Stories and calendar

No calendar page is proposed at this stage. A calendar article is justified only if its own editorial thesis benefits from a broader story, for example:

- “You shall know a word by the company it keeps” — distributional semantics and the construction of static word vectors.
- “A map is not the territory” — why a 2D embedding projection can mislead.

These are editorial candidates, not assignments to a particular calendar date. They must be assessed against the calendar's existing themes and length constraints before inclusion. The core lesson must not be expanded merely to host a story.

## 5. Scientific guardrails for every visual

1. **Identify the object:** static word embedding, tokenizer embedding-table row, contextualized token state, sentence embedding or projected point.
2. **Identify the model and data:** tokenizer, vocabulary, checkpoint, corpus and training objective where relevant.
3. **Distinguish dimensions:** vocabulary size \(V\), embedding width \(d\), sequence length \(T\), and projection dimensions (2 or 3) are not interchangeable.
4. **Do not anthropomorphize coordinates:** dimension indices do not automatically correspond to interpretable semantic attributes.
5. **Do not equate proximity in a projection with original-space distance:** specify the metric and space in which neighbours are calculated.
6. **Do not read cluster sizes or inter-cluster distances naively from t-SNE:** see Wattenberg et al.
7. **Do not present analogies as universal laws:** they are empirical properties of particular embedding spaces and training setups.
8. **Do not conflate static word vectors with Transformer contextual states.**
9. **Label toy values as toy values:** never let illustrative numbers masquerade as extracted model parameters.
10. **Treat colour as a numerical encoding:** provide a legend, signed scale and accessible non-colour cues.

## 6. Proposed original visual briefs

These are briefs for possible LLM Lab-authored assets, not approval to create all of them.

### Brief A — Embedding rows as a small numeric matrix

- **Destination:** main lesson only if a real gap remains; otherwise Review or Practice.
- **Question:** what does one row contain, and what do the columns represent?
- **Form:** small labelled heatmap plus one expanded row as a vector.
- **Data:** synthetic, deterministic values; explicitly marked as a toy example.
- **Must show:** row labels/IDs, dimension indices, signed-value legend, selected row.
- **Must not imply:** individual dimensions have named semantic meanings.
- **Acceptance test:** learner can identify the selected row, count its dimensions and explain why two repeated IDs return the same row.

### Brief B — Static embedding neighbourhood and analogy

- **Destination:** Deepen.
- **Question:** what kinds of regularities can appear in a static word-vector space?
- **Form:** one controlled example showing vectors, cosine nearest neighbours and a qualified analogy.
- **Data:** a named, licensed/reproducible embedding source; record vocabulary, model, corpus and metric.
- **Must show:** that the analogy result is approximate and model-specific.
- **Must not imply:** that the same geometry is guaranteed in all LLM embedding tables or contextual states.

### Brief C — One dataset, multiple projections

- **Destination:** Deepen and Practice.
- **Question:** how does the apparent map change when the same high-dimensional vectors are projected?
- **Form:** side-by-side PCA and t-SNE; UMAP only if it adds a distinct learning point.
- **Data:** same vectors, same subset and metadata; fixed seeds and recorded hyperparameters where applicable.
- **Must show:** method, axes, preprocessing, parameters, metric and reproducibility details.
- **Must not imply:** that axes have direct semantic meaning or that inter-cluster distances are preserved.
- **Acceptance test:** learner can state what each projection attempts to preserve and identify a misleading inference.

### Brief D — Actual embedding table inspector

- **Destination:** Build / Practice, when the implementation supports it.
- **Question:** how does the running model map token IDs to rows and tensors?
- **Form:** code-linked table view and lookup trace, optionally with a selected vector's values.
- **Data:** actual versioned model weights and matching tokenizer.
- **Must show:** model/checkpoint status, tensor shape, ID, row index and output shape.
- **Must not imply:** random initialization has semantic structure.

## 7. Provenance, rights and evidence

This research does not grant permission to reuse third-party artwork.

| Source | What can safely be done now | What requires further checking |
|---|---|---|
| Jay Alammar | Link to and cite the article; independently author a heatmap inspired by the teaching idea | Copying or adapting any exact figure; exact asset-level licence |
| Stanford CS224N | Link to course slides and cite the specific lecture | Reproducing slide figures or screenshots; asset-specific reuse terms |
| TensorFlow / TensorBoard | Link to official documentation and interactive tool; build an independently authored exercise | Copying screenshots, diagrams or documentation images; exact asset terms |
| Distill t-SNE article | Link to and cite the article; author a separate explanatory figure based on verified claims | Reproducing interactive/static figures or source artwork |
| UMAP documentation | Link to official docs; explain method with verified technical descriptions | Copying documentation figures; exact asset terms |

For any newly authored LLM Lab SVG, follow the asset lifecycle in [visual-assets-register.md](../visual-assets-register.md) and [pedagogical-visual-design-process.md](../pedagogical-visual-design-process.md): record creator/provenance, exact source inspiration, asset-level licence, FR/EN parity, alt text, caption and validation evidence. The repository's prose licence must not be assumed to cover SVG assets.

## 8. Decisions and recommended order

1. **Preserve** the current lookup figure and mobile composition. No duplicate flowchart.
2. **Deepen first:** curate external references in the existing dossier with explicit object/limitation labels. The Jay Alammar, Stanford CS224N and Distill references have now been added to the FR/EN deep-dive pages; TensorFlow Projector remains an alternative tool, not a second default integration.
3. **Practice next:** create separate deterministic exercises for lookup, vector comparison and projection interpretation.
4. **Review:** create a concise synthesis card after the concepts and their boundaries are stable.
5. **Main-path heatmap:** rejected for the current revision. The existing toy vector, matrix explanation and lookup figure already cover the required numerical structure; the Deepen page links to an external static-vector heatmap for learners who want a richer example. Reopen only for a later multi-row comparison or a reproducible trained-table inspector.
6. **Build inspector:** the repository already has a GPT-2 state-dict loader and input-table inspection helpers. Defer the visual itself until the published GPT-2 small checkpoint and exact tokenizer mapping have been validated; the existing synthetic-state and random-reference tests are not checkpoint validation.
7. **Calendar:** no placement until a specific editorial theme and calendar page are selected.
8. **Rights and rendering:** no third-party image is embedded by this proposal. Any later asset must pass the existing visual design and asset-register contracts.

## 9. External references

- Alammar, J. — [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/).
- Stanford — [CS224N course materials](https://web.stanford.edu/class/cs224n/).
- Stanford — [CS224N 2018 lecture 2 slides](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1184/lectures/lecture2.pdf).
- Stanford — [CS224N 2024 lecture 18 slides](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1246/slides/cs224n-spr2024-lecture18-nlp-linguistics-philosophy.pdf).
- Smilkov, D. et al. (2016) — [Embedding Projector: Interactive Visualization and Interpretation of Embeddings](https://arxiv.org/abs/1611.05469).
- TensorFlow — [Visualizing Data using the Embedding Projector in TensorBoard](https://www.tensorflow.org/tensorboard/tensorboard_projector_plugin).
- TensorFlow — [Word embeddings](https://www.tensorflow.org/text/guide/word_embeddings).
- Wattenberg, M., Viégas, F. & Johnson, I. (2016) — [How to Use t-SNE Effectively](https://distill.pub/2016/misread-tsne/).
- UMAP — [Documentation](https://umap-learn.readthedocs.io/en/latest/).
- Hugging Face — [openai-community/gpt2 model card and files](https://huggingface.co/openai-community/gpt2); [pinned `model.safetensors` revision and SHA-256](https://huggingface.co/openai-community/gpt2/blob/282e17ddc99feebb3443a5904dd65ac6d0b86055/model.safetensors).
- Hugging Face — [Safetensors documentation](https://huggingface.co/docs/safetensors/en/index); [NumPy loader implementation](https://github.com/huggingface/safetensors/blob/main/bindings/python/py_src/safetensors/numpy.py).

## 10. Work completed in this research branch

The research has been translated into a small, targeted editorial change:

- Added Jay Alammar's *The Illustrated Word2vec* and selected Stanford CS224N course material beside the existing explanation of static word vectors, in both FR and EN. The surrounding text states that these are static embeddings and training illustrations, not values from a modern GPT input table.
- Added the Distill t-SNE article beside the existing projection figure, in both FR and EN. The wording explicitly limits the cited caveats to t-SNE rather than transferring them mechanically to PCA or UMAP.
- Preserved the existing project-authored lookup and projection figures; no third-party image was copied and no new asset was introduced.
- Corrected escaped newline sequences in this dossier that had broken a table row and section boundaries.
- Audited the Build implementation after the visual-allocation pass: `gpt2_weights.py` already maps GPT-2 checkpoint parameters, `GPT2_SMALL_CONFIG` records the published small-model dimensions, and `embedding_inspection.py` already provides deterministic row lookup and cosine neighbours. The tests cover synthetic state-dict mapping and parity with a randomly initialized Hugging Face GPT-2, not the published checkpoint. The dossier now records this precise implementation/validation boundary and narrows the next experiment to validating the real checkpoint and tokenizer before any semantic visualization.

The current proposal therefore enriches the existing Deepen destination rather than changing the core lookup lesson. The numerical heatmap was evaluated against the current lesson and rejected for this revision: the toy vector, matrix notation and lookup figure already cover the required concept, while the Deepen page now points to Jay Alammar's richer static-vector heatmap. No new asset is warranted until a distinct multi-row or trained-weight learning objective exists.

## 11. Scope and remaining validation

This record is a research synthesis and pedagogical allocation, not an implementation plan with its own duplicate task backlog. Operational work belongs in GitHub Issues/PRs.

Still needed before any visual change:
- inspect the live FR/EN pages and the existing SVGs at desktop and mobile widths;
- complete a rendered/browser inspection of the related Deepen pages and exercises (their source content has now been inspected);
- check the current Embedding Projector interface and available demo datasets;
- verify exact licences before reproducing any external asset;
- validate the published GPT-2 small checkpoint against the existing `load_gpt2_state_dict` mapping and the reference model's expected logits before using its input table as empirical evidence;
- verify the exact GPT-2 tokenizer ID-to-token mapping against the checkpoint's tokenizer assets (vocabulary size alone is insufficient);
- pin the Hugging Face model revision and verify the checkpoint file hash before extraction; use Safetensors selective access for the table-only path rather than loading the full 124M-parameter state dict;
- keep full-checkpoint parity as an explicit opt-in integration test, not a network-dependent default CI job;
- extract only `wte.weight` for the first trained-weight inspector, recording checkpoint revision, file hash, tensor shape, dtype and extraction procedure;
- validate any new toy matrix or projection with deterministic source data and documented parameters;
- check the current calendar editorial plan before considering a story;
- update the canonical visual asset register when an asset is actually added, moved, revised or retired.

No claim is made here that the current published page has been browser-inspected in this pass or that any proposed new visual has been implemented.
