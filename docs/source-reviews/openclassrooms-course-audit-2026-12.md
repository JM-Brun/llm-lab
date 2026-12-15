# OpenClassrooms — selective audit of courses relevant to LLM Lab

**Audit date:** 2026-12-15  
**Project owner:** [#2309](https://github.com/JM-Brun/llm-lab/issues/2309)  
**Portfolio coordinator:** [#756](https://github.com/JM-Brun/llm-lab/issues/756)  
**Workflow:** [Project-level learning resource audit](../workflows/project-learning-resource-audit.md) v1.0  
**Entry point supplied:** https://openclassrooms.edu/  
**Scope:** selected OpenClassrooms courses relevant to neural networks, language representation, learning/optimization, generative AI and LLM applications. This is not a catalogue-wide or full-course audit.

## 1. Scope and evidence boundary

This first pass inspected public course overviews, declared outcomes, prerequisites and tables of contents, then selected a small number of lesson texts with direct relevance to LLM Lab. Some OpenClassrooms lesson pages render only with JavaScript; where indexed lesson text was used, that limitation is stated explicitly.

| Course | Inspected material | Current scan state | Main limitation |
|---|---|---|---|
| [Initiez-vous au Deep Learning](https://openclassrooms.com/fr/courses/5801891-initiez-vous-au-deep-learning) | Overview, outcomes, prerequisites, full outline; selected MLP/backpropagation, BPTT and modular-architecture lesson text | Partial | No video, notebook, figure or quiz inspection; no execution |
| [Introduction to Natural Language Processing](https://openclassrooms.com/fr/courses/6532301-introduction-to-natural-language-processing) | Overview, outcomes, prerequisites, library versions and full outline | Partial | Individual lesson bodies and code not inspected |
| [Initiez-vous au Machine Learning](https://openclassrooms.com/fr/courses/8063076-initiez-vous-au-machine-learning) | Overview, outcomes, prerequisites and tools | Partial | Individual chapters and exercises not inspected |
| [Découvrez la science des données pour les objets connectés](https://openclassrooms.com/fr/courses/5919236-decouvrez-la-science-des-donnees-pour-les-objets-connectes) | Overview, outcomes, prerequisites, full outline and stated notebook/project structure | Partial | Notebook, dataset and lesson contents not inspected or executed |
| [Mettez en place un RAG pour un LLM](https://openclassrooms.edu/fr/courses/8532116-mettez-en-place-un-rag-pour-un-llm) | Overview, prerequisites, outline; text-vectorization lesson; Ragas evaluation lesson through initial metric definitions | Partial | Remaining metrics/code and other course lessons not fully inspected; version discrepancy between .edu and .com snapshots |
| [Découvrez les enjeux de l'IA générative pour un citoyen européen](https://openclassrooms.com/fr/courses/8531141-decouvrez-les-enjeux-de-l-ia-generative-pour-un-citoyen-europeen) | One chapter's indexed text, exercise and summary | Partial | Page not normally renderable in this pass; other chapters and media not inspected |

The public course pages label the relevant courses as free-access, but this does not establish a reuse licence. Text, figures, videos, code and datasets remain link-only or rights-unknown. No third-party visual asset was inspected as image bytes or proposed for reuse.

## 2. Existing work reconciliation

This audit is a new project-level owner under #756. It does not replace:
- [#757 — Sebastian Raschka source audit](https://github.com/JM-Brun/llm-lab/issues/757);
- [#765 — Hugging Face course/ecosystem audit](https://github.com/JM-Brun/llm-lab/issues/765);
- [#1049 — Maxime Labonne LLM Course audit](https://github.com/JM-Brun/llm-lab/issues/1049);
- canonical learning-path, Build, computational-spine, evaluation, retrieval and source-lineage owners.

No OpenClassrooms source record was found in the current `data/sources.yml` at the time of this pass. Six course-level records have been added to the existing catalogue; this does not create a second project or source registry. Atomic extractions and source-specific reviews remain to be produced after the next inspection tranche.

## 3. Reconstructed instructional model

The six selected courses do not form one declared OpenClassrooms curriculum. The following is a reviewer reconstruction of complementary course routes, not an author-declared unified prerequisite graph.

### 3.1 Foundations: statistical learning → neural networks

The Machine Learning course introduces the general predictive-model workflow: transform data, select a model, optimize it and assess performance. Its declared refreshers include vector/matrix operations, norms, probability distributions and variance.

The data-science-for-IoT course gives this workflow a concrete signal-processing problem:
1. Explore accelerometer/gyroscope data and engineered features.
2. Use PCA and discriminant analysis for multidimensional exploration.
3. Fit statistical/supervised models and assess quality.
4. Compare engineered-feature methods with deep learning on raw signals under an embedded-device energy constraint.

Its stated active-learning model is stronger than a passive overview: each chapter includes Jupyter notebooks or tutorials, and a through-line project builds an activity-recognition prototype. These assets have not yet been inspected or executed.

The Deep Learning course then moves from a formal neuron to multilayer networks, autoencoders, convolutional networks and generative models, followed by sequence-specific architectures (RNN, BPTT, LSTM) and modular architectures. The declared prerequisite is basic Machine Learning.

### 3.2 Language representation: preprocessing → sparse vectors → dense word vectors

The NLP course explicitly divides its route into:
1. text preprocessing (word clouds, stopwords, tokenization, lemmatization/word forms and spaCy);
2. Bag-of-Words and TF-IDF for classification;
3. word embeddings for exploration and semantic relationships.

Its declared prerequisites include Python data manipulation, linear algebra, statistics, and basic ML including scoring and training. The course specifies Python 3.10, spaCy 3.4, NLTK 3.7, scikit-learn 1.1 and pandas 1.5; those are historical environment requirements to verify before reproducing, not current recommended versions.

### 3.3 Applied LLM system: RAG pipeline

The RAG course is organized around a municipal assistant and separates two broad tasks:
- prepare the retrieval substrate: prepare documents, vectorize text, create a vector database;
- specialize and operate the application: choose the LLM, design the system prompt, build the chat application, evaluate the RAG and incorporate user feedback before deployment.

This is an application/system route, not a prerequisite chain for understanding a decoder-only Transformer. It provides a useful bridge from model internals to an end-to-end application.

### 3.4 Public explanation of generative AI

The citizen-facing course asks learners to explain tokenization/embeddings, attention and Transformers in a short note. Its primary value for LLM Lab is pedagogical: it reveals the mental model offered to non-specialists and can be used as a case study in how to simplify without making architecture-specific claims universal.

## 4. Selected technical and pedagogical findings

### 4.1 Deep Learning: useful mathematical bridge

The inspected multilayer-network lesson makes the transition from a single neuron to vector-valued layers explicit. It gives the layer computation as weighted sums followed by an activation and writes the parameter matrix for the layer. It also derives parameter and input gradients by the chain rule.

The RNN training lesson explains why recurrence is unfolded through time before standard backpropagation is applied (BPTT), and identifies vanishing/exploding gradients as training difficulties. The modular-architecture lesson emphasizes composition of different layer types and shared use of backpropagation.

**Potential LLM Lab value:** a concise optional bridge showing that a Transformer block is another differentiable composition of parameterized operations, while contrasting recurrent state propagation with attention-based token interactions. The material should not imply that RNNs are a required prerequisite to Transformers.

**Limit:** the course is not a Transformer explanation. Its MLP/CNN/RNN/LSTM content should support an optional neural-network foundation, not displace LLM-specific lessons.

### 4.2 NLP: useful contrast, not a direct tokenizer substitute

The course's progression from preprocessing to Bag-of-Words/TF-IDF and then word embeddings can help explain why numerical text representations differ in sparsity, dimensionality and distributional structure.

It should be compared carefully with LLM Lab's token IDs and learned token-embedding lookup:
- Bag-of-Words and TF-IDF represent documents through weighted term counts; they are not token IDs.
- Word2Vec/GloVe/FastText-style word embeddings are static lexical vectors; they are not the contextual hidden states produced inside a Transformer.
- Subword tokenization and a vocabulary-indexed embedding matrix are a different interface and parameterization from document-level sparse vectorization.

**Potential LLM Lab value:** one short contrast table or optional perspective, only if the existing representation lesson does not already make these distinctions clearly enough.

### 4.3 Data science / IoT: mathematical and experimental pedagogy

The course uses a single practical problem to motivate feature extraction, PCA, discriminant analysis, classification and deep learning. The contrast between hand-engineered features and raw-signal deep learning under an energy constraint is a useful example of representation choice being coupled to computational constraints.

**Potential value:** an optional example for representation learning, feature engineering and experimental trade-offs. PCA is a linear projection for dimensionality reduction; it is not analogous to a learned Transformer embedding in the sense of objective, supervision or contextual dependence.

### 4.4 RAG: valuable separation of model and application

The RAG course explicitly includes retrieval preparation and application evaluation. Its evaluation lesson asks for question/answer/context records and recommends reference answers, then introduces retrieval and generation metrics such as context precision/recall, faithfulness and answer relevance.

**Potential value:** a case study for the system-evaluation branch: evaluate retrieval and generation separately, preserve the retrieved contexts, include representative and out-of-scope questions, and compare controlled changes to chunking, embedding model and prompt.

**Technical qualifications found in the inspected embedding lesson:**
- It correctly contrasts static Word2Vec/GloVe/FastText word vectors with context-dependent representations.
- It groups BERT, GPT and Sentence-BERT together as if all were interchangeable sentence-embedding models. This needs qualification: BERT/GPT expose contextual token representations, whereas a sentence-embedding model requires a sentence-level representation/training or pooling contract; Sentence-BERT is specifically trained for sentence-level similarity/retrieval use.
- It says cosine similarity near 1 indicates semantic similarity and near 0 indicates dissimilarity. This is not a general semantic rule: cosine ranges from -1 to 1, and score interpretation depends on the embedding model, task, normalization and empirical calibration.
- The example's use of MTEB and NDCG@10 is useful for model selection, but a leaderboard score is not a substitute for evaluation on the target municipal corpus and query distribution.
- The source's use of Ragas is a practical evaluation pattern, but metric names, API and dataset schema are version-sensitive. The example code and actual scores have not been executed or validated.

These findings are based on the visible lesson text, not on independent reproduction of the course implementation.

### 4.5 Generative-AI course: a simplification that becomes misleading

The inspected lesson summary describes Transformers as encoder-decoder architectures that process whole sequences in parallel. This is not a general description of modern language models and does not describe GPT-style decoder-only autoregressive generation. Parallelism applies to the model's training/forward computation over known positions under causal masking; autoregressive inference generates successive tokens by feeding selected outputs back into the context.

**Disposition:** retain as a critical-pedagogy example; do not use as a technical authority or copy its summary into LLM Lab.

## 5. Differential comparison with LLM Lab

| Learner question | OpenClassrooms contribution | LLM Lab counterpart | Preliminary decision |
|---|---|---|---|
| What is a parameterized neural computation? | Neuron, MLP layers, matrix weights, chain-rule backpropagation | Neural-network foundations, computational spine, Build implementation | Compare selected derivation; likely optional bridge |
| Why do sequence models need memory? | RNN, BPTT, LSTM | Transformer/attention and causal sequence processing | Use as contrast, not prerequisite |
| How can text be represented numerically? | preprocessing, BoW, TF-IDF, static word embeddings | text/token IDs, token embedding matrix, contextual representations | Contrast only where it resolves a learner confusion |
| What do vectors and dimensionality mean? | PCA, multidimensional analysis, feature space | embedding spaces and hidden states | Possible optional mathematical example; verify current page first |
| How do I build a useful LLM application? | RAG retrieval, embeddings, vector DB, prompt and chat app | Separate applied-system and retrieval material | Candidate link/case study; inspect actual implementation |
| How do I evaluate an application? | Ragas metrics for retrieval and generation | Held-out next-token scoring and model evaluation | Strong opportunity to clarify two different evaluation objects |
| How do I explain generative AI to non-specialists? | Short explanatory task | LLM Lab's conceptual route and public-facing overview | Critical pedagogy comparison; reject inaccurate universal claims |

The main risk is category collapse:
- text preprocessing/tokenization versus model tokenization;
- word/document embeddings versus token embeddings and contextual hidden states;
- RAG retrieval evaluation versus language-model next-token evaluation;
- Transformer parallel forward computation versus autoregressive generation;
- classical RNN recurrence versus self-attention.

## 6. Preliminary integration decisions

1. **Deep Learning:** continue a targeted inspection of the neuron, MLP/backpropagation, BPTT and modularity lessons. Consider one optional cross-link or a short comparison in the existing neural-network/Transformer explanation. Do not add a mandatory RNN stage.
2. **NLP:** inspect the word-embedding and tokenization lessons, then compare them against the existing text representation page. Prefer a contrast table over a new NLP chapter.
3. **Machine Learning:** defer deeper review until a specific gap in loss, optimization, generalization or evaluation is identified.
4. **Data science / IoT:** defer notebook-level inspection unless a concrete PCA/feature-engineering example is needed for an existing mathematical explanation.
5. **RAG:** continue with the full evaluation lesson and implementation chapters. Candidate destination is the applied-system/evaluation branch, not the shared computational spine.
6. **Generative AI for citizens:** retain as a pedagogical counterexample; no learner-facing integration of its inaccurate Transformer summary.

No canonical page, concept, route or computational-graph change is proposed from this first pass. All six source records are registered with partial scan status; atomic extractions and source-specific reviews remain outstanding.

## 7. Validation and open work

- [x] Project owner issue created and linked to portfolio coordinator.
- [x] Existing source catalogue checked for duplicate OpenClassrooms records.
- [x] Six course-level source records added to the current catalogue.
- [x] Course overview and selected lesson evidence recorded with limitations.
- [ ] Create structured atomic extractions for the selected courses.
- [ ] Complete source-specific technical/pedagogical reviews.
- [ ] Inspect representative notebook/code assets and current dependency versions before recommending reproduction.
- [ ] Compare exact existing FR/EN LLM Lab page content and canonical concepts before any integration decision.
- [ ] Inspect remaining Ragas metric definitions and code; verify against current Ragas documentation.
- [ ] Inspect source rights and actual visual assets; preserve all existing LLM Lab illustrations.
- [ ] Validate catalogue schema, extraction schema, source links and final branch/PR.
- [ ] Render and inspect the site only if learner-facing content is changed.

**Revisit trigger:** a selected lesson, notebook or exercise yields a concrete learner-question improvement that is not already covered by LLM Lab, or a version/technical correction materially changes one of the recorded findings.
