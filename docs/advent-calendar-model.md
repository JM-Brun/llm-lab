# Modélisation conceptuelle et éditoriale — Calendrier de l’Avent LLM Lab 2026

**Statut :** modèle de collection — version de cadrage  
**Périmètre :** les 24 portes de l’édition 2026, leurs histoires permanentes Deepen, leurs pages de pratique et leurs liens aux référentiels canoniques.

> Ce document est la modélisation commune de la collection. Il ne remplace ni le manifeste, ni les issues individuelles, ni les modèles de page. Il décrit le contrat partagé et fournit un index vérifiable des portes.

## 1. Content — modèle de contenu de la collection

### 1.1 Identité et promesse éditoriale

Le calendrier est une collection de **24 portes pédagogiques**, publiées en français et en anglais, pour la période du 1er au 24 décembre 2026. Chaque porte propose une question et une contribution identifiables, en s'appuyant sur une ou plusieurs ressources permanentes de LLM Lab.

Le calendrier n'impose pas 24 nouvelles pages ni 24 histoires autonomes. Une porte peut conduire à une leçon Deepen, à une histoire Deepen, ou articuler une leçon canonique et une histoire complémentaire lorsque leurs rôles sont réellement distincts.

La promesse est une lecture d’environ 15 minutes : partir d’une question précise, développer un raisonnement, suivre au moins un exemple travaillé, puis dégager une conséquence ou une nouvelle manière de penser. La durée habituelle acceptable est de 10 à 20 minutes ; tout écart doit être justifié par le contenu et non par un objectif artificiel de longueur.

Le calendrier n’est :
- ni un résumé du parcours principal Understand ;
- ni un parcours de prérequis supplémentaire ;
- ni une copie saisonnière des ressources Deepen ;
- ni un second registre de concepts ou de relations.

L’ordre numérique sert à la production et à la présentation saisonnière. Il ne définit aucune dépendance pédagogique entre les portes.

### 1.2 Unité éditoriale

Le contrat de base est :

`une porte → une question propre → une contribution pédagogique identifiable`

L'unité d'unicité est la question et l'apport de la porte, pas nécessairement le type de ressource, le nombre de pages ou l'URL. Une même ressource peut être mobilisée par plusieurs portes uniquement si chacune construit un angle et une contribution réellement distincts ; un simple lien ou changement de titre ne suffit pas.

#### Formes de contenu dans Deepen

**Deepen est une catégorie de ressources d'approfondissement, pas un synonyme d'histoire.** Elle peut contenir plusieurs formes :

- **Leçon spécifique** : étude structurée et ciblée d'un sujet, d'une méthode, d'une famille de modèles ou d'un mécanisme. Exemple : une leçon dédiée aux *Tabular Foundation Models* (TFM), à leurs architectures, à leurs mécanismes et à leurs usages.
- **Histoire** : récit pédagogique construit autour d'une question, d'une comparaison ou d'une idée transversale. Il développe un fil argumentatif et peut mobiliser plusieurs leçons, concepts et familles d'architectures. Exemple : comparer la manière dont différents modèles représentent l'ordre et la distance — Transformers (encodages positionnels, encodages relatifs, RoPE), autres familles d'architectures et Tabular Foundation Models.
- **Leçon et histoire complémentaires** : combinaison justifiée lorsque la leçon expose un sujet de façon structurée et que l'histoire apporte une synthèse, une comparaison ou une perspective distincte.

La distinction **Understand / Deepen** porte sur la fonction dans le parcours :
- **Understand** organise la progression principale et ses concepts nécessaires, dans un ordre pédagogique explicite.
- **Deepen** accueille des branches facultatives ou avancées : leçons ciblées et histoires transversales. Une ressource Deepen ne devient pas automatiquement un prérequis du parcours principal.

La distinction **leçon / histoire** porte sur la forme et l'intention éditoriale :
- une leçon explique un sujet, un concept, une méthode ou un mécanisme ;
- une histoire construit un raisonnement autour d'une question et peut croiser plusieurs sujets.

