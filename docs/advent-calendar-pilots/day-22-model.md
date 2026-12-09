# Modélisation conceptuelle — Porte 22 : que prédit vraiment une loi d'échelle ?

**Rôle :** modèle individuel Content / Meta de l'histoire du jour 22.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1687 — lois d'échelle](https://github.com/JM-Brun/llm-lab/issues/1687).  
**Récit FR/EN :** \`site/{fr,en}/advent-calendar-story-day-22.qmd\`.  
**Leçon canonique :** \`scaling-laws\` FR/EN.

## 1. Content — représentation de l'histoire

### 1.1 Question directrice

Que permet réellement d'extrapoler une loi d'échelle compute-optimal, et dans quelle mesure son exposant dépend-il des conventions de calcul et du protocole d'entraînement ?

L'histoire ne refait pas la synthèse générale des lois d'échelle. Elle reconstruit un cas empirique de Porian et al. (NeurIPS 2024), dans lequel plusieurs choix méthodologiques déplacent fortement l'exposant ajusté et la taille optimale extrapolée.

### 1.2 Intention pédagogique

Partir d'un budget de calcul fixé et de l'arbitrage entre taille du modèle \(N\) et nombre de tokens \(D\). Définir la grandeur ajustée \(N^*(C)\), puis montrer que l'exposant d'une loi de puissance n'est interprétable qu'avec les conventions de comptage, les données, le protocole d'optimisation et le domaine observé.

La lecture du tableau doit distinguer les corrections de la reproduction Kaplan des deux variantes évaluées à partir du warmup corrigé. Les estimations au budget Chinchilla sont des extrapolations du fit, pas des modèles effectivement entraînés à ces tailles.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Budget de calcul | \(C\), paramètres \(N\), tokens \(D\) | Comment le budget lie-t-il taille et données ? | Comprendre \(C\approx6ND\) comme convention de comptage utilisée |
| 2. Grandeur optimale | \(N^*(C)\), loss, loi de puissance | Que représente l'exposant \(a\) ? | Distinguer taille optimale estimée et qualité générale |
| 3. Conventions | Comptage des paramètres, tête de sortie, FLOPs | Pourquoi la définition du calcul change-t-elle le résultat ? | Identifier les conventions non interchangeables |
| 4. Protocole | Warmup, décroissance cosinus, AdamW, réglage par taille | Comment les choix d'entraînement déplacent-ils l'exposant ? | Lire les configurations comme des comparaisons contrôlées, pas comme une suite de corrections indépendantes |
| 5. Incertitude | IC 95 %, \(R^2\), bootstrap, IsoFLOP | Que disent les intervalles et la qualité d'ajustement ? | Séparer incertitude statistique et erreur de spécification |
| 6. Extrapolation | Domaine observé et budget Chinchilla | Peut-on traiter \(N^*(C_C)\) comme une observation ? | Distinguer mesure, ajustement et extrapolation |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept du registre ne formalise actuellement les lois d'échelle ou le choix compute-optimal. Ne pas créer de concept pour compléter artificiellement les métadonnées.

**Concepts mobilisés comme contexte :**
- \`training-loop\` — procédure d'entraînement dont les choix influencent les résultats ;
- \`optimizer\` — les variantes de réglage de l'optimiseur font partie du protocole empirique.

**Relations explicatives à préserver :**
- l'étude utilise \(C\approx6ND\) pour relier budget de calcul, paramètres et tokens ;
- \(N^*(C)\) désigne la taille de modèle qui minimise la loss sous la contrainte de calcul considérée ;
- l'ajustement \(N^*(C)\approx N_0^*C^a\) donne un exposant dépendant du protocole et du domaine observé ;
- dans la convention usuelle de l'étude, \(N\) additionne les paramètres des couches linéaires, exclut les embeddings et inclut la tête de sortie ; la reproduction Kaplan commence par une convention qui exclut cette tête, ensuite réintégrée dans le comptage des FLOPs ;
- l'étude entraîne des Transformers décodeurs seuls avec OpenLM sur OpenWebText2 (~30 milliards de tokens) et RefinedWeb (~600 milliards), avec 16 tailles de 5 millions à 901 millions de paramètres et plus de 900 entraînements ;
- l'évaluation utilise 160 millions de tokens tenus à l'écart de l'entraînement ;
- les configurations du tableau sont : reproduction Kaplan (\(a=0.835\)), comptage des FLOPs de la tête de sortie (\(0.706\)), warmup corrigé (\(0.602\)), décroissance cosinus sans réglage par taille (\(0.571\)) et réglage de l'optimiseur sans décroissance (\(0.497\)) ;
- les deux dernières configurations sont des variantes distinctes issues du warmup corrigé, et non deux étapes successives ;
- les intervalles à 95 % et les \(R^2\) sont ceux publiés par les auteurs ; ils ne couvrent pas automatiquement toutes les erreurs de spécification ;
- au budget Chinchilla \(C_C=5.88\times10^{23}\) FLOPs, les estimations de \(N^*(C_C)\) s'étendent de 3 000 milliards à 77 milliards de paramètres selon la configuration ;
- les tailles extrapolées sont très au-delà de la grille effectivement entraînée (jusqu'à 901 millions) : ce sont des extrapolations, pas des observations ;
- une loss de validation ne garantit pas une amélioration de toutes les capacités aval.

### 1.5 Résultats numériques à préserver

| Configuration | \(a\) (IC 95 %) | \(R^2\) | \(N^*(C_C)\) (IC 95 %) |
|---|---:|---:|---:|
| Reproduction Kaplan | 0.835 [0.82 ; 0.85] | 0.999 | 3 T [3 T ; 4 T] |
| Comptage des FLOPs de la tête de sortie | 0.706 [0.69 ; 0.72] | 0.998 | 787 B [630 B ; 916 B] |
| Warmup corrigé | 0.602 [0.59 ; 0.62] | 0.993 | 292 B [249 B ; 355 B] |
| Décroissance cosinus, sans réglage par taille | 0.571 [0.56 ; 0.59] | 0.998 | 183 B [152 B ; 240 B] |
| Réglage de l'optimiseur, sans décroissance | 0.497 [0.49 ; 0.50] | 0.997 | 77 B [70 B ; 86 B] |

\(T\) désigne ici des milliers de milliards de paramètres ; \(B\), des milliards. Les intervalles sont ceux de l'étude, pas des intervalles recalculés.

Le résultat central n'est pas que l'exposant \(0.497\) serait la valeur universelle correcte. C'est que la définition du calcul, le warmup et le réglage de l'optimiseur peuvent modifier substantiellement l'estimation dans le protocole étudié.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette histoire | Étude de Porian et al., conventions de calcul, variantes de protocole, exposants, intervalles et extrapolation |
| \`scaling-laws\` FR/EN | Synthèse générale des relations empiriques entre taille, données, calcul et loss |
| Sources primaires et données | Méthodes, tableaux, figures et scripts de l'étude |
| Practice | Reproduction des ajustements et analyses étendues, si un protocole précis le justifie |

Ne pas transformer l'étude en loi universelle de croissance des capacités. Ne pas présenter les cinq lignes comme cinq corrections successives indépendantes. Ne pas confondre \(R^2\) élevé et garantie d'extrapolation. Ne pas confondre les tailles extrapolées et les tailles effectivement entraînées.

### 1.7 Sources

- Porian et al. (2024), *Resolving Discrepancies in Compute-Optimal Scaling of Language Models*, NeurIPS 2024, notamment figure 1 et sections 2–3.
- Code et données des auteurs.
- Kaplan et al. (2020), *Scaling Laws for Neural Language Models*.
- Hoffmann et al. (2022), *Training Compute-Optimal Large Language Models*.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-22-compute-optimal-scaling-protocol
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 22
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1687
    lesson_pages:
      - fr/advent-calendar-story-day-22
      - en/advent-calendar-story-day-22
    canonical_pages:
      - fr/scaling-laws
      - en/scaling-laws
  associated_concepts: []
  contextual_concepts:
    - training-loop
    - optimizer
  tags:
    - type:page-model
    - topic:compute-optimal-scaling
    - calendar:advent-2026
    - day:22
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- \`model.status: in-progress\` décrit ce document, pas la publication du récit ni l'approbation éditoriale.
- Garder les chiffres, unités, intervalles et conventions de comptage identiques en FR/EN.
- Maintenir la distinction entre reproduction Kaplan, corrections méthodologiques et deux variantes parallèles issues du warmup corrigé.
- Distinguer \(N^*(C)\) estimé, modèles effectivement entraînés et extrapolations au budget \(C_C\).
- Les IC 95 % ne couvrent pas automatiquement l'erreur de spécification ni les régimes hors échantillon.
- Aucun concept ni lien du registre n'est créé par ce modèle.
- Le récit complète la leçon canonique \`scaling-laws\` ; il ne la remplace pas.
- La lecture éditoriale du propriétaire reste nécessaire.
- Toute modification substantielle relève de #1687 ; la cohérence de la collection relève de #1513.
