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


## 8. Additional course candidates discovered in the second catalogue pass

### 8.1 Analysez vos données textuelles — high relevance, uncertain maintenance

[Official OpenClassrooms course link](https://openclassrooms.com/en/courses/4470541-analysez-vos-donnees-textuelles) (course ID 4470541; official page did not render in this pass). The [MOOC Francophone catalogue entry](https://mooc-francophone.com/cours/analysez-vos-donnees-textuelles/) identifies an 8-hour French NLP course by Yannis Chaouche and describes three parts:
1. corpus exploration, cleaning and normalization;
2. Bag-of-Words, word embeddings and unsupervised topic modelling (LDA);
3. sentiment classification, including neural-network approaches.

It also advertises practical activities: preprocess a corpus for a summarization engine and classify text. This could be more complementary than the newer English-titled NLP course because it explicitly includes topic modelling and neural text classification.

However, this is currently **catalogue-level evidence**, not direct inspection of the OpenClassrooms course. A 2021 forum thread reports problems obtaining a dataset and an allegedly deprecated dependency. These are historical community reports, not independently verified facts about the current course. The official page could not be rendered, so its current maintenance state, code and datasets remain unknown.

**Disposition:** retain as a high-relevance but access/maintenance-uncertain candidate. Do not reproduce its environment or exercises until the actual course files and dependencies are inspected.

### 8.2 Objectif IA — useful public explanation, not a technical reference

[Objectif IA : initiez-vous à l'intelligence artificielle](https://openclassrooms.com/fr/courses/6417031-objectif-ia-initiez-vous-a-l-intelligence-artificielle) has a four-part route: AI overview, opportunities and risks, AI project foundations (ML, DL and general-purpose models), then conclusion. The selected chapter [Appréhendez les modèles d'IA à usage général](https://openclassrooms.com/fr/courses/6417031-objectif-ia-initiez-vous-a-l-intelligence-artificielle/8240121-apprehendez-les-modeles-d-ia-a-usage-general) was inspected in full text.

It offers a useful public-facing progression from foundation models and generative modalities to GPT, next-token prediction, RLHF and societal implications. It also explicitly says GPT does not have a truth objective, which is a useful corrective.

Several formulations need critical handling:
- It repeatedly says **next word** rather than next token. This is an introductory simplification that becomes technically wrong if reused in a computational explanation.
- It presents a single next-word probability example with a highly specific percentage; without the model, tokenizer, context and decoding/evaluation conditions, this is not a reusable general fact.
- It says GPT is non-deterministic and implies identical questions will probably produce different answers. This depends on sampling/decoding configuration; greedy decoding with fixed inputs and deterministic execution can be repeatable.
- It describes pretraining as reading “millions” of books and websites and says the model's knowledge stops at a training date. This is a loose metaphor, not a faithful account of corpus composition, parameterized learning or deployed-system updates.
- The RLHF explanation is intentionally broad and should not be used as a complete account of post-training.

**Disposition:** use as a pedagogical comparison and misconception inventory. Its sequence from general AI → model family → generative use → next-token prediction → post-training/safety is worth comparing with LLM Lab's orientation page, but its technical simplifications should not be copied.

## 9. Updated priorities

| Candidate | Priority | Reason |
|---|---|---|
| Deep Learning | P1 | Strong foundations in layers, gradients, BPTT and modular computation |
| Introduction to NLP | P1 | Clear contrast between preprocessing, sparse vectors and static word embeddings |
| Analysez vos données textuelles | P1, conditional | Richer NLP route with LDA and neural classification; direct access and maintenance unverified |
| Machine Learning | P2 | General optimization/model foundations; inspect only against a demonstrated gap |
| Data science for IoT | P2 | Mathematical/experimental case for PCA, features and resource constraints |
| RAG for an LLM | P1 applied branch | Retrieval/generation separation and practical RAG evaluation |
| Objectif IA | P2 pedagogy | Useful high-level teaching route and explicit simplifications |
| Generative AI for European citizens | P2 pedagogy | Public explanation and exercise; one misleading Transformer summary identified |

The next efficient tranche is to inspect the **actual NLP lesson content and current environment** for the two NLP courses, then compare their distinctive contributions. Do not spend time on further generic AI introductions before this is resolved.


## 10. Second-stage lesson inspection and extraction — 2026-12-15

The next tranche directly inspected course pages and selected lesson texts, rather than relying only on course summaries.

### 10.1 Deep Learning: layer equations and chain-rule backpropagation

Direct lesson: [Explorez les réseaux de neurones en couches](https://openclassrooms.com/fr/courses/5801891-initiez-vous-au-deep-learning/5814616-explorez-les-reseaux-de-neurones-en-couches).

The lesson moves from a single neuron's inability to solve non-linearly separable problems to a multilayer perceptron. For one layer it writes:
- weighted sum: S_j = sum_i w_ji x_i;
- activation: y_j = f(S_j);
- parameter gradient: dL/dw_ji = (dL/dy_j) f'(S_j) x_i.

It then explains that the gradient with respect to a layer's input sums contributions over downstream paths and is passed to the preceding layer. This is a clear, compact teaching sequence from parameterized forward computation to reverse-mode chain-rule propagation.

**Comparison with canonical LLM Lab:** the current French language-representation page already explains learned vectors and their relation to parameters; the embedding-space lesson explains that the lookup table is learned and that gradients can update its rows; and the gradients lesson already connects loss, chain rule, parameters and numerical verification. The OpenClassrooms derivation therefore reinforces an existing core rather than exposing a missing concept. It may still be useful as an alternative worked example, but adding another derivation to the main route would duplicate the current explanation.

### 10.2 Deep Learning: BPTT and recurrent gradient pathologies

Direct lesson: [Maîtrisez les algorithmes d'apprentissage des réseaux récurrents](https://openclassrooms.com/fr/courses/5801891-initiez-vous-au-deep-learning/6151786-maitrisez-les-algorithmes-d-apprentissage-des-reseaux-recurrents).

The lesson's sequence is:
1. identify why a recurrent cycle cannot be handled by the ordinary feedforward layer-by-layer account as drawn;
2. unroll the recurrence over a finite number of time steps;
3. apply backpropagation to the unrolled graph, with recurrent weights shared across time;
4. discuss vanishing and exploding gradients;
5. introduce gradient clipping as a practical control for exploding gradients;
6. identify the long-range dependency limits of a simple/vanilla RNN and motivate gated memory cells such as LSTM/GRU.

The finite unrolling described for training is a practical truncation choice; it should not be confused with the conceptual act of representing recurrent computation as a time-unrolled graph. The course's statement that RNNs are the current reference for sequence processing is time-sensitive and is not adopted as a present-day general claim.

**Comparison with canonical LLM Lab:** the existing computational spine already treats the Transformer as a differentiable composition whose parameters are updated through backpropagation. The RNN lesson adds a useful historical/architectural contrast for how a recurrent graph is unrolled, but it does not warrant an RNN prerequisite in the main learning route.

### 10.3 Deep Learning: modular architecture — useful intuition, bounded claim

Direct lesson: [Construisez des architectures neuronales modulaires](https://openclassrooms.com/fr/courses/5801891-initiez-vous-au-deep-learning/5814661-construisez-des-architectures-neuronales-modulaires).

The lesson emphasizes composing dense, convolutional and recurrent layer families and training the resulting network through a shared gradient-based learning procedure. Its LEGO-like architectural composition is a useful teaching move.

Its sentence that these layer types are all made of weighted sums and nonlinear activations is a simplification for the layer families treated in that course, not a universal definition of modern neural-network operations. A Transformer also includes attention, masking, residual paths, normalization and other operations that should not be collapsed into that description.

### 10.4 NLP: static embeddings and the sparse/dense contrast

Direct lesson: [Discover the Power of Word Embeddings](https://openclassrooms.com/fr/courses/6532301-introduction-to-natural-language-processing/8082110-discover-the-power-of-word-embeddings).

The lesson contrasts TF-IDF document-term matrices (large and sparse) with dense, fixed-dimensional lexical vectors from Word2Vec, GloVe and fastText. It demonstrates retrieval of a word vector, nearest neighbours and cosine similarity through Gensim. It also discusses corpus bias, finite vocabularies and out-of-vocabulary words.

A technical qualification is required: the course calls pretrained vectors "universal" and "absolute" and says their representation is independent of the corpus being used. The accurate scope is narrower: once a particular pretrained model is fixed, its vector for a vocabulary item is fixed; the learned space itself depends on the training corpus, objective, preprocessing, architecture and hyperparameters. The lesson later acknowledges corpus-specific bias, and its own comparison of glove-twitter, glove-wiki and word2vec-google-news makes corpus dependence visible.

### 10.5 NLP: compare and train Word2Vec, GloVe and fastText

Direct lesson: [Train Your First Embedding Models](https://openclassrooms.com/fr/courses/6532301-introduction-to-natural-language-processing/8082403-train-your-first-embedding-models); indexed lesson text for [Compare Embedding Models](https://openclassrooms.com/fr/courses/6532301-introduction-to-natural-language-processing/8082220-compare-embedding-models).

The course presents:
- Word2Vec CBOW: predict a target from context;
- Word2Vec Skip-gram: predict context from a target;
- GloVe: use global co-occurrence statistics;
- fastText: compose word representations from character n-grams, which helps with unseen word forms.

The practical experiment preprocesses Shakespeare lines with a simple regex tokenizer, then trains Gensim Word2Vec with vector_size=50, window=7, min_count=3, sg=1 and epochs=40. It changes sg, window and epochs and compares nearest-neighbour results. The course then distinguishes intrinsic evaluation (comparison to lexical references or human annotation) from extrinsic evaluation on downstream tasks.

This is a useful experiment because it makes corpus and hyperparameter dependence observable. It is not, however, an experiment on GPT's subword tokenizer or on the token embedding table used in a decoder-only language model. Word-level regex tokenization in this exercise is a corpus-preparation decision for the Word2Vec experiment.

### 10.6 Exact comparison with current LLM Lab content

The current LLM Lab Deepen page already contains:
- a historical transition from static Word2Vec vectors to contextualized representations;
- the CBOW/Skip-gram distinction;
- the same Otis example to contrast static and contextualized representations;
- a warning that the transition is not a single linear replacement story;
- links to Mikolov et al. (2013), Bengio et al. (2003) and Peters et al. (2018);
- a separate dossier on embedding families, cosine similarity and geometric interpretation.

The current embedding-space page already explains the lookup table, the fixed vector for a given ID at fixed parameters, the difference between initial and contextualized representations, and the fact that gradients update the learned table. The current gradients page already covers the chain rule and backpropagation.

Therefore:
- **No new core explanation is justified** from these OpenClassrooms chapters.
- The Deep Learning derivation is already covered for the main route; it can remain an alternative source for maintainers.
- The BPTT chapter is a case-study candidate for an optional contrast, not a mandatory prerequisite.
- The static-embedding distinction is already present in the Deepen route; the course's Word2Vec practical exercise is a possible optional lab, but it would add a second training objective and environment outside the main GPT Build. Defer until a learner task demonstrates demand.
- Intrinsic/extrinsic evaluation of lexical embeddings must remain separate from next-token scoring, held-out cross-entropy and perplexity in LLM Lab.

### 10.7 Structured extraction files

Two source-level extraction records have now been created:
- data/extractions/openclassrooms-deep-learning-course.yml
- data/extractions/openclassrooms-nlp-course.yml

They contain source-local pedagogical reconstructions, typed source-local graphs, declared versus inferred outcomes/prerequisites, exact lesson locators, technical caveats and item-level dispositions. They are not new canonical concept or computational registries.

The corresponding source records remain partially-scanned; only their integration status is advanced to reviewed. The uninspected course components remain explicitly outside the claim of coverage.

## 11. Updated decision

The best value of these two courses is now established as reinforcement and contrast, not missing core coverage. No learner-facing page edit is proposed. The remaining high-value OpenClassrooms work is to inspect the RAG implementation/evaluation lessons and determine whether they add a genuinely distinct application-evaluation perspective. The older NLP course (4470541) remains conditional on direct access and maintenance verification.


## 12. RAG course: application pipeline and evaluation

The RAG course has now been inspected beyond its overview. Direct lesson text was accessed for:
- [Préparez vos données](https://openclassrooms.com/fr/courses/8532116-mettez-en-place-un-rag-pour-un-llm/8617513-preparez-vos-donnees);
- [Transformez vos données textuelles en vecteur](https://openclassrooms.com/fr/courses/8532116-mettez-en-place-un-rag-pour-un-llm/8617514-transformez-vos-donnees-textuelles-en-vecteur);
- [Créez votre base de données vectorielle](https://openclassrooms.com/fr/courses/8532116-mettez-en-place-un-rag-pour-un-llm/8617515-creez-votre-base-de-donnees-vectorielle);
- [Evaluez et améliorez votre système RAG](https://openclassrooms.com/fr/courses/8532116-mettez-en-place-un-rag-pour-un-llm/8619049-evaluez-et-ameliorez-votre-systeme-rag).

### 12.1 Document preparation: useful application breadth

The data-preparation chapter includes PDF text extraction (PyPDF2, PyMuPDF4LLM, MarkItDown), OCR for scans (EasyOCR and GOT OCR), and speech-to-text transcription (Whisper). It then places acquisition, storage, processing and governance in a data lifecycle, explicitly mentioning privacy, security and GDPR.

This is useful for showing that a RAG pipeline begins before embeddings: source format, extraction quality, structure, metadata and governance condition what can later be retrieved. It is an applied data-engineering perspective, not a new LLM-internal mechanism.

### 12.2 Embeddings: an important interface distinction

The vectorization lesson contrasts static word embeddings (Word2Vec/GloVe/FastText) with contextualized representations and sentence embeddings. It then demonstrates Sentence Transformers and Mistral embeddings, cosine similarity, MTEB model selection and a document-similarity exercise.

Several statements need qualification:
- BERT/GPT contextual token representations are not automatically sentence embeddings. Sentence-level embeddings require an explicit pooling/model/training contract; Sentence-BERT is designed for this use.
- Embedding dimensions are not generally individually interpretable features corresponding one-to-one to properties of the original text.
- A cosine score near 1 or near 0 is not a universal semantic threshold; interpretation depends on model, normalization, task and empirical score distribution.
- A benchmark such as MTEB can narrow model choices, but it does not replace evaluation on the target corpus and query distribution.

### 12.3 Chunking and vector index: practical material, code needs repair

The vector-database chapter compares:
- recursive character chunking with overlap (example: 1,000 characters, 200 overlap);
- markup-based chunking for Markdown/HTML structure;
- semantic chunking using NLP sentence boundaries.

It then chooses FAISS, demonstrates Mistral document embeddings and a FAISS IndexFlatL2 index, and searches the top-k nearest documents. The exercise asks learners to justify and implement a chunking strategy.

The chapter has useful implementation-level teaching material, but the inspected code should not be copied as-is:
- the query example assigns the function itself (`query_embedding = embed_text`) rather than calling it with the query, so the printed code does not produce a query vector;
- the semantic chunking snippet appears to append segments without correctly resetting/flushing its current buffer; verify and repair before reuse;
- IndexFlatL2 ranks by L2 distance, not cosine similarity. If cosine is intended, the vector normalization and index metric must be made explicit;
- the listed Mistral SDK version and imports are historical and require current compatibility checks.

These are findings from the published lesson text, not from executing the code.

### 12.4 RAG evaluation: the strongest contribution

The Ragas lesson proposes one record per test case with:
- question;
- generated answer;
- exact retrieved contexts supplied to the model;
- reference answer / ground truth.

It recommends representative and difficult questions, including out-of-scope queries. It then separates:
- **retrieval:** context precision and context recall;
- **generation:** faithfulness and answer relevancy.

This makes the failure boundary visible: a system can retrieve poor evidence, or retrieve useful evidence but generate an answer that is ungrounded or irrelevant. The lesson also recommends inspecting per-question failures, not only average scores, and using a repeated evaluate → analyze → hypothesize → change → re-evaluate loop.

The metric distinction is useful, but the lesson's definitions are simplified:
- Current official Ragas documentation defines Context Precision as ranking relevant chunks above irrelevant ones, using a ranking-sensitive average-precision formulation; it is not merely the raw proportion of relevant information.
- Context Recall evaluates whether relevant information from the reference is present in retrieved contexts.
- Faithfulness measures whether response claims are supported by the supplied context; it is not a guarantee of truth outside that context.
- Answer Relevancy measures the relation between answer and question; it is not factual correctness.
- The course's suggested generic thresholds above 0.8 or 0.9 are not universal acceptance criteria.

The code imports the older Ragas metrics API. The current official migration guidance recommends the collections-based API for new projects and documents deprecation/removal of the legacy API. The course code was not executed. The official verification pages are registered as [Ragas official evaluation metrics documentation](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/) and its [legacy API migration guide](https://docs.ragas.io/en/stable/howtos/migrations/migrate_from_v03_to_v04/).

### 12.5 Comparison with current LLM Lab

The existing LLM Lab pages already cover much of the course's application architecture:
- [Document retrieval](../../site/fr/document-retrieval.qmd) covers ingestion/parsing, chunking, lexical/dense/hybrid retrieval, reranking, candidate recall, ranking metrics (MRR/nDCG), latency and cost. It also explicitly states that RAG does not always require a vector database or embeddings.
- [RAG, memory and context transmission](../../site/fr/rag-memory-boundaries.qmd) distinguishes available, stored, indexed, retrieved, transmitted and used information, and explains why retrieval alone does not make evidence available to the model.
- The central computational spine keeps this application pipeline distinct from token-level next-token scoring, cross-entropy and parameter learning.

The most promising complement is narrower: a concise application-level evaluation perspective connecting retrieved contexts to generated answer grounding and question relevance. The existing Practice exercise already asks learners to separate retrieval quality from use quality, so the metric mapping and per-case diagnostic loop have been added there in both languages, consistent with the boundary recorded in issue #1688. This is not the same as next-token likelihood/perplexity and is not added to the Deepen or model-training/scoring route.

### 12.6 Integration decision

- Document extraction, chunking, FAISS and retrieval-family content: **already covered or link by reference**; do not duplicate the existing document-retrieval page.
- Sentence embedding versus contextual token-state distinction: **clarify only if a concrete ambiguity remains**; the current LLM Lab representation pages already separate these objects.
- RAG evaluation dataset, faithfulness and answer relevancy: **integrated into the existing bilingual Practice exercise** for RAG/memory. Preserve the retrieval/generation distinction and qualify Ragas version/API.
- The course's code examples: **do not reproduce without repair and current dependency verification**.

A structured extraction has been created at `data/extractions/openclassrooms-rag-course.yml`. The OpenClassrooms RAG source remains `partially-scanned`, with integration status `reviewed`. The official Ragas documentation used to verify metric semantics/API status is registered separately as `ragas-official-evaluation-metrics-docs`.

## 13. Current audit inventory

- 8 OpenClassrooms course records from the discovery phase, with the RAG course now deeply inspected at selected lesson level.
- 3 structured OpenClassrooms course extractions: Deep Learning, NLP and RAG.
- 1 separate official Ragas documentation source used for technical verification.
- No course is claimed fully scanned; media, full code execution, quizzes and all lessons remain outside the inspection boundary unless explicitly recorded.
- The existing bilingual Practice exercise has been extended; no new lesson or route has been created.


## 14. Machine Learning course: generalization and model selection

The course [Initiez-vous au Machine Learning](https://openclassrooms.com/fr/courses/8063076-initiez-vous-au-machine-learning) reports an update date of 2025-09-30. Its overview describes a four-part, 10-hour introduction: model and algorithm, predictive functions, data transformation, and performance optimization.

Three representative lessons were inspected:
- [Abordez le domaine d'application du Machine Learning](https://openclassrooms.com/fr/courses/8063076-initiez-vous-au-machine-learning/8296925-abordez-le-domaine-d-application-du-machine-learning);
- [Améliorez le modèle](https://openclassrooms.com/fr/courses/8063076-initiez-vous-au-machine-learning/8299917-ameliorez-le-modele);
- [Augmentez la robustesse de vos modèles](https://openclassrooms.com/fr/courses/8063076-initiez-vous-au-machine-learning/8300129-augmentez-la-robustesse-de-vos-modeles).

The selected material uses a decision-tree classifier on Paris tree data to show the difference between underfitting and overfitting as tree depth changes. A second example introduces Ridge/L2 regularization through polynomial regression. The final chapter introduces K-fold cross-validation and GridSearchCV for hyperparameter selection.

### Technical assessment

The broad concepts are useful, but the treatment is introductory and several points need qualification:
- The assumption that train, test and production distributions are statistically similar is a simplifying i.i.d.-style assumption, not a universal property. Distribution shift and changing data-generating processes need separate treatment.
- Overfitting is described as failure to extrapolate. More generally, it is poor generalization to the target population; it is not restricted to extrapolation outside the training range.
- The chapter says linear and logistic regressions have no parameters, apparently using *parameters* to mean tunable hyperparameters. Regression coefficients are fitted model parameters.
- Random K-fold splits are not appropriate for every sampling design. Grouped, temporal or otherwise dependent observations require a split strategy that respects the deployment target.
- The GridSearchCV example selects hyperparameters using cross-validation, but does not make an untouched final test protocol explicit. Reusing the test set while comparing configurations can bias the final performance estimate.

### Comparison with LLM Lab

The existing [training loop](../../site/fr/training-loop.qmd) already explains training/validation/test roles, generalization gap, data leakage and validation-based decisions for next-token training. [Experimental evaluation](../../site/fr/evaluation-experimentale.qmd) treats grouped dependence and selection bias in more depth; [double descent](../../site/fr/double-descent.qmd) provides a more nuanced account of generalization in overparameterized neural networks.

**Disposition:** no new lesson or route. Keep the course as an introductory external reference and as a classical-ML contrast. Its two inspected contributions are registered in `data/extractions/openclassrooms-machine-learning-course.yml`.

## 15. Data science / IoT course: PCA as an optional geometric bridge

The course [Découvrez la science des données pour les objets connectés](https://openclassrooms.com/fr/courses/5919236-decouvrez-la-science-des-donnees-pour-les-objets-connectes) reports an update date of 2025-01-23. Its use case is activity recognition from smartphone accelerometer and gyroscope signals. The course moves from derived features and multivariate exploration to supervised statistical learning, then compares this with deep learning on raw signals.

The lesson [Comprenez l'analyse en composantes principales](https://openclassrooms.com/fr/courses/5919236-decouvrez-la-science-des-donnees-pour-les-objets-connectes/6068921-comprenez-l-analyse-en-composantes-principales) was inspected through indexed lesson text. Direct page rendering was unavailable. The text covers:
- univariate and pairwise exploration before multivariate analysis;
- covariance and correlation matrices;
- eigenvalues and eigenvectors as principal directions and variances;
- explained variance and cumulative explained variance;
- individual and variable factor maps;
- centred-only versus standardized PCA;
- geometric projection onto a lower-dimensional subspace.

The mathematical distinction matters: retaining the complete orthonormal basis is a change of basis; retaining only the first (k) components is a lossy projection. PCA preserves directions of high variance, not necessarily task-relevant information or semantic relations. Variable scaling also changes the analysis, hence the covariance-versus-correlation distinction.

### Comparison with LLM Lab

The inspected [embedding-space](../../site/fr/embedding-space.qmd) lesson establishes the lookup table and vector geometry but does not teach PCA. PCA could support an optional experiment that projects a collection of token embeddings into two dimensions, provided the learner is told explicitly that:
- the 2D coordinates are an external visualization, not the model's native embedding dimensions;
- the projection discards information;
- high retained variance does not prove semantic faithfulness;
- distances in the projection need not preserve all original-space distances.

**Disposition:** candidate optional Practice experiment only; no new core lesson or prerequisite. The extraction is recorded in `data/extractions/openclassrooms-data-science-iot-course.yml`. The notebook, dataset, video and figures remain uninspected and the experiment has not been executed.

## 16. Generative AI for citizens and older NLP course

### Objectif IA: overlap with the citizen-facing course

The course [Objectif IA : initiez-vous à l'intelligence artificielle](https://openclassrooms.com/fr/courses/6417031-objectif-ia-initiez-vous-a-l-intelligence-artificielle) was previously inspected at full-outline level and through one selected chapter on general-purpose AI models. Its public-facing sequence introduces foundation models, generative AI, GPT/Transformers, next-word prediction and RLHF.

Its value overlaps strongly with the newer citizen-facing course and with the current LLM Lab overview. The selected chapter also uses simplified next-*word* language and broad descriptions of pretraining and non-determinism that need qualification. No distinct learner outcome or unique technical mechanism was identified that would justify another extraction or page.

**Disposition:** reviewed and retained as a link-only introductory reference; no additional atomic extraction. Prefer the newer citizen-facing course as the critical-pedagogy case because its technical chapter and communication exercise were inspected more directly.

### Generative AI for a European citizen

The course [Découvrez les enjeux de l'IA générative pour un citoyen européen](https://openclassrooms.com/fr/courses/8531141-decouvrez-les-enjeux-de-l-ia-generative-pour-un-citoyen-europeen) reports an update date of 2026-01-09 and an eight-hour, beginner-level structure. Its wider curriculum includes everyday uses, media, culture, education, health and sustainable AI. The selected technical chapter was rechecked against its current indexed text.

The chapter has a useful communication exercise: produce a 200–250 word explanation of tokenization/embeddings, attention and Transformers for a non-technical executive audience. Its pedagogical value is distinct from its technical precision.

Corrections required when using it as a technical source:
- It conflates the initial token embedding selected by an ID with contextualized hidden states when it says the same word receives different embeddings depending on context.
- It describes attention as identifying the most important words. This is a useful first metaphor but not a literal mechanism: attention computes learned, query/key-dependent weights and weighted value aggregation; weights alone are not a complete explanation of feature importance.
- It says Transformers process whole sequences in parallel. Training can compute sequence positions in parallel under a causal mask, but standard autoregressive GPT generation is sequential across newly generated tokens.
- Its generated summary describes encoder-decoder as the general Transformer architecture, although the chapter itself later distinguishes encoder-only BERT and decoder-only GPT.
- Its narrative that early layers recognize letters, middle layers grammar and deep layers global meaning is not a universal layer-by-layer account.

**Disposition:** critical-pedagogy reference and optional communication pattern only. The canonical LLM Lab route already treats token IDs, embedding lookup, contextualization, attention and Transformer variants separately. No new lesson is justified. Extraction: `data/extractions/openclassrooms-generative-ai-eu-course.yml`.

### Older course: Analysez vos données textuelles

The official URL was rechecked directly on 2026-12-15. It returned only an OpenClassrooms browser-compatibility fallback asking for a modern browser with JavaScript; no course metadata or lesson body was available. The course description and programme therefore remain based on the third-party MOOC Francophone catalogue record, not on direct inspection of the course. Its current maintenance state, version, notebooks, dependencies and reuse status remain unknown.

**Disposition:** deferred. The newer NLP course (6532301) already supplies a more accessible source for word embeddings; do not spend further audit time on the older course unless direct course content or a distinct learner question becomes available.

## 17. Updated inventory and next boundary

- 8 OpenClassrooms course records; 4 selected course extractions now exist for Deep Learning, NLP, RAG and Machine Learning, plus the new IoT/PCA and generative-AI-for-citizens extractions (6 OpenClassrooms extractions total).
- 1 separate official Ragas verification source.
- The Machine Learning and citizen-facing courses have been reviewed at selected lesson level; the IoT course has one selected mathematical lesson inspected through indexed text.
- The older NLP course remains metadata-only because its official page exposes no usable course content.
- No course is claimed fully scanned. Notebooks, code, figures, video, quizzes and learner work are uninspected unless a scan record explicitly says otherwise.
- No new core lesson or route has been introduced. The only learner-facing integration remains the bounded RAG evaluation extension in the existing bilingual Practice exercise.
- The PCA visualization experiment remains a candidate, not an implementation commitment. It should be accepted only if an actual learner task and a reproducible embedding dataset justify it.


## 18. Cross-project learner-question crosswalk — OpenClassrooms, Raschka and Hugging Face

This is a bounded comparison against the existing project-level evidence, not a new scan of the Raschka or Hugging Face sources. Raschka is represented by the completed project synthesis pinned to `f03d8e8` (2026-12-03). Hugging Face is represented by the living-course review with selected lesson-body coverage across Chapters 2–12 and deeper coverage of Chapters 10–12; the course revision is not immutably pinned and its remaining evidence gaps stay under issue #765.

| Learner question | OpenClassrooms contribution | Raschka contribution | Hugging Face contribution | LLM Lab destination and decision |
|---|---|---|---|---|
| How does text become model input? | NLP course contrasts sparse document representations with static word vectors; the RAG course adds parsing/chunking and sentence-embedding use. | Chapter 2 links text preprocessing, token IDs, windows and batches to the GPT implementation. | Chapter 6 builds WordPiece/BPE/Unigram tokenizers component by component; Chapters 2 and 6 show tokenizer/model pipeline behavior and fast-tokenizer offsets. | Canonical text-data, tokenization and representation pages already separate these contracts. Keep OpenClassrooms as historical/static-embedding reference and HF as optional API workshop; do not merge tokenizer IDs, static vectors and contextual states. |
| How do parameters learn? | Deep Learning gives a layer-level chain-rule derivation and RNN/BPTT contrast; Machine Learning gives classical train/test, regularization and cross-validation examples. | Chapters 3–5 provide the strongest end-to-end implementation sequence for attention, GPT assembly and next-token pretraining; Chapters 6–7 cover downstream adaptation. | Chapter 3 provides Trainer/custom-loop and learning-curve workflows; Chapter 11 covers SFT/LoRA; Chapter 12 introduces GRPO/TRL. | LLM Lab gradients/training-loop and the gated Build path remain canonical. No RNN prerequisite, second GPT implementation, or duplicate training lesson. HF's applied workflows remain contextual references. |
| How should training data be prepared and trusted? | RAG course surveys PDF/OCR/ASR extraction, chunking and governance; ML course introduces train/test and cross-validation. | Chapter 2/5 show a transparent text-to-batch path and a deliberately small training example, with explicit caveats about generalization. | Chapter 5 covers Datasets transformations, memory mapping and streaming; Chapter 10 covers annotation guidelines, human review and traceability. | Corpus-preparation is canonical. HF's annotation and streaming contributions are already integrated there; OpenClassrooms RAG extraction is by-reference because parsing/chunking is covered. No additional OC lesson is justified. |
| How is retrieved evidence connected to a generated answer? | RAG course covers chunking, vector search, evaluation sets, retrieval/generation metrics and per-case iteration. | The audited book's main scope is GPT construction/training/adaptation; it does not supply a comparable RAG-system route. | Chapter 5 includes a FAISS semantic-search example, but not a full RAG evaluation workflow in the inspected material. | Document retrieval and RAG-memory boundaries remain canonical. The only accepted OpenClassrooms contribution is the bounded evaluation/diagnostic extension in existing bilingual Practice. Keep application-level grounding metrics separate from token likelihood, cross-entropy and parameter training. |
| How can high-dimensional representations be inspected visually? | The IoT course's PCA lesson supplies covariance/correlation, eigendecomposition, explained variance and factor-map interpretation. | No distinct PCA-based embedding visualization contribution was identified in the project-level audit. | The embedding Space review describes a token-neighbour atlas/graph built from a named checkpoint; live interaction and a pinned-checkpoint reproduction remain unverified under #765. | Existing embedding-space and local vector-inspection resources are the base. PCA remains a candidate optional experiment only; it must show projection distortion and not present 2D coordinates as native embeddings or semantic truth. |
| How can the model be explained to a non-specialist? | The citizen-facing course asks for a short explanation of tokenization, embeddings, attention and Transformers. | The book prioritizes implementation-led understanding and executable construction. | The course spans conceptual learning and applied library workflows, with task-specific explanations. | The communication exercise is a useful teaching pattern, not a technical gap. Reuse it only inside an existing Practice activity if a concrete learner outcome warrants it. |

### Route architectures are complementary, not interchangeable

- **OpenClassrooms** offers several independent, audience-specific courses: classical ML, NLP, deep learning, data science and an applied RAG course. Their chapter sequences are local to each course and should not be concatenated into one prerequisite chain.
- **Raschka** offers a coherent implementation-led route from text to a trained/adapted GPT, with exercises and code as the principal teaching medium. Its canonical project audit is complete, subject to the explicitly partial Appendix B source boundary.
- **Hugging Face** offers an ecosystem/library-oriented route: model use, fine-tuning, datasets, tokenizers, tasks, sharing, curation and reasoning-model workflows. Its project audit remains open for scope/version reconciliation; the current review is not an immutable snapshot of the whole ecosystem.
- **LLM Lab** keeps the conceptual Understand route, implementation-dependent Build path, optional Deepen material and Practice/experiments distinct. External routes are attached to the learner question they answer; their chapter order is not imported.

### Crosswalk disposition

The OpenClassrooms tranche contributes source-local teaching models and a bounded RAG Practice extension, not a new core route. The remaining differentiating candidates are PCA visualization and the Word2Vec experiment; both remain deferred until a specific learner task, reproducible data and a maintainable bilingual activity are established. Revisit only when those conditions or the upstream course evidence materially change.


### Synchronisation et correction du contrôle — 2026-12-15

- Synchronisation de la branche avec les trois commits récents de `main`, en conservant les neuf nouveaux enregistrements du PR et les trois enregistrements ajoutés sur `main` (`data/sources.yml` contient désormais 208 sources, sans identifiant dupliqué).
- Correction du nom du fichier d'extraction PCA pour respecter le contrat du validateur : `data/extractions/openclassrooms-data-science-iot-course.yml` correspond à `source_id: openclassrooms-data-science-iot-course`.
- Le premier passage CI a révélé cette incohérence de nommage. Le fichier a été renommé ; une nouvelle exécution CI et Quarto est en cours sur le commit `e3bb29eab9397767d36abc66780ba0bce650da40`.
- Le PR est désormais synchronisé avec `main` et GitHub le déclare fusionnable. Ne pas considérer les contrôles comme réussis avant la fin des nouveaux runs.