Une leçon peut donc appartenir à Understand ou à Deepen. Une histoire de calendrier est une forme de contenu Deepen, mais toutes les ressources Deepen ne sont pas des histoires de calendrier.

#### Destinations d'une porte du calendrier

Le manifeste distingue trois formes de destination :
1. `lesson_page` : leçon canonique existante, dans Understand ou Deepen ;
2. `story_page` : histoire Deepen autonome, lorsqu'un apport narratif distinct le justifie ;
3. `lesson_page` + `story_page` : leçon canonique et histoire complémentaire lorsque les deux ont des rôles distincts.

La destination effective peut donc être une leçon Deepen spécifique, une histoire Deepen, ou les deux. Une porte ne doit pas être forcée vers une histoire autonome si une leçon Deepen répond déjà à sa question avec une contribution suffisante. Inversement, une leçon Understand ne remplace pas une histoire Deepen si la porte promet un récit transversal ou une perspective qui n'existe pas dans cette leçon.

**Critère d'admission :** chaque porte doit expliciter sa question, son apport propre, le public visé et la raison du choix de destination. La création d'une page supplémentaire n'est justifiée que par un apport distinct ; la réutilisation n'est acceptable que si la porte conserve une contribution pédagogique identifiable. Practice reste complémentaire et ne remplace ni une leçon ni une histoire.

#### Contrat des modèles individuels Content / Meta

Chaque histoire possède une page de modélisation distincte, liée à son issue. Cette page comporte deux parties dont les informations doivent se correspondre :

- **Content** décrit ce que l’histoire enseigne réellement : question directrice, intention, progression argumentative, concepts canoniques mobilisés, relations utiles, résultats attendus, frontières éditoriales et sources.
- **Meta** identifie ce contenu et ses propriétaires : identifiant stable du modèle, édition et numéro de porte, issue, identifiants des pages FR/EN, destinations Practice, références au manifeste et au registre de concepts, modèles de sources associés, statut documentaire et tags internes. Lorsqu'une histoire décrit ou analyse une opération du modèle, Meta peut aussi contenir un crosswalk facultatif vers `data/computational-graph.yml` : `source` désigne ce registre et des listes nommées selon leur rôle (par exemple `primary_nodes`, `analyzed_nodes` ou `cost_context_nodes`) référencent ses identifiants de nœuds. Ces listes situent la page dans le calcul ; elles ne définissent ni nœuds ni relations et ne créent aucun prérequis pédagogique.

La partie Meta ne doit pas introduire de notion absente du Content ni réécrire les définitions canoniques. Réciproquement, le Content ne doit pas inventer des identifiants ou des statuts. Les champs descriptifs du jour restent dans le manifeste ; les concepts et relations restent dans le registre ; l’issue reste propriétaire du suivi et des décisions.

Chaque changement substantiel du Content doit déclencher une vérification de cohérence de la Meta et, si nécessaire, des références canoniques.

Chaque histoire doit :
1. poser une question directrice qui crée un véritable enjeu ;
2. introduire les notions au moment où le raisonnement en a besoin ;
3. développer un fil argumentatif cohérent, pas une succession de définitions ;
4. présenter un exemple travaillé qui fait progresser la compréhension ;
5. distinguer résultat mathématique, observation empirique, hypothèse explicative et limite ;
6. relier le sujet aux LLM uniquement lorsque cette connexion est scientifiquement justifiée ;
7. conclure en répondant à la question initiale ;
8. proposer, si pertinent, un renvoi discret vers une page Practice dédiée.

### 1.3 Frontières et redistribution

- **Understand** porte la progression principale et ses prérequis explicites.
- **Deepen** accueille des leçons spécifiques et des histoires transversales ou comparatives ; ces ressources sont des approfondissements facultatifs, sauf décision pédagogique explicite contraire.
- **Practice & Experiment** accueille les exercices, calculs à réaliser, comparaisons contrôlées et expériences reproductibles.
- Les pages Build sont des ressources canoniques liées lorsqu’elles sont pertinentes ; elles ne deviennent pas des prérequis implicites.
- Ne pas fragmenter artificiellement un sujet en pages ou cartes par paramètre. Une nouvelle ressource Deepen doit apporter un angle, une explication ou un raisonnement distinct.
- Les sources et leurs extractions restent dans leurs propriétaires canoniques ; la modélisation de page synthétise leur contribution sans recopier les extractions.

