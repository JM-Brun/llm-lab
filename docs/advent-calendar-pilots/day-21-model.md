# Modélisation conceptuelle — Porte 21 : quand l'erreur de généralisation remonte-t-elle avant de redescendre ?

**Rôle :** modèle individuel Content / Meta de la porte 21, dont la destination est la leçon Deepen elle-même.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1686 — double descente](https://github.com/JM-Brun/llm-lab/issues/1686).  
**Leçon FR/EN :** \`site/{fr,en}/double-descent.qmd\`.  
**Ressources de contexte :** \`training-loop\`, \`scaling-laws\`, évaluation expérimentale.

## 1. Content — représentation de l'histoire

### 1.1 Question directrice

Pourquoi l'erreur de test peut-elle diminuer, remonter près du seuil d'interpolation, puis diminuer à nouveau lorsque la capacité augmente ?

La porte porte sur la double descente comme phénomène empirique conditionnel. Elle ne soutient ni que la complexité croissante dégrade toujours la généralisation, ni que les modèles plus grands sont systématiquement meilleurs. L'objet à interpréter est une courbe d'erreur dont la forme dépend de la famille de modèles, des données et de la procédure d'apprentissage.

### 1.2 Intention pédagogique

Faire confronter deux intuitions : la courbe en U du compromis biais-variance et l'observation que des réseaux surparamétrés peuvent bien généraliser. Introduire le seuil d'interpolation, puis distinguer nombre de paramètres, capacité effective de la procédure et erreur d'entraînement.

La discussion d'une expérience sur des Transformers de traduction sert de cas empirique circonscrit. Elle doit être séparée de l'intuition proposée par les auteurs sur le biais implicite de SGD : l'expérience de traduction citée utilise Adam. La page doit enfin rendre explicites les informations nécessaires avant d'interpréter une courbe de double descente.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Deux intuitions | Sous-ajustement, surajustement, surparamétrisation | Pourquoi une courbe en U ne décrit-elle pas tous les régimes observés ? | Comprendre la motivation du phénomène |
| 2. Double descente | Erreur d'entraînement et de test, zone critique | Quelle forme est observée dans certains régimes ? | Lire la remontée près du seuil puis la nouvelle baisse |
| 3. Seuil d'interpolation | Interpolation, nombre de paramètres, complexité effective | Le seuil est-il un nombre universel de paramètres ? | Distinguer architecture, procédure et résultat mesuré |
| 4. Cas Transformer | Nakkiran et al., traduction, Adam, tailles de modèles | Existe-t-il un cas dans une tâche de modélisation du langage ? | Situer exactement le protocole et sa portée |
| 5. Hypothèses explicatives | Biais implicite de SGD, solutions interpolantes, bruit | L'intuition proposée est-elle un mécanisme établi ? | Distinguer interprétation des auteurs et preuve expérimentale |
| 6. Limites d'inférence | Axe balayé, données, optimiseur, régularisation, évaluation | Que faut-il savoir avant de conclure ? | Refuser l'universalisation et l'inférence à partir d'une courbe isolée |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept du registre ne définit spécifiquement la double descente, le seuil d'interpolation ou l'effective model complexity. Ne pas créer un concept pour remplir le crosswalk.

**Concepts mobilisés comme contexte :**
- \`overfitting\` — intuition classique de surajustement, à ne pas confondre avec l'ensemble du phénomène ;
- \`training-loop\` — la procédure d'apprentissage contribue à déterminer la capacité effective et la position du seuil.

**Relations explicatives à préserver :**
- la double descente désigne une forme possible de l'erreur de test : baisse, remontée près du seuil d'interpolation, puis nouvelle baisse ;
- l'erreur d'entraînement renseigne directement sur l'interpolation ; le nombre de paramètres seul ne l'identifie pas ;
- l'effective model complexity (EMC) proposée par Nakkiran et al. dépend de la distribution, de la famille de modèles et de la procédure d'apprentissage ;
- taille paramétrique et capacité effective ne sont pas interchangeables ; l'optimiseur, les itérations, la régularisation, l'augmentation, le bruit et les données peuvent déplacer le seuil ;
- l'expérience de traduction de Nakkiran et al. porte sur des Transformers encodeur-décodeur à six couches, avec \(d_{\mathrm{ff}}=4d_{\mathrm{model}}\), Adam, 80 000 pas, label smoothing de 10 % et sans dropout ;
- les expériences citées concernent IWSLT'14 allemand–anglais (~160 000 phrases) et WMT'14 anglais–français sous-échantillonné à 200 000 phrases ;
- cette observation n'est pas une expérience de pré-entraînement autoregressif d'un GPT ou d'un LLM contemporain ;
- l'intuition des auteurs sur le biais implicite de SGD n'est pas une explication mécaniste établie, et ne doit pas être présentée comme l'explication démontrée de leur expérience avec Adam ;
- la remontée peut être accentuée par le bruit d'étiquetage, mais celui-ci n'est pas une condition nécessaire dans tous les cas ;
- la double descente ne réfute pas le compromis biais-variance et ne prouve pas que « plus grand est toujours meilleur ».

### 1.5 Résultat empirique et limites de preuve

La page présente un schéma conceptuel, pas une courbe expérimentale universelle. Le cas empirique de Nakkiran et al. doit être décrit avec son protocole : famille de Transformers, tâche de traduction, tailles et dimensions explorées, optimiseur Adam, nombre de pas, label smoothing, absence de dropout et corpus concernés.

Le modèle doit conserver la distinction entre :
- la mesure de loss d'entraînement et celle de test ;
- le nombre de paramètres et l'EMC ;
- l'observation rapportée et l'hypothèse explicative ;
- la traduction encodeur-décodeur et le pré-entraînement autoregressif des GPT.

Avant d'interpréter une courbe, identifier la variable balayée, la famille de modèles, la procédure d'optimisation, la définition de l'erreur, les partitions, le bruit, la régularisation et la méthode d'identification du seuil.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette leçon / porte | Double descente, seuil d'interpolation, EMC, cas empirique Nakkiran et limites de généralisation |
| \`training-loop\` | Détails de la boucle d'entraînement, perte, gradient et mise à jour |
| \`scaling-laws\` | Relations empiriques entre ressources d'entraînement et performance ; question distincte de la forme double-descente |
| Évaluation expérimentale | Construction de protocoles comparatifs défendables |

Ne pas créer une seconde page de double descente. Ne pas présenter le schéma comme une donnée expérimentale. Ne pas transformer la discussion du biais implicite de SGD en mécanisme établi pour l'expérience Adam. Ne pas extrapoler le résultat de traduction à tous les LLM.

### 1.7 Sources

- Nakkiran et al. (2021), *Deep double descent: where bigger models and more data hurt*, *Journal of Statistical Mechanics: Theory and Experiment* ; version antérieure ICLR 2020.
- Données expérimentales des auteurs : dépôt associé à l'article.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-21-double-descent
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 21
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1686
    lesson_pages:
      - fr/double-descent
      - en/double-descent
  associated_concepts: []
  contextual_concepts:
    - overfitting
    - training-loop
  tags:
    - type:page-model
    - topic:double-descent
    - calendar:advent-2026
    - day:21
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- \`model.status: in-progress\` décrit le modèle, pas le statut de publication de la leçon ni l'approbation éditoriale.
- Garder le statut de phénomène empirique conditionnel ; ne jamais en faire une loi universelle.
- Distinguer nombre de paramètres, capacité effective, erreur d'entraînement et erreur de test.
- Conserver les détails exacts du protocole Nakkiran et la distinction Adam / hypothèse sur le biais implicite de SGD.
- Ne pas extrapoler l'expérience de traduction à l'ensemble des GPT ou LLM.
- Aucun concept ni lien du registre n'est créé par ce modèle.
- La destination reste la leçon canonique \`double-descent\` ; ne pas créer une seconde leçon.
- La lecture éditoriale du propriétaire reste nécessaire même si les contrôles techniques sont terminés.
- Toute modification substantielle relève de #1686 ; la cohérence de la collection relève de #1513.
