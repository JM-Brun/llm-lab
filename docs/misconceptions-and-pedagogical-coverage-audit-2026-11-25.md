# Audit des idées reçues sur les LLMs et plan de couverture pédagogique

**Dernière revue :** 2026-12-03  
**Statut :** le pilote P0 (six entrées bilingues, registre, validateur et intégration CI) est fusionné dans la PR #2008 ; CI, rendu Quarto et audit navigateur ciblé ont réussi. Trois expériences bornées ont ensuite été exécutées (EXP-01, EXP-04, EXP-05 ; PRs #2012, #2017, #2021) et l'index d'expériences a été actualisé par #2031. Le travail substantiel restant est l'audit P1 des neuf familles, suivi dans #1633. L'accessibilité manuelle et l'éventuel pilote apprenant restent séparés dans #1901 et #447.  
**Périmètre :** idées reçues techniques, conceptuelles et sociotechniques sur les LLMs et les systèmes qui les utilisent.

## 1. Objectif et décision éditoriale

LLM Lab doit apprendre non seulement à décrire les composants d'un LLM, mais aussi à raisonner correctement sur son fonctionnement, ses capacités, ses limites et son déploiement.

Pour chaque affirmation trompeuse, le projet doit isoler le noyau de vérité, identifier la distinction confondue, expliquer le mécanisme correct et vérifier que l'apprenant sait le reconstruire et le mettre à l'épreuve.

**Une page qui mentionne une correction ne prouve pas que l'idée reçue est pédagogiquement traitée.** La couverture doit être démontrée par des explications, des exercices ou des expériences, et non déduite d'un titre ou d'un mot-clé.

Le résultat attendu n'est pas une nouvelle collection de pages autonomes. C'est une couche éditoriale et de traçabilité reliée aux registres existants. Les pages principales enseignent ; les pages dédiées de « S'exercer et expérimenter » accueillent les exercices qui croissent dans le temps ; un index transversal oriente sans recopier les cours.

## 2. Cadre conceptuel et sources

### 2.1 Colonne vertébrale computationnelle

La [colonne vertébrale computationnelle canonique](canonical-computational-spine.md) décrit un mécanisme prédictif partagé :

$$
z_t = f_\theta(x_{<t}), \qquad
p_\theta(\cdot \mid x_{<t}) = \operatorname{softmax}(z_t).
$$

Cette distribution conditionnelle alimente plusieurs usages distincts :

- **Génération :** décodage, sélection/échantillonnage, ajout du token au contexte ; paramètres fixes.
- **Scoring :** probabilité attribuée à une cible observée.
- **Évaluation :** scoring sur des exemples tenus à l'écart, sans mise à jour.
- **Apprentissage :** agrégation des pénalités, différentiation et mise à jour des paramètres.

Ce cadre prévient les confusions génération/scoring, inférence/apprentissage, distribution/échantillon et contexte observé/token généré. Il impose aussi de distinguer texte/tokenisation, IDs/embeddings initiaux, calculs internes des blocs Transformer, états contextualisés, logits et distribution. Q/K/V sont calculés dans chaque bloc à partir de ses états d'entrée, et non après les représentations contextualisées finales.

### 2.2 Source de recherche structurante

