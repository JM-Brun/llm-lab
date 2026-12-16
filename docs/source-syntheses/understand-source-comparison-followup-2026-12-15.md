# Complément d'audit des sources pédagogiques — parcours Understand

**Date :** 2026-12-15  
**Statut :** six comparaisons source/page réalisées ; décisions éditoriales et intégrations à finaliser.  
**Périmètre :** pages Understand et destinations Deepen associées. Ce document complète les dossiers existants ; il ne crée ni registre ni workflow parallèle.

## 1. Synthèse des six comparaisons

| Source | Destination | Apport distinctif | Décision / état |
|---|---|---|---|
| Bengio, Ducharme, Vincent & Jauvin (2003), [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html) | `language-representation.qmd` → `embeddings-deep-dive.qmd` | Les représentations distribuées permettent de partager l'information entre contextes et de généraliser au-delà des n-grammes observés. | L'apport est déjà mieux placé dans Deepen. Ne pas dupliquer dans la page de prévisualisation. Vérifier la présence de la source dans `data/sources.yml`. |
| Levy & Goldberg (2014), [Neural Word Embedding as Implicit Matrix Factorization](https://proceedings.neurips.cc/paper_files/paper/2014/hash/b78666971ceae55a8e87efb7cbfd9ad4-Abstract.html) | `embeddings-deep-dive.qmd` | Pont mathématique entre cooccurrences, objectif SGNS et factorisation implicite de PMI décalé ; distinction PMI/MI/PPMI/SPPMI et poids des paires fréquentes. | Source canonique, quatre items atomiques et bloc optionnel FR/EN intégrés ; hypothèses du décalage PMI explicitées. Scan partiel : figures non inspectées visuellement, code non exécuté, aucune expérience reproduite. |
| Radford et al. (2019), [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) | `tokenization-strategies.qmd`, en complément du code OpenAI GPT-2 | Le rapport décrit les choix de conception du byte-level BPE et le rôle du pré-traitement avant les fusions ; le code OpenAI épinglé fournit séparément l'ordre d'exécution exact. | Source du papier et extraction atomique enregistrées. Ne pas confondre description de conception et spécification complète du tokenizer ; aucune exécution ni reproduction expérimentale. |
| OpenAI, [GPT-2 byte-level BPE encoder](https://github.com/openai/gpt-2/blob/9b63575ef42771a015060c964af2c3da4cf7c8ab/src/encoder.py) (code original, révision épinglée) | `tokenization-strategies.qmd`, renvoi depuis `text-data.qmd` | Ordre exact regex → UTF-8 → mapping réversible des 256 octets → fusions BPE ; `Ġ` représente l'octet espace 32. | Source et quatre items extraits ; cas bilingue intégré à la branche de la PR #2364. Le dépôt expose l'encodage avec des rangs fixes, pas l'entraînement du tokenizer. Scan partiel : pas d'exécution ni d'audit des fichiers de vocabulaire/fusions. |
| Shaw, Uszkoreit & Vaswani (2018), [Self-Attention with Relative Position Representations](https://aclanthology.org/N18-2074/) | `positional-encoding-mechanisms.qmd` | Les représentations relatives peuvent intervenir à la fois dans la compatibilité Q–K et dans l'agrégation des valeurs ; distances relatives tronquées. | Vérification effectuée le 2026-12-15 : équations (3)–(5), clipping et portée expérimentale comparés au PDF éditeur et aux pages/diagrammes FR/EN. Les deux points d'insertion sont correctement décrits ; aucune correction éditoriale nécessaire. Le statut de scan reste partiel (pas de reproduction du code/expériences). |
| Elhage et al. (2021), [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html) | `queries-keys-values-advanced.qmd` | Regroupement analytique des projections en circuits QK (compatibilité pré-softmax) et OV (transfert du contenu) ; composition Q/K/V entre têtes. | Source distincte d'Olsson (2022), quatre items extraits et bloc bilingue intégrés dans le PR #2363, fusionné dans `main`. Équations adaptées à la convention vecteur-ligne ; périmètre attention-only et limites explicités. Scan partiel : pas de reproduction du code/expériences. |
| Jurafsky & Martin (2026), [Speech and Language Processing, 3rd ed. draft du 19 août 2026](https://web.stanford.edu/~jurafsky/slp3/ed3book.pdf) | `vraisemblance.qmd` et `evaluation-experimentale.qmd` | Contamination entraînement/test qui gonfle la vraisemblance et abaisse artificiellement la perplexité ; réutilisation du test set et rôle du devset ; contamination des benchmarks publics pendant le pré-entraînement des LLM. | Source et trois items extraits. Décision : placer l'effet direct sur la perplexité et la règle dev/test dans la page vraisemblance ; placer le risque de recouvrement avec le pré-entraînement dans l'exercice d'évaluation expérimentale. Intégré au changement #2366, fusionné dans la branche de la PR #2364, sans nouveau chapitre. Scan limité aux §§1.9.1 et 3.2–3.3. |

## 2. Précisions scientifiques à préserver

### 2.1 Bengio et Levy–Goldberg : deux contributions distinctes

Bengio et al. éclairent la raison représentationnelle du partage statistique entre contextes. Levy et Goldberg caractérisent mathématiquement l'objectif SGNS. Sous l'hypothèse de bruit unigramme \(P_n(c)=P(c)\) et dans le cas idéal où les produits scalaires peuvent être optimisés indépendamment (rang suffisant) :

\[
\mathbf w^\top \mathbf c = \operatorname{PMI}(w,c)-\log k.
\]

Plus généralement, en conservant une distribution de bruit \(P_n\) explicite :

\[
\mathbf w^\top \mathbf c = \log\frac{P(c\mid w)}{P_n(c)}-\log k.
\]

Ne pas dire que SGNS optimise directement une matrice SPPMI : SPPMI est une construction explicite apparentée, avec troncature à zéro. Distinguer PMI ponctuel (potentiellement négatif) et information mutuelle (espérance du PMI sous la distribution jointe). La distribution de bruit Word2Vec usuelle (P_n(c)\propto P(c)^{3/4}) ne correspond pas à l'hypothèse unigramme simple de la formule historique.

### 2.2 Shaw : les deux points d'insertion relatifs

Shaw et al. ne proposent pas seulement un biais scalaire sur les scores. Des vecteurs relatifs peuvent intervenir dans la compatibilité avec les clés et dans les représentations agrégées. Les résultats empiriques restent bornés aux expériences WMT 2014 de l'article ; ils ne démontrent pas une supériorité universelle.

### 2.3 Elhage : chemins QK et OV

Avec la convention vecteur-ligne du site :

[
Q=XW_Q,\quad K=XW_K,\quad V=XW_V.
]

On peut regrouper les paramètres :

[
W_{QK}=W_QW_K^\top,\qquad W_{OV}=W_VW_O.
]

Ainsi :

[
QK^\top=XW_{QK}X^\top,\qquad O=AVW_O=AXW_{OV}.
]

QK regroupe le chemin qui contribue au motif d'attention ; OV regroupe la transformation du contenu agrégé. C'est une réécriture analytique de paramètres existants, pas une opération supplémentaire du graphe computationnel. La source utilise une convention vecteur-colonne : ne pas recopier ses produits sans transposition. Son cadre repose largement sur des Transformers simplifiés attention-only ; ne pas généraliser sans réserve aux grands modèles avec MLP.

Elhage et al. (2021) et Olsson et al. (2022) ont des rôles complémentaires : cadre mathématique des circuits d'un côté, étude des induction heads de l'autre.

## 3. Travail déjà effectué

- Six sources ciblées comparées à leurs destinations pédagogiques.
- Contributions nouvelles, éléments déjà couverts et frontières Understand/Deepen distingués.
- Bloc optionnel Levy–Goldberg intégré en FR/EN dans le Deepen ; hypothèses du décalage PMI, bruit et distinctions PMI/MI/PPMI/SPPMI explicités.
- Radford et al. (2019) : papier GPT-2 enregistré séparément du code OpenAI `encoder.py` ; extraction atomique créée pour conserver le contexte de conception byte-level BPE, sans prétendre reproduire l'implémentation.
- Jurafsky & Martin (draft du 19 août 2026) : §§1.9.1 et 3.2–3.3 examinées ; source canonique et trois items extraits. L'effet de la contamination sur la perplexité et la séparation dev/test sont traités dans `likelihood` ; le recouvrement possible des benchmarks avec le pré-entraînement est traité dans `experimental-evaluation`, dans le changement #2366, fusionné dans la branche de la PR #2364.
- GPT-2 byte-level BPE : dépôt OpenAI épinglé à `9b63575ef42771a015060c964af2c3da4cf7c8ab`, source et quatre items extraits ; cas bilingue ajouté après le tableau des pré-tokenizers dans la branche de la PR #2364. Le texte distingue `Ġ` (octet 32), les frontières regex et le périmètre inférence-only du dépôt.
- Source et extraction Elhage distinctes d'Olsson (2022), quatre items atomiques, pages QK/OV bilingues intégrées dans la PR #2363 ; validation build/merge à effectuer.
- Précautions de notation, d'hypothèses et de portée scientifique explicitées.
- Dossiers Q/K/V et extractions Olsson/Conmy déjà présents repérés.
- Bengio et al. (2003) : absence du catalogue confirmée ; source et trois items atomiques ajoutés dans le draft [PR #2356](https://github.com/JM-Brun/llm-lab/pull/2356), avec statut de scan partiel. Le lien existait déjà dans les deux pages Deepen `embeddings-deep-dive`; aucun doublon n'a été ajouté dans la page Understand `language-representation`.
- Shaw et al. (2018) : équations (3)–(5), vecteurs relatifs côté clé/valeur, fonction de clipping et portée des résultats WMT 2014 vérifiés contre le PDF éditeur ; pages et diagrammes FR/EN contrôlés. Les contenus concordent, donc aucune modification de page n'est justifiée. Le scan reste partiel : aucun code ni résultat expérimental n'a été reproduit.

**Limite de statut :** l'enregistrement et l'extraction Bengio sont déjà intégrés à `main` via le PR #2356. Le présent ensemble conserve le bloc optionnel Levy–Goldberg bilingue et intègre la source et l'extraction Elhage ainsi que les pages QK/OV bilingues dans la PR #2363 ; validation build/merge à effectuer. Ce compte rendu ne vaut pas validation navigateur, accessibilité ou parité publiée FR/EN.

## 4. Travail restant

### P1 — Sources et extractions

- [ ] Vérifier chaque source dans `data/sources.yml` : identité, URL canonique, version/date, statut de scan, licence et relations explicites vers les pages.
- [x] Bengio (2003) : absence du catalogue confirmée ; source canonique enregistrée et extraction créée.
- [x] Levy–Goldberg (2014) : source canonique et quatre items atomiques enregistrés ; scan partiel explicite.
- [x] Elhage (2021) : source distincte d'Olsson (2022) et quatre items atomiques enregistrés ; scan partiel explicite.
- [x] Shaw (2018) : réutiliser les données existantes ; équations, locateurs et statuts vérifiés sans rescanner inutilement.

### P1 — Décisions éditoriales
- [x] Six ressources optionnelles déjà présentes dans les pages : Ecco, ICLR ICL, semantic entropy, HF perplexity, ARES et micrograd ; sources et extractions enregistrées, sans duplication de contenu.

- Six ressources pédagogiques optionnelles déjà présentes dans les pages FR/EN (Ecco, ICLR ICL, semantic entropy, HF perplexity, ARES, micrograd) : six sources canoniques et extractions ciblées enregistrées ; tous les items sont `already-covered` ; aucun contenu ni nouvelle étape du parcours n'est ajouté.

- [x] Levy–Goldberg : bloc optionnel intégré dans les pages Deepen FR/EN avec hypothèses, distinction PMI/MI/PPMI/SPPMI et distribution négative.
- [x] Elhage : bloc QK/OV et composition intégré en FR/EN avec convention vecteur-ligne et limite attention-only ; build/merge à valider.
- [x] Shaw : tableau et équations FR/EN vérifiés ; aucune omission ne justifie une modification de page.
- [x] Radford et al. (2019) : source du rapport GPT-2 et extraction distinctes du code OpenAI ; complément de provenance, sans nouvelle étape pédagogique.
- [x] Jurafsky–Martin : effet direct sur la perplexité et séparation dev/test dans `likelihood` ; risque de recouvrement avec le pré-entraînement dans `experimental-evaluation`.
- [x] Bengio : placement Deepen confirmé dans les deux langues ; aucun doublon ajouté à la page de prévisualisation.

### P2 — Validation proportionnée

- [ ] Vérifier ancres, liens et destinations dans les sources Quarto FR/EN.
- [ ] Vérifier cohérence des équations, dimensions et conventions locales.
- [ ] Après intégration seulement, rendre les pages concernées et inspecter formules, figures, liens et affichage responsive.
- [ ] Enregistrer séparément revue de source, correction scientifique, tests automatisés, rendu navigateur et accessibilité.

## 5. Garde-fous

- Pas de nouvelle étape Understand pour chaque source ou approfondissement.
- Pas de nouveau graphe ou registre : réutiliser sources, extractions, synthèses et métadonnées existantes.
- Pas de nouveaux nœuds computationnels QK/OV : ce sont des regroupements analytiques de paramètres.
- Ne pas confondre citation, source enregistrée, source scannée, extraction créée et contenu intégré.
- Ne pas prendre le nombre de sources ou d'idées comme mesure de qualité.
- Ne pas déclarer une intégration ou une validation visuelle sans vérification de la destination réelle.

## 6. Coordination et propriétaires

- Audit page par page Understand : [#2145](https://github.com/JM-Brun/llm-lab/issues/2145).
- Matrice de contributions intellectuelles : [#1739](https://github.com/JM-Brun/llm-lab/issues/1739) ; validation éditoriale différée : [#1905](https://github.com/JM-Brun/llm-lab/issues/1905).
- Dossiers Q/K/V : [perspectives complémentaires](qkv-complementary-perspectives-2026-11.md), [comparaison quatre sources](qkv-four-source-comparison-2026-11.md), [collection QKV](../source-reviews/qkv-source-collection.md).
- Synthèse positionnelle : [positional encoding](positional-encoding-source-synthesis-2026-11-26.md).

Ce complément daté est une preuve de comparaison et un plan de suite, pas un nouveau workflow ni un backlog concurrent. Les tâches concrètes restent dans leurs artefacts propriétaires.