Chaque histoire possède quatre objets documentaires complémentaires, avec des responsabilités distinctes :
1. **Modèle de page** : question, intention, concepts, progression argumentative, résultat attendu et frontières (une page Content / Meta par histoire).
2. **Modèles des sources** : reconstruction de l’argument de chaque ressource, avec son niveau de complétude et ses limites d’inspection ; les extractions canoniques restent la source détaillée.
3. **Comparaison page–sources** : apports repris, apports complémentaires, divergences, éléments écartés et lacunes.
4. **Issue de suivi** : défauts observés, tâches ordonnées, décisions et preuves de validation propres à la page.

La modélisation de collection décrit le contrat commun et indexe ces objets ; elle ne recopie pas les modèles de page ni les checklists des issues individuelles.

La redistribution doit préserver les informations utiles, les citations, la provenance des figures, les ancres et les backlinks. Déplacer ne signifie pas supprimer.

### 1.4 Cycle de production et validation

La production suit l’ordre des portes, mais chaque porte doit être acceptée indépendamment avant de passer à la suivante.

Pour chaque histoire :
1. fixer la question, l’angle distinctif et les frontières avec les pages existantes ;
2. construire le dossier de sources et relier les affirmations centrales à leurs preuves ;
3. modéliser la page et ses notions avant ou pendant la rédaction ;
4. rédiger les versions FR et EN en maintenant la parité conceptuelle ;
5. vérifier les calculs, les hypothèses, les limites et les sources ;
6. vérifier les métadonnées et les liens vers les registres canoniques ;
7. rendre les deux langues et inspecter les pages sur ordinateur et mobile ;
8. vérifier accessibilité, navigation, figures, équations et liens ;
9. effectuer la lecture éditoriale du propriétaire et consigner les observations concrètes ;
10. consigner une décision explicite : accepté, à réviser ou différé.

Les validations techniques, scientifiques, visuelles, d’accessibilité et de compréhension apprenant sont des preuves distinctes. Un build vert ne vaut pas validation pédagogique.

#### Audits en cours de production : règle de proportionnalité

Le cycle ci-dessus n'impose pas de terminer un audit transversal avant de poursuivre les autres portes. Les contrôles scientifiques, documentaires, bilingues, visuels et techniques peuvent être réalisés au fil de l'eau, à partir d'un risque identifié ou d'un jalon naturel.

Un audit produit l'un de ces résultats : correction nécessaire pour la porte examinée ; amélioration locale facultative ; question transversale à suivre séparément ; ou absence de preuve suffisante pour conclure. Seul le premier cas suspend la clôture de la porte concernée. Les autres cas ne bloquent pas les portes indépendantes. Les résultats déjà établis sont réutilisés et les contrôles ne sont répétés qu'en cas de changement pertinent ou de défaut reproductible.

## 1.5 Index des 24 portes, pages et concepts

Les identifiants de pages ci-dessous proviennent du manifeste canonique `data/calendars/advent-2026.yml`. Les identifiants de concepts sont ceux de `data/concepts.yml` lorsqu’un lien de ressource explicite vers la page du jour a été trouvé. **Une cellule « à réconcilier » ne signifie pas qu’aucun concept n’existe** : cela signifie que le manifeste ne porte pas de crosswalk explicite et que le rapprochement doit être vérifié dans l’issue individuelle et le registre, sans inventer d’identifiants.

