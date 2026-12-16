# Audit pédagogique comparatif — parcours Understand : entrée et représentations

**Date :** 2026-12-16  
**Périmètre :** parcours principal *Understand / Théorie*, étapes `orientation`, `text-input` et `representations` de `data/guided-route.yml`.  
**Hors périmètre :** parcours Build, exercices, ateliers d'entraînement, implémentation et benchmark de performance.  
**Nature :** audit comparatif documentaire et éditorial ; ce n'est ni une évaluation des acquis d'apprenants ni un audit du rendu actuel dans tous les navigateurs.

## 1. Objet et méthode

Cette première partie du parcours construit les objets qui entrent dans le Transformer. Elle doit empêcher trois confusions fondamentales :

1. le texte et les tokens ;
2. les IDs et les vecteurs d'embedding ;
3. les vecteurs initiaux et les états contextualisés.

Le parcours comprend une page d'orientation, une page-pont et cinq leçons réparties entre texte et représentations.

| Ordre | Page | Responsabilité pédagogique |
|---:|---|---|
| Orientation | [Panorama LLM](../../site/fr/llm-overview.qmd) | Donner le modèle mental de prédiction du prochain token et des trois usages |
| Texte | [Représenter le langage](../../site/fr/language-representation.qmd) | Motiver les représentations numériques et cartographier les dimensions |
| Texte | [Texte aux tokens](../../site/fr/text-data.qmd) | Suivre texte → tokens → IDs et comprendre le contrat tokenizer–poids |
| Représentations | [Espace des embeddings](../../site/fr/embedding-space.qmd) | Comprendre le lookup d'une ligne et la forme des vecteurs |
| Représentations | [Encodage positionnel](../../site/fr/positional-encoding.qmd) | Comprendre pourquoi et comment l'ordre intervient |
| Représentations | [Représentations contextualisées](../../site/fr/contextualized-representations.qmd) | Distinguer lookup initial et états cachés dépendant du contexte |

## 2. Ressources externes comparées

### 2.1 3Blue1Brown — Transformers, the tech behind LLMs (Deep Learning Chapter 5)