Zhicheng Lin, *Six misconceptions about large language models: A minimal model and diagnostic taxonomy*, PNAS Nexus, 8 juillet 2026 :
- [Article éditeur](https://academic.oup.com/pnasnexus/article/5/7/pgag236/8728241)
- [Texte intégral PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13378163/)
- [DOI](https://doi.org/10.1093/pnasnexus/pgag236)

L'article propose quatre distinctions : objectif de pré-entraînement / système déployé ; distribution apprise / échantillon généré ; mémoire paramétrique / contextuelle / externe ; compétence / agentivité. Il analyse six idées reçues : « simple prédicteur/perroquet » ; « moyenne d'Internet » ; régurgitation des données ; mémoire totale ou nulle ; fine-tuning/RLHF comme filtre superficiel ; compréhension humaine ou absence totale de compréhension.

Cette taxonomie constitue une source de diagnostic, pas une taxonomie exhaustive ni un consensus universel. Elle est complétée ci-dessous par les erreurs techniques liées aux tokens, représentations, attention, probabilités, optimisation, évaluation et systèmes. Chaque slogan peut contenir un noyau de vérité ; l'erreur vient de sa généralisation abusive.

## 3. Taxonomie initiale des idées reçues

Les IDs ci-dessous sont des identifiants de travail pour l'audit, pas encore les IDs persistants du futur registre. Les formulations sont des affirmations à diagnostiquer, non des citations attribuées à une population mesurée.

### A. Nature du modèle et niveau de description

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| A01 | « Un LLM n'est qu'un autocomplete. » | L'objectif de prédiction ne décrit pas à lui seul représentations, compétences mesurées et système déployé. |
| A02 | « Il prédit le prochain mot. » | Il prédit un token ; un token n'est pas nécessairement un mot. |
| A03 | « La prédiction du prochain token explique tout son comportement. » | Distinguer objectif, paramètres, contexte, décodage, post-entraînement et orchestration. |
| A04 | « Tous les LLM sont des GPT/Transformers causaux. » | Architectures, objectifs, modalités et masques diffèrent. |
| A05 | « Le modèle et l'assistant sont la même chose. » | Le produit peut ajouter instructions, templates, filtres, outils, récupération, mémoire et orchestration. |
| A06 | « Le modèle génère toute sa réponse en une opération. » | La génération autorégressive produit une suite de tokens conditionnels. |

### B. Texte, tokenisation et représentations

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| B01 | « Un token est un mot. » | Les unités dépendent du tokenizer : mots, sous-mots, octets ou autres segments. |
| B02 | « Le tokenizer comprend la morphologie. » | Segmentation et encodage ne garantissent pas une analyse linguistique. |
| B03 | « Les IDs ont une distance sémantique. » | Les IDs sont des indices catégoriels ; leur ordre numérique ne définit pas une proximité. |
| B04 | « Deux IDs proches ont des embeddings proches. » | La proximité dépend des vecteurs appris, pas des indices. |
| B05 | « Un embedding est une définition du mot. » | C'est un vecteur appris, pas une définition lexicale. |
| B06 | « Un token a toujours une seule représentation. » | Le lookup initial est lié à l'ID ; les états ultérieurs dépendent de position, contexte et couches. |
| B07 | « L'embedding initial est déjà contextualisé. » | Distinguer lookup, information positionnelle et états contextualisés. |
| B08 | « Chaque dimension correspond à un concept humain. » | Les coordonnées sont distribuées ; leur interprétation individuelle n'est généralement pas directe. |
| B09 | « Les embeddings sont universels et comparables entre modèles. » | Espaces, dimensions, tokenizer et paramètres diffèrent ; toute comparaison exige un protocole. |

### C. Transformer et attention

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| C01 | « L'attention est une mémoire qui stocke les mots importants. » | Elle calcule des interactions dépendantes du contexte et agrège des valeurs. |
| C02 | « Q, K et V sont trois types de tokens. » | Ce sont des projections apprises des états d'entrée d'un bloc. |
| C03 | « Q cherche, K contient le sens et V mesure l'importance. » | Q/K déterminent les scores de compatibilité ; V porte le contenu agrégé. |
| C04 | « Q/K/V arrivent après les représentations contextualisées finales. » | Ils sont calculés dans chaque bloc et contribuent à produire les états suivants. |
| C05 | « Tous les tokens peuvent toujours se regarder. » | Les masques et l'architecture déterminent les positions accessibles. |
| C06 | « Le masque causal empêche toute fuite future. » | Il contraint l'accès aux positions futures dans l'attention concernée ; il ne remplace pas l'hygiène des données et protocoles. |
| C07 | « Un poids d'attention élevé explique causalement une sortie. » | Les poids sont un élément du calcul, pas une explication causale complète. |
| C08 | « Chaque tête a une fonction sémantique humaine distincte. » | Les têtes sont des sous-calculs appris ; leur interprétation exige des expériences. |
| C09 | « Le MLP est accessoire à l'attention. » | Le sous-réseau feed-forward applique des transformations non linéaires essentielles. |
| C10 | « Tous les Transformers ont le même ordre résiduel/normalisation. » | Pre-LN, Post-LN et autres variantes existent. |

### D. Probabilités, génération et décodage

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| D01 | « La probabilité du token mesure la probabilité que l'affirmation soit vraie. » | Probabilité conditionnelle sur des tokens, pas probabilité de vérité factuelle. |
| D02 | « Le modèle choisit toujours le token le plus probable. » | C'est le décodage glouton ; sampling et autres politiques existent. |
| D03 | « Le token localement le plus probable donne la meilleure séquence. » | Une décision locale ne garantit pas un optimum global. |
| D04 | « La température modifie les paramètres ou connaissances. » | Elle transforme la distribution utilisée pour sélectionner les tokens ; elle ne met pas à jour les poids. |
| D05 | « Une température élevée rend le modèle plus intelligent/créatif. » | Elle modifie concentration et diversité des échantillons, pas les capacités acquises. |
| D06 | « Top-k et top-p sont équivalents. » | Top-k conserve un nombre fixe de candidats ; top-p un ensemble défini par masse cumulée. |
| D07 | « Une génération déterministe n'utilise pas de distribution. » | Une distribution peut être calculée puis exploitée par une règle déterministe. |
| D08 | « Prefill et decode sont deux modèles distincts. » | Ce sont des phases d'exécution d'une même inférence. |
| D09 | « Le KV cache ajoute des connaissances. » | Il réutilise des états K/V déjà calculés pour éviter du travail redondant. |
| D10 | « Le modèle sait toujours quand arrêter. » | L'arrêt dépend de tokens de fin, limites, orchestration et paramètres. |

### E. Entraînement, objectifs et optimisation

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| E01 | « Le modèle apprend de chaque conversation par défaut. » | L'inférence standard ne met pas à jour les paramètres ; le produit peut conserver données ou mémoire externe. |
| E02 | « Générer et apprendre sont la même opération. » | Le forward produit des prédictions dans les deux cas ; l'apprentissage ajoute cible, loss, rétropropagation et mise à jour. |
| E03 | « Teacher forcing consiste à donner la bonne réponse au modèle. » | Les tokens précédents observés conditionnent les prédictions ; les cibles suivantes servent à calculer la loss. |
| E04 | « La loss est la probabilité que le modèle ait raison. » | Objectif numérique calculé depuis prédictions et cibles, avec masque et réduction. |
| E05 | « Une loss faible garantit intelligence ou vérité. » | Elle mesure l'ajustement à un objectif et une distribution, pas toutes les compétences ni la factualité. |
| E06 | « La perplexité est un score universel d'intelligence. » | Elle dépend du corpus, tokenizer et calcul ; elle ne résume pas toutes les tâches. |
| E07 | « Le gradient indique directement la meilleure réponse. » | Il décrit la dérivée locale de l'objectif par rapport aux paramètres. |
| E08 | « Gradient et optimiseur sont la même chose. » | Le gradient fournit une information différentielle ; l'optimiseur définit la mise à jour. |
| E09 | « L'évaluation met à jour le modèle comme l'entraînement. » | L'évaluation mesure sans mise à jour, sur des données et un protocole définis. |
| E10 | « Le fine-tuning ajoute simplement des faits. » | Il modifie les paramètres et peut changer plusieurs comportements et compromis. |
| E11 | « RLHF apprend la vérité. » | Le signal de préférence/récompense est un substitut appris, dépendant des objectifs et données. |
| E12 | « Le post-entraînement est un filtre externe amovible. » | SFT et méthodes de préférence peuvent modifier les poids ; filtres externes et adaptation sont distincts. |

### F. Contexte, mémoire et récupération

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| F01 | « Le modèle se souvient de toutes les conversations. » | Distinguer mémoire paramétrique, contexte actif et stockage externe du produit. |
| F02 | « Le modèle ne possède aucune mémoire. » | Les poids encodent des régularités ; le contexte sert de mémoire de travail ; un système peut ajouter un stockage externe. |
| F03 | « Une grande fenêtre garantit la compréhension de tout son contenu. » | Capacité, récupération et exploitation effective sont distinctes. |
| F04 | « L'in-context learning est du fine-tuning. » | Le comportement peut s'adapter au contexte sans mise à jour des paramètres. |
| F05 | « Le RAG apprend les documents au modèle. » | Il récupère et transmet des informations au contexte ; cela ne modifie pas automatiquement les paramètres. |
| F06 | « Une information dans une base vectorielle est connue du modèle. » | Elle doit être retrouvée, sélectionnée, transmise puis exploitée. |
| F07 | « Un document dans le prompt sera correctement utilisé. » | Sa présence ne garantit ni interprétation ni fidélité. |
| F08 | « Le KV cache est une mémoire persistante de conversation. » | C'est un cache de calcul associé à l'exécution, pas une mémoire applicative durable. |
| F09 | « Toute information hors contexte est définitivement oubliée. » | Elle peut exister dans les paramètres ou un système externe ; elle n'influence pas directement l'appel sans transmission/récupération. |

### G. Hallucinations, factualité et fiabilité

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| G01 | « Le modèle sait toujours quand il ne sait pas. » | L'incertitude exprimée et la confiance peuvent être mal calibrées. |
| G02 | « Une réponse fluide et assurée est probablement vraie. » | La qualité rhétorique n'est pas une preuve factuelle. |
| G03 | « Une hallucination est une erreur aléatoire. » | Les erreurs peuvent être systématiques et liées aux données, contexte, objectif ou système. |
| G04 | « Un bon entraînement élimine les hallucinations. » | L'objectif prédictif ne garantit pas la vérité des affirmations. |
| G05 | « Donner des sources élimine les hallucinations. » | Sources erronées, récupération, transmission, interprétation et contradictions peuvent provoquer des échecs. |
| G06 | « Le RAG garantit la factualité. » | Chaque étape récupération-sélection-transmission-exploitation-vérification peut échouer. |
| G07 | « Une bonne perplexité garantit la factualité. » | Modélisation de tokens et véracité factuelle sont distinctes. |
| G08 | « Un benchmark élevé garantit la fiabilité en production. » | Distribution, population, workflow, outils et conditions peuvent différer. |
| G09 | « Le modèle peut vérifier seul toutes ses affirmations. » | L'auto-critique peut échouer ; les affirmations importantes exigent des preuves et vérifications. |
| G10 | « Une citation produite prouve que la source existe et soutient l'affirmation. » | Existence, identité et soutien effectif doivent être vérifiés. |

### H. Compétence, généralisation et anthropomorphisme

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| H01 | « Le modèle comprend exactement comme un humain. » | Une compétence fonctionnelle n'établit pas une compréhension expérientielle ou humaine. |
| H02 | « Le modèle ne comprend absolument rien puisqu'il prédit des tokens. » | L'objectif ne suffit pas à caractériser les compétences ; celles-ci doivent être testées. |
| H03 | « Le modèle raisonne nécessairement comme nous. » | Distinguer performance et mécanismes cognitifs humains. |
| H04 | « Le modèle possède des croyances et intentions stables parce qu'il parle à la première personne. » | Le style conversationnel ne démontre pas des états mentaux ou une agentivité. |
| H05 | « Toute réussite vient de la mémorisation. » | Évaluer la généralisation sur des cas nouveaux et contrôler la contamination. |
| H06 | « Toute capacité émergente apparaît brutalement à un seuil de taille. » | L'apparence dépend des métriques, seuils, tâches et protocoles. |
| H07 | « Plus le modèle est grand, meilleur il est partout. » | Les gains dépendent des données, objectifs, architecture, budget et domaine. |
| H08 | « Une conversation convaincante démontre conscience ou expérience subjective. » | Ces affirmations ne se déduisent pas de la seule fluidité ou performance. |

### I. Outils, multimodalité et déploiement

| ID | Affirmation trompeuse | Correction / distinction |
|---|---|---|
| I01 | « Le modèle effectue lui-même une recherche web ou une requête API. » | L'action peut être orchestrée par le système ; l'outil exécute puis son résultat est transmis. |
| I02 | « Les outils font partie des paramètres du modèle. » | Les outils sont généralement externes ; le modèle peut apprendre à les invoquer. |
| I03 | « Un LLM calcule exactement ou exécute du code par lui-même. » | Distinguer génération de code, exécution par outil et vérification. |
| I04 | « Tous les modèles multimodaux convertissent simplement les entrées en texte. » | Les modalités peuvent utiliser encodeurs, représentations et chemins spécifiques. |
| I05 | « Open weights signifie open source. » | La disponibilité des poids ne garantit ni code, données, recette, droits ou reproductibilité. |
| I06 | « Le comportement dépend uniquement du modèle. » | Prompt, template, décodage, mémoire, récupération, outils, filtres et orchestration comptent. |
| I07 | « Un agent est un LLM qui répond plus longtemps. » | Un système agentique ajoute boucle de contrôle, actions, observations, état et politiques d'arrêt. |
| I08 | « Un benchmark suffit à comparer tous les systèmes. » | Contrôler versions, prompts, outils, budgets, données, métriques et conditions. |

Cette liste est un inventaire de travail raisonné, non une mesure statistique de fréquence. La granularité sera consolidée lors de l'ingestion des sources et du pilote. Fusionner les doublons uniquement si mécanisme, correction et preuve pédagogique coïncident.

## 4. Audit initial de couverture

### Méthode et limite

Un examen ciblé du dépôt a consulté les pages françaises : panorama, texte et tokens, stratégies de tokenisation, embeddings, représentations contextualisées, QKV, génération, décodage, vraisemblance, entropie croisée, loss, boucle d'entraînement, post-entraînement, limites des LLMs, RAG/mémoire, ingénierie du contexte, apprentissage en contexte, évaluation expérimentale et architectures Transformer.

Cet examen est un **audit structurel ciblé**, pas une revue exhaustive de toutes les pages FR/EN, ancres, exercices ou rendus publiés. Les appréciations sont provisoires.

| Famille | Ressources identifiées | Appréciation provisoire | Vérification / amélioration |
|---|---|---|---|
| A. Nature et fonctionnement | llm-overview, generation, transformer-architectures, llm-limits | Bonne base | Distinguer modèle, système, objectif et compétence. |
| B. Tokens et représentations | text-data, tokenization-strategies, embedding-space, contextualized-representations | Base forte | Vérifier transfert, dimensions et comparaisons inter-modèles. |
| C. Transformer et attention | transformer, queries-keys-values, scaled-dot-product-attention, causal-masking, transformer-architectures | Bonne base | Auditer interprétabilité, causalité, variantes et effets Q/K/V. |
| D. Probabilités et génération | generation, decoding-strategies, probabilites, logits, vraisemblance | Bonne base | Vérifier comparaisons à paramètres et prompt fixes. |
| E. Entraînement | vraisemblance, cross-entropy, loss, gradients, training-loop, post-training | Base forte | Vérifier teacher forcing, masques et séparation scoring/évaluation/training. |
| F. Mémoire et contexte | in-context-learning, context-engineering, rag-memory-boundaries, generation | Bonne base | Vérifier mémoire paramétrique/contextuelle/externe et KV cache. |
| G. Hallucinations et factualité | llm-limits, evaluation-experimentale, rag-memory-boundaries | Partielle à consolider | Diagnostic par étapes et vérification des affirmations/sources. |
| H. Compétence et agentivité | llm-limits, emergence, scaling-laws, evaluation-experimentale | Partielle à consolider | Critères opérationnels et protocoles de généralisation. |
| I. Outils et déploiement | llm-overview, post-training, context-engineering, multimodal-architectures, document-retrieval | Partielle / à auditer | Frontière modèle/application, outils et boucles agentiques. |

Pages examinées au niveau structure/contenu ciblé :
- site/fr/llm-overview.qmd : objectif prédictif, distribution, usages, architecture/apprentissage/utilisation, localisation de l'information et système conversationnel.
- site/fr/text-data.qmd et tokenization-strategies.qmd : texte, tokens/IDs et segmentation.
- site/fr/embedding-space.qmd et contextualized-representations.qmd : lookup initial et états dépendants du contexte.
- site/fr/queries-keys-values.qmd : rôles Q/K/V.
- site/fr/generation.qmd et decoding-strategies.qmd : boucle autorégressive, prefill/decode, cache et sélection.
- site/fr/vraisemblance.qmd, cross-entropy.qmd, loss.qmd et training-loop.qmd : scoring, pénalité, agrégation, gradients et optimisation.
- site/fr/post-training.qmd : SFT, méthodes à préférences, paramètres et contexte.
- site/fr/llm-limits.qmd : garanties de l'objectif, hallucinations, calibration, compréhension et émergence.
- site/fr/rag-memory-boundaries.qmd, context-engineering.qmd et in-context-learning.qmd : stockage, récupération, transmission, exploitation et adaptation contextuelle.
- site/fr/evaluation-experimentale.qmd : protocole, calibration, robustesse et analyse des erreurs.
- site/fr/transformer-architectures.qmd : diversité des architectures.

L'existence de ressources pertinentes n'établit pas la couverture complète de chaque item. Les correspondances item/page/ancres doivent être établies et revues en français et en anglais.

### Échelle de couverture à adopter

| Niveau | Signification | Preuve minimale |
|---|---|---|
| 0 — Absent | Aucun traitement pertinent | Recherche documentée et pages candidates examinées |
| 1 — Mentionné | Affirmation/correction nommée sans reconstruction | Ancre exacte et constat du manque |
| 2 — Expliqué | Distinction et mécanisme expliqués avec limites | Ancres exactes et revue de l'objectif d'apprentissage |
| 3 — Vérifiable | Une activité évalue raisonnement ou transfert | Activité, consigne, critères et corrigé/feedback |
| Non audité | Éléments insuffisants | Motif et périmètre restant |

Un quiz de reconnaissance ne suffit pas pour une idée reçue qui nécessite une reconstruction causale ou mathématique.

## 5. Lacunes transversales identifiées

1. **Corrections dispersées :** le lecteur doit parfois reconstruire seul les liens entre plusieurs pages. Un index doit pointer vers les explications canoniques sans les dupliquer.
2. **Mentions sans objectifs d'apprentissage :** nommer l'hallucination ne suffit pas à apprendre à la diagnostiquer. Chaque entrée doit viser un résultat observable.
3. **Diagnostic des hallucinations :** distinguer information absente des paramètres/contexte ; information paramétrique non rappelée ; information externe absente ; échec de récupération ; mauvais classement ; source non transmise ; source mal interprétée ; extrapolation ; vérification insuffisante. Ces causes ne sont pas exclusives et ne permettent pas d'inférer avec certitude la provenance interne d'une sortie.
4. **Frontière modèle/système :** le comportement dépend aussi des templates, prompts, décodage, outils, mémoire externe, récupération, filtres et orchestration. Un schéma système doit compléter le graphe du modèle sans les confondre.
5. **Affirmations cognitives :** « comprend », « raisonne », « apprend », « se souvient », « crée » et « sait » doivent être reliés à une tâche, une population, un protocole, une métrique et une limite d'interprétation.

## 6. Contrat minimal du registre — résultat du pilote

Le pilote des six cas confirme l'utilité d'une petite couche transversale : aucun registre existant ne porte à la fois l'affirmation trompeuse, son noyau de vérité, sa correction et la preuve bilingue de sa couverture pédagogique. Cette couche ne doit toutefois pas devenir une ontologie parallèle ni recopier les cours.

Le contrat minimal proposé pour validation contient :

- `id` : identifiant stable et indépendant de la langue ;
- `claim`, `kernel_truth`, `correction`, `diagnostic_question` : champs éditoriaux bilingues et concis, qui orientent vers les explications sans les remplacer ;
- `concepts` : IDs vérifiés de `data/concepts.yml` ;
- `source_items` : références facultatives sous la forme source ID + item ID d'extraction ; les cas issus de la synthèse éditoriale du projet, notamment F05/G06, n'inventent pas de source externe ;
- `coverage` : preuves par langue et dimension, avec niveau, justification au niveau de la dimension et références compactes. Les échelles sont propres à la dimension : explication (0 absent, 1 mention, 2 mécanisme expliqué avec limites, 3 reconstruction causale intégrée) ; activité (0 absente, 1 reconnaissance, 2 tâche avec corrigé mais sans critère explicite, 3 tâche de raisonnement/transfert avec critère et feedback) ; expérimentation (0 absente, 1 idée proposée sans protocole ciblé suffisant, 2 protocole ou implémentation disponible mais aucune exécution ne démontre directement la confusion visée, 3 exécution reproductible qui teste directement cette confusion avec résultats et limites). Une expérience connexe peut avoir été exécutée sans constituer une preuve de niveau 3 pour l'idée reçue. `not_audited` signifie que le périmètre examiné ne permet pas de conclure ; ce n'est pas un niveau zéro. Les références d'explication et d'activité ne recopient que page ID, ancre et numéro de question éventuel ; une justification unique décrit la dimension. Les protocoles pointent vers un document et une ancre, avec leur statut.

Ne pas dupliquer :
- `domains`, dérivables des concepts associés ;
- des inventaires indépendants `resources`, `activities` ou `experiments`, puisque les preuves de couverture pointent vers les pages canoniques et leurs ancres ;
- les relations conceptuelles, computationnelles ou les prérequis du parcours ;
- les extraits complets des sources, déjà conservés dans le catalogue et les extractions.

Ne pas ajouter `severity` ou un statut de cycle de vie tant qu'un processus concret de priorisation ou de retrait ne le nécessite pas. Les dimensions et niveaux de couverture restent indépendants : un exercice corrigé ne prouve ni l'exécution d'une expérience ni la réussite de l'apprenant.

Les sources de vérité restent :
- `data/concepts.yml` pour les concepts et leurs domaines ;
- `data/domains.yml` pour le vocabulaire des domaines ;
- `data/resources.yml` pour les ressources non-page ;
- `data/computational-graph.yml` pour les calculs et flux ;
- `data/guided-route.yml` pour la progression ;
- les pages Quarto pour les explications ;
- les pages dédiées de pratique pour les activités ;
- le catalogue et les extractions pour les preuves issues des sources ;
- `data/misconceptions.yml` pour les affirmations éditoriales et leur couverture documentée, sans dupliquer les concepts, domaines, pages ou protocoles.

Ne pas convertir automatiquement une relation computationnelle en prérequis pédagogique. Ne pas utiliser un lien `related` générique comme preuve de couverture.

## 7. Modèle pédagogique

Chaque activité doit aider à :
1. Reconnaître l'affirmation et ses conditions implicites.
2. Nuancer le noyau de vérité et la généralisation abusive.
3. Diagnostiquer la distinction confondue.
4. Reconstruire le calcul, flux d'information ou protocole.
5. Prédire l'effet d'une modification.
6. Tester par calcul, code, visualisation ou observation.
7. Transférer à une autre architecture ou configuration.

Une correction n'est pas seulement une réponse vrai/faux. Elle explique pourquoi l'erreur est séduisante, quelles hypothèses elle cache et dans quelles limites une formulation voisine reste valable.

## 8. Expériences pilotes et état d'exécution

Ces six protocoles ont été proposés initialement et suivent [le protocole expérimental](experiment-protocol.md). Depuis cette rédaction, des tranches reproductibles limitées ont été exécutées pour EXP-01 (#2012), EXP-04 (#2017) et EXP-05 (#2021). EXP-02, EXP-03 et EXP-06 restent des propositions. Les démonstrations exécutées ne constituent ni une évaluation d'un LLM entraîné ni une preuve de maîtrise apprenant.

### EXP-01 — Distribution, décodage et échantillon {#exp-01-distribution-decoding-sample}
Question : à paramètres et contexte identiques, comment changent distribution et sorties lorsque température, top-k ou top-p changent ? Baseline : logits fixés et greedy. Variantes : températures, sampling, top-k, top-p. Mesures : distribution transformée, diversité, fréquences empiriques, reproductibilité. Contrôles : mêmes logits/prompts, graines et versions. Cibles : A03, D02–D07.

**Exécution initiale :** PR #2012 a étendu l'expérience existante avec sampling catégoriel, fréquences empiriques (10 000 tirages, seed 42) et top-p=0.9. Le rapport reste limité à un vecteur de logits synthétique fixe ; il n'évalue ni qualité de texte, factualité, calibration ni capacité d'un modèle.

### EXP-02 — Décomposition Q/K/V
Question : que change une modification indépendante de Q, K ou V lorsque les autres projections et le masque sont fixes ? Baseline : petite séquence et matrices explicites. Mesures : scores, poids, agrégation, sortie. Contrôles : dimensions et entrées fixes. Cibles : C01–C08.

### EXP-03 — IDs, lookup et contextualisation
Question : que conserve ou modifie le passage ID → embedding initial → états contextualisés ? Variantes : IDs voisins/non voisins, même token dans deux contextes, positions différentes. Mesures : IDs, égalité du lookup, états cachés. Cibles : B03–B09.

### EXP-04 — Teacher forcing, scoring et génération
Question : quelles entrées et cibles interviennent dans scoring, teacher forcing et génération ? Baseline : séquence courte avec logits inspectables. Variantes : préfixe observé vs token généré, décalage des cibles et masques. Mesures : contexte, cible, log-probabilité, loss et token réinjecté. Cibles : E01–E04, D02, F04.

**Exécution initiale :** PR #2017 a exécuté un modèle bigramme synthétique déterministe, comparé scoring observé, génération libre, teacher forcing, gradient analytique et une mise à jour SGD, avec vérification par différences finies. La baisse de NLL est mesurée sur les mêmes trois cibles que le gradient ; elle ne démontre pas la généralisation.

### EXP-05 — Chaîne de récupération et exploitation {#exp-05-retrieval-use-chain}
Question : à quel stade une information externe devient-elle disponible puis exploitable ? Variantes : stockée/non indexée ; indexée/non récupérée ; récupérée/non transmise ; transmise ; transmise avec conflit/bruit. Mesures : rappel/précision, présence dans contexte, fidélité et citations vérifiées. Cibles : F05–F07, G05–G06.

**Exécution initiale :** PR #2021 a instrumenté six états d'une chaîne d'information avec un index lexical déterministe et un consommateur à règles. L'expérience rend observables les frontières stockage/indexation/récupération/transmission/exploitation ; elle ne mesure ni compréhension, factualité ou qualité de réponse d'un LLM.

### EXP-06 — Fluidité, confiance et exactitude
Question : confiance exprimée, fluidité et justesse varient-elles ensemble sur des questions vérifiables ? Variantes : sources présentes/absentes, paraphrases, ambiguïtés, contradictions. Mesures : exactitude, abstention, calibration si probabilité interprétable, fidélité aux preuves. Cibles : G01–G10.

Privilégier des modèles jouets ou petits modèles locaux lorsque cela suffit. Ne pas dépendre d'un service distant coûteux pour démontrer un mécanisme déterministe.

## 9. Travail restant et critères de sortie

### P0 — Pilote bilingue et contrat minimal

Le pilote documentaire des six cas A01, D04, E01, F05, G06 et H01 a été réalisé le 2026-11-27, puis rapproché de l'extraction source et des registres canoniques le 2026-12-02. La matrice détaillée et les décisions sont consignées dans [l'issue #1633](https://github.com/JM-Brun/llm-lab/issues/1633). Le lot d'implémentation P0 est terminé et les contrôles automatisés finaux sont documentés en section 14.

| Cas | Explication FR/EN | Activité FR/EN | Expérimentation FR/EN | Source Lin (2026) |
|---|---:|---:|---|---|
| A01 — objectif prédictif / système déployé | 2 / 2 | 3 / 3 | 0 / 0 — aucun protocole dédié | item `objective-versus-deployed-system` |
| D04 — température / paramètres | 2 / 2 | 3 / 3 | 2 / 2 — EXP-01 exécutée sur logits synthétiques ; ne teste pas directement l'invariance des paramètres d'un LLM | item `distribution-versus-sample` |
| E01 — apprentissage à chaque conversation | 2 / 2 | 3 / 3 | 0 / 0 — aucun protocole dédié à la persistance | item `memory-layers-and-chat-learning` |
| F05 — RAG / apprentissage des documents | 2 / 2 | 3 / 3 | 2 / 2 — EXP-05 exécutée sur une chaîne synthétique ; le consommateur à règles ne teste pas l'apprentissage d'un LLM | aucun item direct |
| G06 — RAG / garantie de factualité | 2 / 2 | 3 / 3 | 2 / 2 — EXP-05 exécutée ; elle ne mesure ni factualité ni fiabilité d'un LLM | aucun item direct |
| H01 — compétence / compréhension humaine | 2 / 2 | 3 / 3 | 0 / 0 — aucun protocole dédié | item `competence-versus-agency` |

Les niveaux d'explication et d'activité sont évalués séparément par langue. Les six explications atteignent le niveau 2 : le mécanisme et ses limites sont explicités. Les activités atteignent le niveau 3 après ajout de tâches ciblées, de critères de réussite et de corrigés dans les pages Practice existantes. Cela ne signifie pas que les apprenants ont réussi ces tâches. Les niveaux expérimentaux ont une échelle distincte : 2 signifie qu'un protocole ou une implémentation existe, mais qu'aucune exécution ne démontre directement la confusion ciblée ; 1 signifie qu'une proposition transversale existe sans protocole ciblé suffisant ; 0 signifie qu'aucun protocole propre au cas n'a été identifié. Les exécutions limitées d'EXP-01 et EXP-05 sont réelles, mais elles ne suffisent pas à tester les affirmations sur l'invariance des paramètres ou la factualité d'un LLM. Aucun cas n'atteint donc le niveau 3 expérimental. Les niveaux ne doivent pas être agrégés en score global.

### Références canoniques et limites d'attribution

La correspondance détaillée des six cas — page IDs, ancres, numéros de questions, concepts et références source/item — est portée par `data/misconceptions.yml`. Le validateur `site/tools/check_misconception_registry.py` vérifie les références de pages et d'ancres contre les sources Quarto publiées ; cette carte n'est donc pas recopiée dans le présent audit.

Lin (2026) soutient directement A01, D04, E01 et H01, par les quatre items enregistrés dans le registre. F05 et G06 sont des diagnostics éditoriaux propres au projet, appuyés par les pages et exercices RAG ; ils ne sont pas attribués à Lin. L'item transversal sur l'évaluation de la configuration déployée ne devient pas une septième idée reçue.

Les dix IDs de concept retenus existent dans `data/concepts.yml` et leurs domaines dérivés sont tous déclarés dans `data/domains.yml`. Aucun ID de ressource n'est nécessaire : `data/resources.yml` décrit des ressources non-page, tandis que les preuves du pilote pointent vers des pages Quarto. Les six items d'extraction, l'identifiant de source, les références de concepts et les domaines ont été contrôlés ; aucune référence pendante n'a été détectée.

**Pilote et première implémentation terminés dans la PR #2008 ; CI, rendu Quarto et audit navigateur ciblé validés.**

- Les six entrées sont dans `data/misconceptions.yml`, avec champs bilingues, concepts canoniques, références source/item facultatives et preuves localisées.
- `site/tools/check_misconception_registry.py` contrôle les IDs, champs bilingues, concepts, paires source/item, pages publiées, ancres, langue, niveaux et critères locaux des activités de niveau 3. Il distingue les protocoles proposés des expériences exécutées.
- `tests/knowledge/test_misconception_registry.py` couvre le registre courant et les principaux cas d'erreur.
- Le contrôle est ajouté au workflow CI existant et produit une table de couverture dans le résumé du job ; aucun workflow distinct n'est créé.

Le lot P0 est clos côté implémentation et validation automatisée. Les vérifications manuelles clavier/tactile/lecteur d'écran restent dans #1901 ; l'éventuel pilote apprenant reste dans #447, qui est lui-même soumis au gate de #1901. Ne pas ajouter de campagne de relecture novice/technique à cette issue.


Aucune nouvelle page de cours n'est justifiée par ce pilote. Les exercices restent dans les pages dédiées à la pratique.

### P1 — Auditer les neuf familles et fermer les lacunes
1. Auditer A à I et fusionner les doublons justifiés.
2. Vérifier exactitude, profondeur, niveau et accessibilité.
3. Prioriser modèle/système ; distribution/échantillon ; mémoire paramétrique/contextuelle/externe ; objectif/compétence ; génération/scoring/apprentissage ; récupération/transmission/exploitation.
4. Ajouter les exercices manquants dans les pages dédiées, avec corrigés et critères.
5. Vérifier parité FR/EN et liens.
6. Créer une page de cours seulement si une lacune réelle le justifie.

**Sortie P1 :** chaque idée prioritaire atteint niveau 2 ; les idées critiques choisies atteignent niveau 3 ; aucun simple related ne sert de preuve.

### P2 — Expérimentation et validation apprenant
1. Trois tranches reproductibles sont désormais exécutées : EXP-01 (#2012), EXP-04 (#2017) et EXP-05 (#2021), avec rapports et limites explicites.
2. Ne pas exécuter EXP-02/03/06 par simple complétude du catalogue ; exiger une question pédagogique distincte et un protocole utile.
3. Garder les niveaux expérimentaux conservateurs : une exécution synthétique ne démontre ni qualité d'un LLM, ni généralisation, ni apprentissage apprenant. Réévaluer chaque entrée de data/misconceptions.yml selon la confusion précise qu'elle prétend couvrir.
4. L'éventuelle validation apprenant relève de #447 ; l'accessibilité manuelle relève de #1901. Aucune campagne novice/technique indépendante n'est planifiée.

**Sortie P2 :** trois démonstrations reproductibles avec résultats et limites documentés ; aucune revendication de transfert ou de maîtrise n'est déduite sans preuve correspondante.

### P3 — Navigation et maintenance
1. L'index des expériences dans experiments/README.md référence désormais EXP-04 et EXP-05 en FR/EN (PR #2031 fusionnée).
2. Différer l'index transversal bilingue des idées reçues jusqu'à ce que l'audit P1 démontre qu'il apporte une valeur au-delà du tableau de couverture CI.
3. Réutiliser le validateur et la CI existants ; aucun workflow par idée reçue.

**Sortie P3 :** seulement si justifié par l'usage, un index bilingue accessible et dérivé du registre ; aucune duplication des cours, activités ou expériences.

## 10. Gouvernance et maintenance

Créer une entrée si l'affirmation est importante, contient une confusion identifiable, se rattache à un mécanisme enseignable et justifie renvoi, exercice ou expérience. Fusionner si mécanisme, correction et preuve coïncident. Archiver les entrées redondantes ou obsolètes en conservant provenance et motif.

Pour chaque source externe, enregistrer titre, auteur, date, URL, type, licence connue et date de consultation. Distinguer affirmations de la source, interprétation éditoriale et décisions de conception. Ne pas présenter une taxonomie d'article comme un consensus universel.

L'article de Lin (2026) est en accès ouvert CC BY 4.0. Son intégration au catalogue doit suivre le workflow d'ingestion du projet ; conserver attribution et licence en cas de réutilisation.

Indicateurs : entrées auditées/non auditées ; niveaux de couverture par famille et langue ; entrées niveau 2/3 avec preuves ; références invalides ; écarts FR/EN ; activités sans critères ; entrées à réexaminer après modification d'une page liée. Les comptes ne mesurent pas la qualité : une revue qualitative périodique reste nécessaire.

## 11. Décisions à préserver

1. Le registre complète les registres existants ; il ne les remplace pas.
2. Le graphe computationnel décrit les calculs ; le graphe de connaissances décrit les relations conceptuelles ; le parcours décrit un ordre pédagogique.
3. Une mention n'est pas une preuve de maîtrise.
4. Les exercices restent dans les pages dédiées à la pratique.
5. Les expériences sont reproductibles, proportionnées et réutilisent les outils existants.
6. Les affirmations sur compréhension, raisonnement, mémoire et agentivité exigent critères et limites explicites.
7. Ne pas créer de pages avant l'audit des ressources canoniques.
8. Ne pas confondre absence dans le contexte actif et absence dans les paramètres ou systèmes externes.
9. Les niveaux de couverture ne sont ni scores globaux de qualité ni mesures de fréquence.

## 12. Prochaine action

La prochaine tranche substantielle est l'audit P1 des neuf familles A–I, suivi dans #1633 : vérifier les pages FR/EN et les activités existantes, distinguer mention/explication/preuve, puis corriger uniquement les lacunes démontrées. Ne pas refaire le pilote P0, ne pas créer de pages ni d'index avant cet audit. Les expériences EXP-01/04/05 sont déjà intégrées ; leurs limites doivent rester visibles.

## 12. Suivi de validation CI — 2026-12-02

La première exécution des contrôles sur le commit de fusion de la PR #2008 a permis de distinguer les défauts du pilote des défauts de projection ou de validation déjà présents dans les fichiers concernés.

### Constats de la première exécution

- Le rendu Quarto complet du site a réussi.
- Le validateur autonome du registre des idées reçues a réussi.
- La suite Python a exécuté 858 tests, avec 3 échecs : un test du registre attendait `anchors` pour une preuve d'explication alors que deux entrées utilisaient `anchor` ; les projections de carte FR et EN étaient périmées ; le reste des tests a réussi.
- L'audit navigateur a rendu les pages mais a rejeté le compagnon Practice RAG, qui ne déclarait pas sa couverture d'auto-vérification.
- Le contrôle des délimiteurs mathématiques a détecté une formule affichée avec des délimiteurs `$` isolés dans la paire FR/EN de la page sur le surprisal.

### Corrections apportées sur la branche de la PR #2008

- Harmonisation des deux preuves d'explication RAG sur le format canonique `anchors: [memory-retention]`.
- Ajout d'ancres explicites aux onze sections H2 des leçons RAG FR/EN, afin que la couverture de la page Practice soit vérifiable sans dépendre de titres traduits.
- Ajout, dans les deux pages Practice RAG, du contrat `self-check-coverage` couvrant exactement les onze sections de la leçon et d'une courte auto-vérification orientée mécanismes et transfert.
- Actualisation ciblée des deux projections générées de carte d'apprentissage pour refléter les titres de sections des compagnons Practice. Les titres sont dérivés des sources Quarto ; la vérification d'égalité avec le générateur reste à confirmer par CI.
- Remplacement des délimiteurs isolés par `$$` dans la formule d'entropie croisée des pages FR et EN.

### État et travail restant

Les corrections sont présentes sur la branche, mais **elles ne sont pas considérées comme validées tant que les nouveaux jobs CI et Quarto ne sont pas terminés avec succès**. Contrôler en particulier :

1. le test `test_checked_in_six_case_registry_has_valid_localized_evidence` ;
2. les deux tests de fraîcheur de la carte d'apprentissage ;
3. le contrôle de couverture des auto-vérifications et l'audit navigateur RAG FR/EN en desktop et mobile ;
4. le contrôle des délimiteurs mathématiques et le rendu effectif de la formule ;
5. les ancres HTML produites, l'accessibilité clavier/lecteur d'écran et les vues mobiles.

Les revues par un novice et un lecteur technique restent à organiser. Les niveaux expérimentaux 2 d'EXP-01 et EXP-05 indiquent des protocoles conçus, non exécutés : il faut encore réaliser au moins trois expériences reproductibles, enregistrer mesures, résultats et limites, puis réviser les niveaux du registre sur preuves.

Ne pas fusionner la PR #2008 avant les contrôles automatisés réussis. Ne pas clôturer l'issue #1633 avant la revue pédagogique et l'exécution des expériences prévues. Les revues manuelles d'accessibilité et les retours apprenants restent des validations humaines, non déductibles des rapports automatisés.

### Second pass — contrat de navigation du compagnon Practice

Le premier rerun sur le commit intermédiaire a révélé un défaut supplémentaire dans `check_page_metadata.py` : lorsque l'auto-vérification est portée par une page Practice, son bloc de métadonnées doit désigner exactement une leçon canonique dans `related`. Les compagnons RAG référençaient aussi context engineering et ICL, ce qui rendait la source de vérité ambiguë pour le contrôle de couverture.

Correction appliquée : `related` ne conserve désormais que la leçon RAG correspondante dans chaque langue. Les renvois vers les autres notions restent dans le contenu éditorial des leçons ; ils ne sont pas supprimés du parcours conceptuel. Les projections FR/EN de la carte ont été ajustées pour refléter cette relation canonique unique.

Le contrôle CI de ce commit intermédiaire a échoué à cette validation de métadonnées avant d'atteindre les validateurs suivants. Le job Quarto correspondant a été annulé par l'arrivée de commits plus récents. Il faut donc vérifier le nouveau HEAD complet ; aucun succès de CI/Quarto n'est encore revendiqué.


## 13. Reprise du suivi — 2026-12-02 (HEAD `624fcb9`)

### Validation automatisée confirmée

Le rerun associé au HEAD `624fcb9344d07595cd8b8e07a65e251cc1cca7d1` a maintenant terminé avec succès :

- **CI — succès** (run [46963584687](https://github.com/JM-Brun/llm-lab/actions/runs/46963584687)) : suite de tests, validation du registre des idées reçues, métadonnées et graphe pédagogique, catalogue/extractions, ressources, délimiteurs mathématiques, formatage Ruff, lint et mypy.
- **Secret scanning — succès** (run [46963584681](https://github.com/JM-Brun/llm-lab/actions/runs/46963584681)).
- **Quarto — encore en cours au moment de cette mise à jour** (run [46963584689](https://github.com/JM-Brun/llm-lab/actions/runs/46963584689)). La génération des fragments de chronologie, de carte/parcours et de graphe computationnel a réussi ; le rendu complet du site a réussi ; les contrôles des cartes, de l'export du graphe, de la parité de la chronologie et des liens locaux ont réussi. L'audit navigateur des pages pédagogiques bilingues est toujours en cours. Ne pas transformer cet état intermédiaire en succès complet du job.

Le défaut résiduel du schéma D04 (`anchor` au lieu de `anchors`) est donc corrigé du point de vue de la CI : le job de tests complet et le job de qualité/domaines sont verts sur ce HEAD. Les validations navigateur ne sont pas encore closes.

### Travail restant — ordre d'exécution

1. **Terminer le job Quarto/browser** : attendre la fin de la revue Playwright des pages bilingues ; examiner le rapport et les captures publiés par le job ; traiter tout défaut bloquant et relancer les contrôles sur le nouveau HEAD si un correctif est nécessaire.
2. **Contrôler les ancres réellement rendues** : vérifier les IDs HTML des onze sections des leçons RAG FR/EN et leur correspondance avec les marqueurs d'auto-vérification des pages Practice. Le validateur source et le rendu complet sont verts, mais conserver ce contrôle explicite dans la revue du résultat navigateur.
3. **Faire la revue responsive et accessibilité** : tester les pages concernées sur petit écran, navigation clavier, ordre de focus, intitulés et retours des contrôles. Un audit navigateur automatisé ne constitue pas à lui seul une validation complète par lecteur d'écran.
4. **Organiser deux relectures distinctes** : un novice doit pouvoir reconstruire la distinction et réussir les tâches sans indice implicite ; un lecteur technique doit vérifier les mécanismes, hypothèses, limites et corrigés. Consigner les retours observables et les modifications, pas seulement « relu ».
5. **Exécuter au moins trois expériences reproductibles** selon `docs/experiment-protocol.md`. Commencer par EXP-01 (distribution/décodage), EXP-04 (teacher forcing/scoring/génération) et EXP-05 (chaîne RAG), en réutilisant les exemples et pages Practice existants. Pour chacune : hypothèse, configuration/version, données ou prompts, baseline, variables contrôlées, mesures, résultats, échecs, limites et instructions de reproduction. Une proposition de protocole ne vaut pas exécution.
6. **Réviser les niveaux expérimentaux** dans `data/misconceptions.yml` uniquement après examen des résultats. À ce stade, EXP-01 et EXP-05 restent proposées/non exécutées ; EXP-04 doit également être exécutée avant toute revendication de couverture expérimentale démontrée. Ne pas agréger les dimensions en score global.
7. **Mettre à jour issue #1633 et PR #2008** avec le résultat final du job Quarto, les éventuels correctifs et les preuves des revues/expériences. Garder la PR ouverte tant que ses contrôles ne sont pas tous terminés ; garder l'issue ouverte tant que les validations pédagogiques et expérimentales ne sont pas réalisées.

### Hors périmètre de cette clôture

- L'audit des neuf familles A–I (P1) n'est pas réalisé par le pilote de six cas.
- L'index bilingue dérivé du registre (P3) reste à décider après retour d'usage ; le tableau de couverture CI existe déjà. Ne pas créer un index redondant par défaut.
- Les requêtes inter-graphes Q1–Q7 de l'issue #1233 restent un chantier indépendant et doivent être exécutées/documentées avant toute décision sur Q8–Q12.
- Les revues d'accessibilité et d'expérience apprenant des issues #1901 et #447 restent des validations humaines distinctes.

**État historique de décision au 2026-12-02 :** à cet instant, le job Quarto/browser était encore en cours ; le résultat final est consigné en section 14. Cette phrase est conservée comme journal de progression, pas comme statut courant.


## 14. Résultat de l'audit navigateur et état après fusion — 2026-12-02

Le rerun Quarto associé au commit documentaire `6dc71e424a8deb64ee39949cf0e4aa936d8fca6b` est terminé avec succès : [run 46965136448](https://github.com/JM-Brun/llm-lab/actions/runs/46965136448), job `143763916159`.

Résultats observables dans le rapport Playwright/axe :
- 174 couples page/viewport examinés sur 47 pages distinctes ; les pages contrôlées répondent en HTTP 200.
- Aucun dépassement horizontal global signalé (`overflow: false` dans les 174 cas).
- Aucune violation axe détectée dans les 90 analyses pour lesquelles le rapport fournit ce contrôle.
- Aucun bloc mathématique non rendu parmi les 174 cas.
- Le rapport final contient `failures: []`.
- Les pages FR/EN du pilote — notamment `decoding-strategies.html`, `llm-limits.html`, `rag-memory-boundaries.html`, `surprisal-information-content.html` et leurs pages Practice — sont incluses dans l'audit desktop/mobile.

**Nuance responsive :** certaines vues mobiles signalent des éléments candidats à l'overflow à l'intérieur de tableaux (`thead`, `tr`, `colgroup`) ou de MathJax. Le contrôle global ne relève toutefois pas de débordement de page. Ce résultat ne démontre pas à lui seul que chaque tableau ou formule est confortable à lire à 390 px ; une inspection visuelle ciblée reste utile, en particulier pour les tableaux des pages RAG et décodage et les longues formules de surprisal.

Le job navigateur automatisé est donc validé. Cela ne vaut pas validation manuelle par lecteur d'écran, test exhaustif de toutes les interactions clavier, ni retour d'un novice ou d'un lecteur technique.

### État GitHub après cette validation

La PR [#2008](https://github.com/JM-Brun/llm-lab/pull/2008) est maintenant indiquée comme **fusionnée** par GitHub. Son merge commit est `fb9bf5f3da8165d3bcd8aad9dc44e44fd906bb2f`. La fusion intervient après le passage des contrôles CI et Quarto/browser décrits ci-dessus. Cette section remplace les mentions antérieures qui indiquaient que le job navigateur était encore en cours et que la PR devait rester ouverte.

L'issue [#1633](https://github.com/JM-Brun/llm-lab/issues/1633) reste ouverte : la fusion clôt le lot d'implémentation P0, pas l'ensemble des critères pédagogiques et expérimentaux.

### Travail restant après fusion

1. **Inspection visuelle responsive ciblée** : examiner les captures du rapport [browser audit](https://github.com/JM-Brun/llm-lab/actions/runs/46965136448) pour les tableaux des pages RAG et décodage et les formules longues de surprisal à 390 px. Ne corriger que les défauts de lisibilité réellement observés ; le rapport n'indique pas de débordement de page.
2. **Revue d'accessibilité humaine** : vérifier navigation clavier, ordre de focus, libellés, retours des contrôles et lecture avec un lecteur d'écran. Le résultat axe à zéro est un contrôle automatisé limité, pas une certification d'accessibilité.
3. **Relecture novice** : vérifier si l'apprenant peut expliquer les distinctions, reconstruire les mécanismes et réussir les activités sans indices involontaires. Consigner blocages et incompréhensions.
4. **Relecture technique** : contrôler les hypothèses, les mécanismes, les limites, les corrigés et les attributions. Consigner les corrections et arbitrages.
5. **Exécuter au moins trois expériences reproductibles** selon `docs/experiment-protocol.md`, en commençant par EXP-01 (distribution/décodage), EXP-04 (teacher forcing/scoring/génération) et EXP-05 (chaîne RAG). Enregistrer pour chacune l'environnement et les versions, la baseline, les variables contrôlées, les mesures, les résultats, les échecs, les limites et les instructions de reproduction.
6. **Réviser les niveaux expérimentaux** dans `data/misconceptions.yml` uniquement après exécution et examen des résultats. Les protocoles proposés ne sont pas des expériences réalisées ; aucun niveau 3 expérimental ne doit être attribué sans preuve.
7. **Mettre à jour l'issue #1633** avec les preuves de relecture et d'expérimentation, puis clôturer uniquement lorsque ses critères d'acceptation sont satisfaits.

### Phases ultérieures, hors clôture du pilote

- P1 : auditer les neuf familles A–I et traiter les lacunes démontrées, sans multiplier les pages de cours.
- P3 : décider après retour d'usage si un index bilingue apporte une valeur au-delà du tableau de couverture CI déjà disponible.
- L'issue #1233 reste indépendante : exécuter et documenter Q1–Q7 avant de décider de Q8–Q12.
- Les revues d'accessibilité et d'expérience apprenant des issues #1901 et #447 restent des validations humaines distinctes.

**Décision au 2026-12-02 :** P0 est implémenté, fusionné et validé par CI, rendu Quarto et audit navigateur automatisé. Les expériences EXP-01/04/05 ont depuis été exécutées dans les limites décrites en section 8. L'audit P1 des neuf familles reste ouvert dans #1633 ; l'accessibilité manuelle et l'éventuel pilote apprenant restent séparés dans #1901 et #447.


### État consolidé de l'audit P1 — familles I, B et C — 2026-12-03

**Famille I.** Les trois lacunes d'activité identifiées dans les pages Build/Practice ont été traitées dans les hubs existants par [PR #2050](https://github.com/JM-Brun/llm-lab/pull/2050), fusionnée : I03 distingue code généré, runtime, permissions et vérification ; I05 distingue poids accessibles, code, information sur les données et libertés de l'Open Source AI Definition 1.0 ; I07 demande de reconstruire une boucle agentique avec exécution externe, observation, gestion d'erreur et condition d'arrêt. Aucun nouveau cours ni item du registre n'a été ajouté. La couverture d'activité est présente en FR/EN ; l'acceptation apprenant reste à valider.

**Famille B — texte, tokenisation et représentations.** Le contrôle FR/EN confirme une base forte : B01 est traité dans `text-data` (token ≠ mot) ; B02 dans `tokenization-strategies` (segmentation non équivalente à une analyse morphologique) ; B03/B04 dans `text-data` et `embedding-space` (ID = indice, pas grandeur ni proximité ; la géométrie vient des vecteurs appris) ; B06/B07 dans `contextualized-representations` et ses exercices (lookup initial identique pour un ID donné, états ultérieurs dépendants du contexte) ; B08 dans `embedding-linearity` (superposition, caractéristiques distribuées ou multidimensionnelles, pas une correspondance universelle concept/dimension) ; B09 dans `cosine-similarity` (métrique, espace et objectif dépendants du modèle ; scores non universels ni automatiquement comparables entre modèles). B05 était seulement implicite dans la définition de l'embedding comme représentation numérique apprise ; [PR #2052](https://github.com/JM-Brun/llm-lab/pull/2052) rend explicite qu'un vecteur initial n'est pas une définition lexicale et ajoute une question Practice bilingue.

**Famille C — Transformer et attention.** La couverture conceptuelle et les exercices FR/EN sont solides : C01-C04 dans `queries-keys-values` et `scaled-dot-product-attention` (projections, scores, normalisation et agrégation) ; C05-C06 dans `causal-masking` et `transformer-architectures` (positions accessibles, causalité, distinction des masques et limites de l'invariant) ; C09-C10 dans `transformer` et `contextualized-representations-advanced` (MLP positionnel, flux résiduel, pré-LN/post-LN et variantes). C07 est expliqué par les limites d'interprétation des poids et les interventions Q/K/V existantes ; C08 est explicitement nuancé par la page avancée sur les têtes multi-têtes. [PR #2052](https://github.com/JM-Brun/llm-lab/pull/2052) ajoute à l'exercice AT-C deux diagnostics ciblés : poids d'attention ≠ attribution causale, et tête ≠ fonction sémantique humaine garantie.

**Décision.** Pas de nouvelle page ni d'entrée registre mécanique pour B/C. Les modifications proposées complètent les pages et hubs existants. La revue structurelle FR/EN ne remplace ni une validation manuelle de rendu, ni un test auprès d'apprenants ; l'audit P1 doit encore consolider les familles D à H et décider ensuite du périmètre final du registre.


### Audit ciblé des familles D à H — 2026-12-03

**Familles D et E — génération, décodage et apprentissage.** La revue FR/EN des leçons et hubs Practice ne révèle pas de lacune prioritaire dans cette passe. D est couvert par `generation`, `decoding-strategies`, `logits`, `probabilites/probabilities` et `vraisemblance/likelihood`, avec les collections GE-A à GE-H : distribution vs sélection, boucle et arrêt, température, top-k/top-p, prefill/decode, teacher forcing, scoring et KV cache. E est couvert par `loss`, `gradients`, `training-loop` et `post-training`, avec des exercices qui distinguent perte, gradient, mise à jour par l'optimiseur, validation à paramètres fixes, perplexité comparable sous conditions, fine-tuning, RLHF et DPO. Les mécanismes et les distinctions sont testables dans les hubs bilingues existants ; aucune page ni entrée de registre supplémentaire n'est justifiée ici.

**Famille F — contexte, mémoire et récupération.** La couverture FR/EN est cohérente entre `context-engineering`, `in-context-learning`, `rag-memory-boundaries` et `generation`. Les exercices distinguent mémoire paramétrique, contexte actif et stockage externe ; disponibilité, indexation, récupération, transmission et exploitation ; ICL vs fine-tuning ; RAG vs mémoire ; et KV cache vs mémoire persistante. Le hub RAG propose des diagnostics de défaillance et une expérience contrôlée séparant récupération et fidélité. Aucun déficit ciblé n'a été retenu dans cette passe.

**Famille G — hallucinations, factualité et fiabilité.** G01/G02 sont travaillés par les questions sur affirmation fausse, ton assuré et calibration ; G03-G08 sont étayés par `llm-limits`, `rag-memory-boundaries`, `context-engineering`, `loss` et l'évaluation expérimentale (erreurs non garanties aléatoires, limites de l'objectif, sources/RAG non garants, perplexité distincte de la factualité, benchmark borné par tâche et protocole). Deux lacunes de pratique restent : G09, l'auto-vérification du modèle n'est pas une preuve indépendante ; G10, une citation formatée ne garantit ni existence, ni identité, ni soutien de la source. [PR #2053](https://github.com/JM-Brun/llm-lab/pull/2053) ajoute deux questions bilingues au hub `llm-limits` pour faire vérifier ces points.

**Famille H — compétence, généralisation et anthropomorphisme.** H05/H06 sont traités dans `emergence` et son hub Practice : contamination, tâches inédites, métriques strictes vs graduelles, contrôles et protocole. H07 est nuancé par `scaling-laws`, qui distingue paramètres, données, calcul et performance par tâche. H01-H04/H08 sont cadrés dans `llm-limits` par la distinction entre compétence opérationnelle, mécanismes, compréhension humaine, intention et expérience subjective. [PR #2053](https://github.com/JM-Brun/llm-lab/pull/2053) renforce la question existante sur la compréhension en y intégrant la généralisation et les affirmations à la première personne.

**Décision de cette passe.** Les familles D, E et F ne justifient pas de nouvelles pages ou entrées de registre. G09/G10 justifient deux tâches de vérification dans le hub existant ; H est renforcée par révision de la question existante plutôt que par une nouvelle page. La couverture structurelle FR/EN ne constitue pas une validation auprès d'apprenants. Le registre de misconceptions reste inchangé jusqu'à la consolidation des neuf familles.


### Famille A — contrôle final du modèle et du système — 2026-12-03

La revue FR/EN confirme que les six distinctions de la famille A sont déjà enseignées et exercées dans le parcours existant :

- **A01 — LLM ≠ simple autocomplete :** `llm-overview` et la question 10 de `exercises/llm-overview` distinguent objectif de prédiction, représentations apprises, compétences mesurées, post-entraînement, décodage et système déployé.
- **A02 — prochain token ≠ prochain mot :** `llm-overview` précise qu'un token peut être un fragment ; `text-data` et `tokenization-strategies` expliquent les unités produites par le tokenizer.
- **A03 — objectif prédictif ≠ explication complète du comportement :** `llm-overview`, `llm-limits`, `post-training` et `context-engineering` séparent objectif, paramètres, contexte, adaptation et orchestration.
- **A04 — LLM ≠ nécessairement GPT décodeur seul :** `transformer-architectures` compare encodeur seul, décodeur seul et encodeur-décodeur ; son hub Practice demande de comparer leurs flux d'information et leurs objectifs.
- **A05 — modèle ≠ assistant :** la section `model-to-conversational-system` du panorama et `context-engineering` décrivent les composants applicatifs ; la question 3 du hub Practice distingue appel d'outil produit par le modèle et exécution côté application.
- **A06 — réponse ≠ opération unique :** `generation` et les exercices GE-A à GE-H reconstruisent la boucle autoregressive, la réinjection, les phases prefill/decode et les conditions d'arrêt.

**Décision :** aucune lacune d'explication ou d'activité prioritaire n'a été identifiée pour A ; aucune nouvelle page ni entrée de registre n'est nécessaire. Avec cette vérification, les neuf familles A–I ont désormais fait l'objet d'une revue source FR/EN. La suite de #1633 est la consolidation des preuves et la décision explicite sur les seuls ajouts au registre qui apportent une valeur distincte ; les validations apprenants restent séparées.