| Porte | Identifiant | Leçon canonique FR / EN (`lesson_page`) | Issue de page | Concepts explicitement reliés dans le registre |
|---:|---|---|---|---|
| 01 | `zipf-law` | `fr/advent-calendar-story-day-01` / `en/advent-calendar-story-day-01` | [#1653](https://github.com/JM-Brun/llm-lab/issues/1653) | `word-frequency-distribution`, `zipf-law`, `heaps-law`, `lexical-richness` |
| 02 | `information-and-surprisal` | `fr/surprisal-information-content` / `en/surprisal-information-content` | [#1666](https://github.com/JM-Brun/llm-lab/issues/1666) | `conditional-distribution`, `observed-target`, `sequence-likelihood`, `log-likelihood`, `negative-log-likelihood`, `teacher-forcing`, `surprisal`, `entropy` |
| 03 | `tokenizer-as-compression-engineer` | `fr/tokenizer-design-evaluation` / `en/tokenizer-design-evaluation` | [#1667](https://github.com/JM-Brun/llm-lab/issues/1667) | `tokenizer-evaluation`, `token-fertility`, `multilingual-tokenization` |
| 04 | `geometry-of-meaning` | `fr/linearite-embeddings` / `en/embedding-linearity` | [#1668](https://github.com/JM-Brun/llm-lab/issues/1668) | Aucun lien direct déclaré (le concept parent `embedding-space` n'est pas propagé) |
| 05 | `contextual-meaning` | `fr/contextualized-representations-advanced` / `en/contextualized-representations-advanced` | [#1669](https://github.com/JM-Brun/llm-lab/issues/1669) | `contextualized-representation` |
| 06 | `positional-encoding-as-signal` | `fr/advent-calendar-story-day-06` / `en/advent-calendar-story-day-06` | [#1671](https://github.com/JM-Brun/llm-lab/issues/1671) | Aucun lien direct déclaré (`positional-encoding` est seulement contextualisé / lié indirectement) |
| 07 | `attention-as-retrieval` | `fr/queries-keys-values` / `en/queries-keys-values` | [#1672](https://github.com/JM-Brun/llm-lab/issues/1672) | `query`, `key`, `value`, `self-attention` |
| 08 | `attention-score-scaling` | `fr/attention-score-scaling` / `en/attention-score-scaling` | [#1673](https://github.com/JM-Brun/llm-lab/issues/1673) | `dot-product` |
| 09 | `softmax-and-statistical-physics` | `fr/softmax-temperature-statistical-mechanics` / `en/softmax-temperature-statistical-mechanics` | [#1674](https://github.com/JM-Brun/llm-lab/issues/1674) | Aucun lien direct déclaré (porte candidate, page non créée) |
| 10 | `causal-information-barrier` | `fr/causal-information-flow` / `en/causal-information-flow` | [#1675](https://github.com/JM-Brun/llm-lab/issues/1675) | Aucun lien direct déclaré (porte candidate, page non créée) |
| 11 | `residual-stream` | `fr/residual-connections` / `en/residual-connections` | [#1676](https://github.com/JM-Brun/llm-lab/issues/1676) | Aucun lien direct déclaré (`gradient` et `training-loop` sont contextuels) |
| 12 | `normalization-and-conditioning` | `fr/normalization-and-conditioning` / `en/normalization-and-conditioning` | [#1677](https://github.com/JM-Brun/llm-lab/issues/1677) | Aucun lien direct déclaré (aucun concept associé ou contextuel dans le modèle) |
| 13 | `perplexity` | `fr/perplexity` / `en/perplexity` | [#1678](https://github.com/JM-Brun/llm-lab/issues/1678) | Aucun lien direct déclaré (page candidate non créée ; réutilisation de `likelihood` à arbitrer) |
| 14 | `temperature-and-sampling` | `fr/temperature-sampling` / `en/temperature-sampling` | [#1679](https://github.com/JM-Brun/llm-lab/issues/1679) | Aucun lien direct déclaré (page candidate non créée ; réutilisation de `decoding-strategies` à arbitrer) |
| 15 | `top-k-and-top-p` | `fr/top-k-top-p-truncation` / `en/top-k-top-p-truncation` | [#1680](https://github.com/JM-Brun/llm-lab/issues/1680) | Aucun lien direct déclaré (page candidate non créée ; réutilisation de `decoding-strategies` à arbitrer) |
| 16 | `local-choice-global-sequence` | `fr/greedy-and-beam-search` / `en/greedy-and-beam-search` | [#1681](https://github.com/JM-Brun/llm-lab/issues/1681) | Aucun lien direct déclaré (page candidate non créée ; réutilisation de `decoding-strategies` à arbitrer) |
| 17 | `cross-entropy-as-code-length` | `fr/cross-entropy` / `en/cross-entropy` | [#1682](https://github.com/JM-Brun/llm-lab/issues/1682) | `cross-entropy`, `negation`, `negative-log-likelihood`, `predictive-compression`, `entropy`, `kl-divergence` |
| 18 | `log-likelihood-and-sequence-products` | `fr/vraisemblance` / `en/likelihood` | [#1683](https://github.com/JM-Brun/llm-lab/issues/1683) | `observed-target`, `sequence-likelihood`, `log-likelihood`, `logarithm`, `surprisal` |
| 19 | `backpropagation-chain-rule` | `fr/gradients` / `en/gradients` | [#1684](https://github.com/JM-Brun/llm-lab/issues/1684) | `gradient`, `optimizer`, `parameter-update` |
| 20 | `learning-rate-and-optimization` | `fr/training-loop` / `en/training-loop` | [#1685](https://github.com/JM-Brun/llm-lab/issues/1685) | `optimizer`, `parameter-update`, `training-loop`, `overfitting`, `held-out-evaluation` |
| 21 | `double-descent` | `fr/double-descent` / `en/double-descent` | [#1686](https://github.com/JM-Brun/llm-lab/issues/1686) | Aucun lien direct déclaré (modèle : `associated_concepts` vide) |
| 22 | `scaling-laws` | `fr/scaling-laws` / `en/scaling-laws` | [#1687](https://github.com/JM-Brun/llm-lab/issues/1687) | `scaling-laws` |
| 23 | `retrieval-augmented-generation` | `fr/rag-memory-boundaries` / `en/rag-memory-boundaries` | [#1688](https://github.com/JM-Brun/llm-lab/issues/1688) | `document-retrieval`, `retrieval-augmented-generation`, `persistent-memory`, `context-injection` |
| 24 | `quantization` | `fr/quantization` / `en/quantization` | [#1689](https://github.com/JM-Brun/llm-lab/issues/1689) | Aucun lien direct déclaré (concept associé dans le modèle ; ressource différée jusqu'à publication) |

**Lecture de cet index :** la colonne des pages liste les références canoniques `lesson_page`, pas nécessairement la destination effective de la porte. Les éventuels `story_page` sont déclarés séparément dans le manifeste. La destination effective doit respecter l’invariant de la section 1.2 : `story_page` Deepen s’il existe, sinon `lesson_page` elle-même doit être Deepen. Les références de pages et d’issues sont reprises du manifeste. Les concepts listés sont uniquement ceux dont les ressources référencent explicitement les pages correspondantes dans le registre au moment de cette révision. Le crosswalk complet est une tâche de #1513 : il faut examiner les concepts réellement mobilisés par chaque histoire, pas simplement recopier tous les concepts associés à une page plus large ou créer un concept par mot-clé.

**Correction du crosswalk — portes 01, 02, 07, 18 et 20 (2026-12-09) :** les lignes ci-dessus recensent les concepts dont les champs `resources` référencent explicitement les pages indiquées. La note antérieure sur la porte 02, qui affirmait que cinq concepts n'étaient pas associés à ces pages, était erronée : ces ressources existent bien dans `data/concepts.yml`. Cette liste décrit les liens explicites concept–page ; elle ne prétend pas que chaque concept lié est central dans l'histoire. Pour le rôle pédagogique dans une histoire, se reporter au modèle individuel (`associated_concepts` / `contextual_concepts`) et à l'issue propriétaire.

**Note de lecture — relations indirectes entre pages (2026-12-09) :** le crosswalk du tableau est strictement fondé sur les ressources directes du registre. Il ne propage pas automatiquement les concepts d'une page parente vers ses approfondissements. Ainsi, `linearite-embeddings` (porte 04) est enfant de `embedding-space`, et `attention-score-scaling` (porte 08) est enfant de `scaled-dot-product-attention` ; les concepts référencés par les pages parentes ne deviennent pas pour autant des liens directs vers les pages enfants. À l'inverse, la page de la porte 06 est indépendante dans la hiérarchie et possède seulement un renvoi `related` vers `positional-encoding`. Une relation `related` n'est pas une relation parent–enfant et ne suffit pas à définir le concept central de l'histoire. Pour les portes 21 et 22, les modèles individuels laissent `associated_concepts` vide ; les topics `double-descent` et `compute-optimal-scaling` ne sont pas des identifiants de concept du registre et ne doivent pas y être créés automatiquement. Pour la porte 24, le concept canonique `quantization` existe et est associé dans le modèle, mais la page QMD reste `planned` et n'est pas encore une ressource du concept ; ne pas ajouter ce lien avant la décision de publication. Ces distinctions doivent rester visibles lors de la réconciliation des cellules « à réconcilier ».

**Réconciliation explicite du crosswalk — 2026-12-15 :** les cellules précédemment notées « à réconcilier » ont été vérifiées contre `data/concepts.yml` et les modèles individuels. Elles sont remplacées par un lien direct existant ou par une absence de lien direct explicitement qualifiée ; les concepts contextuels, les relations parent/enfant et les simples renvois `related` ne sont pas propagés. Pour J24, `quantization` est bien le concept associé dans le modèle, mais la page planifiée n'est pas encore une ressource du registre : le lien direct reste différé jusqu'à la décision d'admission/publication. Cette table décrit uniquement les ressources directes du registre, pas l'ensemble des notions abordées dans les récits.


### 1.6 Modèle de relations entre les objets

- Le calendrier **présente** une histoire ; il ne crée pas une relation de prérequis.
- Une histoire **est publiée comme** une page Deepen permanente, réutilisée ou créée selon le manifeste.
- Une histoire **référence** des concepts canoniques et des ressources existantes ; elle ne redéfinit pas ces concepts.
- Une histoire **peut renvoyer vers** une page Practice ; cette page porte les exercices et les expériences.
- Une issue de jour **suit** les modifications et validations propres à cette histoire.
- L’issue commune #1513 **coordonne** la cohérence de collection, le crosswalk global et le gate de publication.
- #1664 **coordonne** le bar éditorial partagé des cinq premières histoires ; elle ne remplace pas leurs issues individuelles.

Ces relations sont des relations de gestion et de représentation éditoriale. Elles ne doivent pas être ajoutées comme relations sémantiques au graphe `data/concepts.yml` sans justification conceptuelle.

### 1.7 Sémantique des statuts

Les statuts présents à plusieurs niveaux ne sont pas interchangeables :

- `keywords: status:published` dans le front matter d’une page Quarto décrit sa disponibilité/publication sur le site.
- `page_status` dans `data/calendars/advent-2026.yml` décrit l’état de réalisation de la destination canonique `lesson_page` au regard du calendrier (`reuse-audit`, `create`, `in-progress`, `published`). Il ne remplace ni le statut de publication Quarto d’un éventuel `story_page`, ni l’état de validation éditoriale suivi dans l’issue. Une page peut donc être accessible sur le site alors que sa porte reste en cours de vérification ou d’acceptation éditoriale.
- `model.status` dans un modèle individuel décrit l’état de ce document de modélisation, pas celui de la page publiée ni celui de la porte.

Pour le jour 2, `status:published` dans les pages FR/EN, `page_status: in-progress` dans le manifeste et `model.status: in-progress` dans le modèle individuel décrivent ainsi trois objets différents. Ils ne constituent pas une contradiction. La validation scientifique, visuelle, d’accessibilité et apprenante reste suivie dans l’issue propriétaire.

## 2. Meta — métadonnées de la modélisation commune

Les métadonnées ci-dessous décrivent ce document et ses liens canoniques. Les données de chaque porte (titres, pages, statut, issue, destinations) restent détenues par le manifeste ; le tableau ci-dessus est une vue de lecture et doit être réconcilié lors des changements du manifeste.

```yaml
model:
  id: advent-calendar-2026
  kind: collection-model
  version: 1
  language: fr
  status: in-progress
  scope:
    first_day: 1
    last_day: 24
    year: 2026
  canonical_sources:
    manifest: data/calendars/advent-2026.yml
    editorial_specification: docs/advent-calendar-editorial-redesign.md
    operational_handoff: docs/advent-calendar-next-steps.md
    canonical_concepts: data/concepts.yml
  ownership:
    collection_issue: 1513
    shared_quality_issue: 1664
    page_issues: "issues 1653, 1666–1669, 1671–1689"
  relationships:
    - owns_collection_coherence
    - indexes_page_models
    - references_canonical_concepts
    - consumes_page_level_validation
  tags:
    - type:collection-model
    - topic:advent-calendar
    - edition:2026
    - language:fr
    - status:in-progress
```

### 2.1 État des modélisations individuelles

État vérifié sur `main` le 13 décembre 2026. La présence d'un modèle individuel ne vaut ni validation de la leçon associée ni approbation éditoriale de son propriétaire.

| Porte(s) | Modèle individuel ou décision de réutilisation | État et réserve |
|---|---|---|
| 01–03 | `day-01-model.md` à `day-03-model.md` dans `docs/advent-calendar-pilots/` ; modèles extraits du dossier historique consolidé. | Présents ; conserver séparément la traçabilité des sources et les comparaisons page–sources. |
| 04 | `day-04-model.md`. | Présent ; les concepts associés restent à réconcilier avec le registre, sans créer d'identifiant pour remplir le crosswalk. |
| 05 | Réutilisation de `contextualized-representations-advanced` FR/EN ; les deux pages contiennent déjà le contraste contrôlé `bank`, à position fixe, avec continuation future masquée. Aucun modèle individuel distinct n'est nécessaire pour l'audit actuel. | Seule la décision explicite du propriétaire sur la réutilisation autonome et le périmètre reste ouverte dans #1669 ; ne pas créer de doublon. |
| 06 | `day-06-model.md`, intégré par [PR #2165](https://github.com/JM-Brun/llm-lab/pull/2165). | Présent sur `main`. |
| 07 | Réutilisation de `queries-keys-values` recommandée ; destination actuelle du manifeste dans Understand. | Exception à arbitrer par rapport au contrat de collection qui oriente normalement vers une histoire Deepen ; ne pas modifier le manifeste sans décision propriétaire. |
| 08 | `day-08-model.md`, proposé dans [PR #2246](https://github.com/JM-Brun/llm-lab/pull/2246), pour la page Deepen `attention-score-scaling` FR/EN. | Modèle Content / Meta préparé à partir des sources existantes ; page publiée mais `page_status: reuse-audit`. L'acceptation explicite de la réutilisation reste à décider ; la PR documentaire ne change aucun statut. |
| 09 | Réutilisation de `decoding-strategies` sauf si l'objectif distinct exige la reconstruction explicite de Gibbs/Boltzmann, de la fonction de partition et de l'identité entropie-énergie libre. | Arbitrage de périmètre propriétaire requis avant de créer une page ou un modèle séparé. |
| 10 | Réutilisation de `causal-masking` ; l'expérience de dépendance par retrait d'une entrée de masque relève plutôt de Practice. | Pas de modèle Deepen autonome recommandé en l'état. |
| 11–12 | `day-11-model.md` et `day-12-model.md`, intégrés par [PR #2168](https://github.com/JM-Brun/llm-lab/pull/2168) ; quatre brouillons Deepen FR/EN intégrés par [PR #2207](https://github.com/JM-Brun/llm-lab/pull/2207). | Création autorisée et intégrée à `main`. Audit visuel de PR #2207 : les captures ont révélé des formules absentes malgré le succès des contrôles automatiques ; la correction des délimiteurs Quarto et de la lisibilité mobile est suivie dans [PR #2208](https://github.com/JM-Brun/llm-lab/pull/2208). Les pages restent hors `project.render` et de la navigation publique jusqu'à validation du nouveau rendu et acceptation éditoriale. |
| 13–16 | Réutilisation de `likelihood` / `vraisemblance` et `decoding-strategies` recommandée selon les sujets. | Audits des pages FR/EN effectués ; arbitrage propriétaire encore nécessaire avant de déclarer définitivement la réutilisation ou de créer un récit empirique distinct. |
| 17 | Réutilisation de la leçon canonique `cross-entropy` pour l'entropie croisée, le codage, KL et le regret. | Décision de réutilisation documentée dans #1682 ; leçon et exercice Practice déjà présents ; ne pas créer de doublon. |
| 18 | Réutilisation de `vraisemblance/likelihood` comme référence Understand ; candidate à une histoire Deepen distincte sur la stabilité numérique en précision finie et le calcul log-softmax. | Proposition de périmètre documentée dans #1683 ; aucune page ni modèle créé ; arbitrage propriétaire requis avant toute création. |
| 19–20 | `day-19-model.md` et `day-20-model.md`, intégrés par [PR #2166](https://github.com/JM-Brun/llm-lab/pull/2166). | Modèles présents ; récits FR/EN déjà publiés. |
| 21–22 | `day-21-model.md` et `day-22-model.md`, intégrés par [PR #2167](https://github.com/JM-Brun/llm-lab/pull/2167). | Modèles présents ; récits FR/EN déjà publiés. |
| 23 | Réutilisation de `rag-memory-boundaries` recommandée. | L'audit ne justifie pas de récit ou de modèle Deepen supplémentaire. |
| 24 | `day-24-model.md`, intégré par [PR #2167](https://github.com/JM-Brun/llm-lab/pull/2167). | Modèle présent ; pages FR/EN toujours planifiées et hors du rendu publié. Leur création reste une décision distincte. |

Les modèles 06, 11–12, 19–22 et 24 suivent le contrat **Content / Meta** et renvoient à leur issue propriétaire. Les portes sans modèle dédié ne doivent pas en recevoir un automatiquement : une décision explicite de réutilisation ou un apport conceptuel distinct est nécessaire.

## 3. Contrôles de cohérence à maintenir

1. Les 24 numéros, identifiants, issues et pages FR/EN de cet index doivent correspondre au manifeste.
2. Chaque porte doit avoir une issue de page dédiée ; toute exception doit être explicitement justifiée.
3. Chaque porte doit avoir un modèle conceptuel individuel ou une décision explicite de réutilisation d’un modèle existant.
4. Les concepts doivent être des identifiants existants de `data/concepts.yml`. Une absence de lien n’autorise pas à inventer un concept ni à supposer qu’il n’existe pas.
5. Les domaines, tags, importance et relations restent dans leurs registres canoniques.
6. La collection ne doit pas introduire de chaîne de prérequis entre les portes.
7. Le statut de publication du manifeste ne vaut pas acceptation scientifique ou pédagogique.
8. Le contenu lecteur et les métadonnées internes ne doivent pas être mélangés dans les pages publiées.

## 4. Travail restant

- Compléter et maintenir dans #1513 le crosswalk des 24 portes vers les concepts canoniques, les pages FR/EN et les décisions de réutilisation ; ne pas recopier les checklists des issues propriétaires.
- Vérifier l'arbitrage de la porte 05 et l'éventuelle localisation alternative de son modèle avant toute création.
- Faire trancher l'exception de destination de la porte 07, ainsi que les décisions de réutilisation encore ouvertes pour 08–09 et 13–16.
- Conserver les décisions de réutilisation déjà documentées pour 10, 17 et 23 ; pour 18, arbitrer séparément la proposition de récit Deepen sur la stabilité numérique documentée dans #1683.
- Maintenir les modèles 06, 11–12, 19–22 et 24 synchronisés avec leurs issues propriétaires. Une fusion documentaire n'est pas une validation éditoriale des récits ou des pages planifiées.
- Préserver les modèles individuels 02–03 et leur filiation avec les reconstructions de sources et comparaisons page–sources du dossier historique consolidé.
- Terminer les contrôles de rendu et d'accessibilité qui relèvent des portes concernées ; la revue manuelle par le propriétaire et les tests de compréhension ne doivent jamais être déclarés accomplis sur la seule base de CI ou d'Axe.
- Ne modifier les statuts du manifeste, `project.render`, les pages publiées ou la navigation qu'à la suite des décisions éditoriales et validations propres à ces objets.