- [Leçon officielle](https://www.3blue1brown.com/lessons/gpt/)
- Publiée le 2024-04-01.
- Périmètre consulté : adaptation textuelle de la leçon, notamment tokenisation, embeddings, contextualisation et structure globale. Les animations n'ont pas été inspectées image par image.

**Apports pédagogiques :**

- Faire comprendre le passage d'un texte à des tokens puis à des vecteurs.
- Introduire l'embedding comme une table de lookup dont les valeurs sont apprises.
- Visualiser la géométrie d'un espace d'embeddings et des directions apprises.
- Distinguer le vecteur initial d'un token et la représentation qui évolue dans les blocs pour intégrer du contexte.
- Relier l'intuition de contextualisation à des exemples concrets de polysémie.

**Limites :**

- L'auteur précise qu'il simplifie parfois les tokens en mots pour rendre les exemples lisibles.
- La leçon se concentre sur une architecture GPT-3 de 2024 et ses dimensions ; ces nombres ne sont pas des constantes.
- Certaines formulations peuvent donner à penser que l'embedding initial contient déjà la position ou le sens contextuel. Il faut distinguer lookup lexical, information positionnelle et transformations ultérieures.
- La leçon ne remplace pas une explication détaillée des algorithmes de tokenisation.

**Disposition :** référence forte pour l'intuition sur les embeddings et la contextualisation. LLM Lab est plus précis sur les frontières entre token, ID, lookup, position et état caché.

### 2.2 Jay Alammar et Maarten Grootendorst — How Transformer LLMs Work (DeepLearning.AI, 2025)

- [Cours officiel](https://www.deeplearning.ai/alpha/short-courses/how-transformer-llms-work)
- [Présentation par Jay Alammar](https://newsletter.languagemodels.co/p/how-transformer-llms-work-free-course)
- 13 leçons vidéo, environ 1 h 34, deux exemples de code.
- Périmètre consulté : page officielle, plan détaillé et description des auteurs. Les vidéos n'ont pas été visionnées dans cette passe ; aucune appréciation du rendu des animations ou du contenu précis de chaque séquence n'est revendiquée.

**Apports potentiels d'après le plan officiel :**

- progression depuis le bag-of-words et Word2Vec vers les embeddings contextualisés ;
- leçons distinctes sur les embeddings, la contextualisation par attention et les Transformers ;
- une leçon consacrée aux tokenizers ;
- une vue d'ensemble de l'architecture et du bloc ;
- une leçon d'auto-attention ;
- une partie sur les améliorations récentes : KV cache, multi-query attention, grouped-query attention et sparse attention.

**Intérêt :** cette ressource de 2025 est un candidat plus actuel que l'article historique de 2018 pour comparer la progression pédagogique des pages de base, car elle couvre explicitement tokenizers, embeddings et architectures modernes.

**Limites :** la source mélange cours conceptuel et deux exemples de code. Pour le présent audit, seuls les segments conceptuels sont pertinents ; les démonstrations de code ne sont pas utilisées pour juger la route Understand.

**Disposition :** candidat prioritaire pour une revue de source formelle, puis une comparaison des séquences d'explication avec les pages texte, embeddings, position et Transformer. Ne pas déclarer ses apports intégrés avant d'avoir examiné les leçons elles-mêmes.

**Suivi :** l'inspection des leçons conceptuelles et la comparaison avec la route sont suivies dans [l'issue #2377](https://github.com/JM-Brun/llm-lab/issues/2377).

### 2.3 Jay Alammar — The Illustrated Transformer (2018)

- [Article original](https://jalammar.github.io/illustrated-transformer/)
- Périmètre consulté : sections sur l'embedding, le traitement positionnel et le passage aux blocs du Transformer.

**Apports :**

- montrer la continuité visuelle entre vecteurs de contenu, vecteurs positionnels et séquence d'entrée ;
- expliquer pourquoi l'ordre doit être ajouté à une architecture qui traite une séquence de vecteurs ;
- passer d'un schéma de composants à une représentation des tenseurs.

**Limites :** l'article présente l'architecture encodeur-décodeur du Transformer original. Les dimensions et les choix d'architecture de 2017 ne doivent pas être considérés comme les paramètres d'un GPT moderne.

**Disposition :** référence visuelle historique et complémentaire. Le cours 2025 est un meilleur candidat pour une comparaison moderne de l'ensemble de la route.

### 2.4 Hugging Face — Tokenization pipeline et Tokenization algorithms

- [Pipeline de tokenisation](https://huggingface.co/docs/tokenizers/main/guides/pipeline)
- [Algorithmes de tokenisation](https://huggingface.co/docs/transformers/en/tokenizer_summary)
- Périmètre consulté : description des étapes d'encodage, des modèles BPE, WordPiece et Unigram et de l'association tokens/IDs.

**Apport :** rendre explicite le pipeline modulaire (normalisation, pré-tokenisation, modèle de segmentation, post-traitement et décodage) et expliquer pourquoi les règles diffèrent selon les tokenizers.

**Disposition :** référence technique pour les approfondissements. La route principale LLM Lab choisit volontairement de comprendre le contrat texte → tokens → IDs sans devoir apprendre les algorithmes de segmentation ; cette séparation est pertinente.

## 3. Comparaison page par page

### 3.1 Panorama — donner une première représentation mentale

**État constaté :** la page suit deux tours de prédiction, introduit contexte et paramètres, distingue génération, scoring et apprentissage, puis donne une vue de la chaîne de calcul.

**Forces :**

- Elle commence par un problème de langage concret.
- Elle montre que le modèle produit une distribution et non directement une phrase.
- Elle présente la réinjection et le maintien des paramètres à l'inférence.
- Elle sépare explicitement les trois usages de la distribution prédictive.
- Elle annonce que le schéma de calcul n'est pas l'ordre de lecture du parcours.

**Point de vigilance :** la page couvre aussi le transfert, les sources externes et les systèmes conversationnels. Le noyau de la première lecture doit rester la prédiction du prochain token et la distinction des trois usages.

**Décision :** conserver son rôle de panorama et de preview. Ne pas en faire un cours détaillé sur chaque sous-composant ; les pages dédiées en sont propriétaires.

### 3.2 Représenter le langage — motiver le besoin de vecteurs

**État constaté :** la page explique pourquoi les IDs ne suffisent pas, pourquoi les réseaux utilisent des représentations numériques apprises, puis distingue ID, vecteur initial et état contextualisé. Elle donne aussi une carte des dimensions et dépendances de la chaîne.

**Forces :**

- Elle ne prétend pas qu'un ordinateur ne peut pas manipuler des symboles ; elle explique pourquoi un réseau neuronal apprend au moyen de paramètres numériques.
- L'exemple d'IDs arbitraires montre pourquoi leur valeur numérique ne doit pas être interprétée comme une distance sémantique.
- Elle introduit les vecteurs comme support de calcul et non comme définitions de dictionnaire.
- Elle prépare la distinction entre embedding et état contextualisé.

**Point de vigilance :** la page est une page-pont. Elle recoupe nécessairement le début de Text-data et d'Embedding-space. Sa valeur dépend du maintien de son rôle de motivation et de carte des dépendances, sans reproduire les explications détaillées des pages suivantes.

**Décision :** conserver la page-pont et sa portée. Vérifier que les détails de tokenisation restent dans Text-data et que le lookup détaillé reste dans Embedding-space.

### 3.3 Texte aux tokens — comprendre l'interface symbolique

**État constaté :** la page définit token et ID, montre un exemple GPT-2 vérifiable, distingue les fragments de mots, les espaces et les octets UTF-8, compare deux tokenizers sur le même texte et explique le contrat tokenizer–poids.

**Forces :**

- Elle rend concret le fait qu'un token n'est pas nécessairement un mot.
- Les exemples exacts GPT-2 montrent l'effet de la ponctuation, des espaces et des octets Unicode.
- Elle distingue l'ID comme adresse et le vecteur comme valeur lue.
- Elle montre pourquoi les IDs d'un tokenizer ne sont pas interchangeables avec ceux d'un autre.
- Elle distingue l'encodage d'un prompt de la préparation d'un tokenizer/corpus.

**Comparaison :** Hugging Face détaille davantage les étapes internes de la tokenisation, mais cela correspond à un approfondissement et non au besoin minimal de la route principale. 3Blue1Brown et Jay Alammar apportent une intuition générale ; LLM Lab est plus précis sur le contrat entre tokenizer et checkpoint.

**Décision :** conserver la page et sa précision. Aucun algorithme BPE/WordPiece/Unigramme ne doit être déplacé dans le noyau Understand. Les exemples GPT-2 doivent rester explicitement liés au tokenizer et à la version indiqués.

### 3.4 Embeddings — suivre le lookup d'une séquence

**État constaté :** la page suit une séquence d'IDs, montre les lignes sélectionnées dans l'ordre, distingue position dans la séquence, ID, ligne et vecteur, puis formalise la matrice $E\in\mathbb{R}^{V\times d}$.

**Forces :**

- Elle fait comprendre que l'ID sélectionne une ligne et n'est pas une coordonnée.
- Elle préserve l'ordre et les répétitions de la séquence.
- L'exemple montre que deux occurrences du même ID lisent le même vecteur à table fixée.
- Elle distingue lookup initial, position et contextualisation.
- Elle relie la dimension vocabulaire $V$ à la dimension vectorielle $d$.

**Comparaison :** 3Blue1Brown apporte une intuition géométrique de l'espace des embeddings ; Jay Alammar fournit des représentations visuelles de l'interface embedding/Transformer. LLM Lab apporte une distinction plus nette entre adresse de ligne, vecteur et position de séquence.

**Décision :** conserver. Ne pas ajouter une analogie géométrique qui pourrait faire croire que l'ID est une coordonnée. La page remplit déjà sa responsabilité propre.

### 3.5 Encodage positionnel — expliquer l'ordre sans le confondre avec la causalité

**État constaté :** la page part de la permutation, distingue position absolue et relation relative, compare embeddings positionnels, RoPE et biais relatifs, puis construit un exemple sinusoïdal en dimension 4. Elle distingue explicitement information positionnelle et visibilité causale.

**Forces :**

- Elle explique pourquoi le contenu lexical seul ne suffit pas à encoder l'ordre.
- Elle utilise un exemple de procédure où l'ordre change le sens.
- Elle ne présente pas l'encodage sinusoïdal comme la seule méthode.
- Elle situe correctement RoPE sur les requêtes et clés et les biais relatifs dans les scores.
- Elle distingue le signal de position du masque causal.

**Comparaison :** Jay Alammar (2018) est utile pour visualiser l'ajout d'un vecteur positionnel ; 3Blue1Brown explique l'évolution des représentations dans les blocs. Les deux sont moins adaptés que LLM Lab pour comparer les familles modernes de mécanismes positionnels.

**Décision :** conserver le noyau et les distinctions. La construction sinusoïdale sert d'exemple concret, mais doit rester clairement identifiée comme une méthode parmi d'autres, ce que la page fait déjà.

### 3.6 Représentations contextualisées — passer du lookup à l'état caché

**État constaté :** la page compare deux emplois de « situation », suppose un ID commun et une position simplifiée identique, puis explique comment les blocs construisent des états différents à partir de contextes différents. Elle propose une expérience contrôlée passé/futur.

**Forces :**

- Elle répond directement à une question fréquente : pourquoi le même ID peut-il produire des états cachés différents ?
- Elle distingue le lookup de la contextualisation.
- Elle fixe les paramètres, l'ID et la position pour isoler l'effet du contexte.
- Elle explique la frontière causale : une modification du passé peut changer l'état courant ; une modification du futur ne le doit pas.
- Elle précise que contextualisation n'implique pas une géométrie sémantique simple ou garantie.

**Comparaison :** 3Blue1Brown décrit les vecteurs qui « absorbent » progressivement du contexte ; cette page donne une explication plus contrôlée et plus prudente. Jay Alammar apporte une vue visuelle de l'évolution des vecteurs à travers les blocs.

**Décision :** conserver. C'est une transition pédagogique essentielle entre représentations d'entrée et calcul du Transformer.

## 4. Synthèse transversale

| Priorité | Observation | Décision |
|---|---|---|
| P0 | Aucune incohérence mathématique majeure identifiée dans les pages françaises consultées de cette étape | Pas de correction immédiate requise |
| P1 | Les rôles de Language-representation, Text-data et Embedding-space sont proches mais distincts | Préserver la séparation motivation → interface texte/ID → lookup |
| P1 | La différence entre embedding initial et état contextualisé est un acquis structurant | Conserver le fil rouge dans les transitions vers Transformer et Q/K/V |
| P1 | Position et masque causal sont parfois confondus dans les introductions générales | Conserver leur distinction explicite dans Positional encoding et Causal masking |
| P2 | 3Blue1Brown donne une excellente intuition sur les embeddings et le contexte | Référence complémentaire, sans importer ses simplifications |
| P2 | Le cours Jay Alammar/Grootendorst 2025 couvre l'ensemble des notions d'entrée et de Transformer avec une structure actualisée | Revue de source formelle prioritaire, limitée aux leçons conceptuelles |
| P2 | Hugging Face détaille la segmentation et les étapes du tokenizer | Référence d'approfondissement, pas d'ajout au noyau Understand |

## 5. Modèle mental transversal à préserver

```text
Texte source
    ↓ tokenizer associé au checkpoint
Tokens
    ↓ vocabulaire
IDs entiers (adresses)
    ↓ lookup
Vecteurs d'embedding initiaux
    ↓ information positionnelle
États d'entrée du premier bloc
    ↓ attention + MLP + résidus + normalisation
États cachés contextualisés
```

Quatre objets doivent rester distincts :

1. **Token :** unité discrète produite par le tokenizer.
2. **ID :** adresse entière dans le vocabulaire.
3. **Embedding :** vecteur initial sélectionné par l'ID.
4. **État contextualisé :** vecteur transformé par le réseau, dépendant de la position et du contexte accessible.

L'information positionnelle et le masque causal sont complémentaires : l'une fournit un repère de position ou de distance, l'autre définit les positions accessibles à chaque requête.

## 6. Principes éditoriaux à généraliser

- Une page-pont motive et cartographie ; les pages canoniques détaillent chacune leur opération.
- Un identifiant ne doit jamais être présenté comme une grandeur mathématique ou une coordonnée sémantique.
- Les exemples exacts de tokenisation doivent préciser le tokenizer, la version, le texte exact et les conventions Unicode.
- Les dimensions $V$, $T$ et $d$ doivent être reliées aux objets qu'elles comptent, pas simplement listées.
- La même occurrence peut garder un lookup initial identique et obtenir un état contextualisé différent ; ce fil rouge doit rester stable.
- La position et la visibilité causale doivent être enseignées comme deux mécanismes distincts.
- Les ressources de segmentation détaillée restent dans les approfondissements si le parcours principal vise la compréhension du contrat texte → IDs.

## 7. Limites de preuve

- Les pages canoniques françaises ont été lues dans le dépôt ; le rendu web complet et les versions anglaises n'ont pas été audités dans cette passe.
- Le texte de 3Blue1Brown et les pages officielles DeepLearning.AI/Hugging Face ont été consultés selon les limites indiquées ; les vidéos et animations n'ont pas été inspectées image par image.
- Le cours Jay Alammar/Grootendorst 2025 a été évalué sur son plan officiel et sa description, pas sur les 13 vidéos.
- Aucun test avec des apprenants n'a été conduit.
- Build, exercices, implémentation et benchmarks sont hors périmètre.

## 8. Références et artefacts propriétaires

### Ressources externes

- [3Blue1Brown — Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt/)
- [Jay Alammar & Maarten Grootendorst — How Transformer LLMs Work](https://www.deeplearning.ai/alpha/short-courses/how-transformer-llms-work)
- [Jay Alammar — The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- [Hugging Face — Tokenization pipeline](https://huggingface.co/docs/tokenizers/main/guides/pipeline)
- [Hugging Face — Tokenization algorithms](https://huggingface.co/docs/transformers/en/tokenizer_summary)

### Sources et décisions LLM Lab

- [Learning path](../learning-path.md)
- [Guided route](../../data/guided-route.yml)
- [Audit de l'étape computation](understand-attention-pedagogical-synthesis-2026-12-16.md)
- [Audit de l'étape prédiction](understand-prediction-pedagogical-synthesis-2026-12-16.md)
- [Audit de l'inférence et de l'usage du contexte](understand-inference-context-pedagogical-synthesis-2026-12-16.md)
- [Audit du scoring et de l'apprentissage](understand-scoring-training-pedagogical-synthesis-2026-12-16.md)

**Conclusion :** la première moitié du parcours Understand est déjà construite autour de distinctions pédagogiques fortes : texte/token/ID, ID/embedding, lookup/position, représentation initiale/état contextualisé. Les ressources externes confirment la qualité de cette progression et n'imposent pas de réécriture immédiate. Le candidat externe nouveau le plus intéressant est le cours Jay Alammar/Grootendorst de 2025, qui doit être étudié plus précisément avant de décider s'il apporte un gain réel par rapport aux pages existantes.
