# Modélisation conceptuelle — Porte 03 : moins de tokens, mais à quel coût ?

**Rôle :** modèle individuel de l’histoire du jour 03.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1667 — tokenizer](https://github.com/JM-Brun/llm-lab/issues/1667).  
**Dossier de sources :** synthèse de la porte 03 dans [first-three-days-pedagogical-models.md](first-three-days-pedagogical-models.md).

## 1. Content — représentation de l’histoire

### 1.1 Question directrice

Quel compromis existe entre taille du vocabulaire et longueur des séquences, et comment distinguer une réduction de longueur d'une compression informationnelle mesurée en bits ?

Le problème ne consiste pas à trouver le tokenizer qui produit le moins de tokens dans l’absolu. Il s’agit de comparer des représentations d’un même contenu sous des contraintes explicites, en tenant compte des coûts que la segmentation déplace vers le vocabulaire, les paramètres indexés par le vocabulaire, la projection de sortie, le calcul et la qualité en aval.

### 1.2 Intention pédagogique

Faire émerger le compromis à partir d’une décision concrète : deux tokenizers représentent les mêmes textes avec des longueurs différentes, mais la longueur seule ne suffit pas à choisir. Conduire le lecteur du problème à une comparaison reproductible, sans transformer le récit en catalogue d’algorithmes.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question à laquelle l’étape répond | Résultat cognitif attendu |
|---|---|---|---|
| 1. Décision concrète | Même corpus, deux segmentations, budget de contexte | Moins de tokens signifie-t-il toujours mieux ? | Faire émerger le compromis plutôt qu’un classement intuitif |
| 2. Mesure comparable | Texte identique, normalisation, versions, dénominateurs | Que peut-on comparer équitablement ? | Définir un protocole reproductible |
| 3. Mécanismes | Pipeline, vocabulaire, pré-tokenisation, BPE/WordPiece/Unigramme | Pourquoi les segmentations diffèrent-elles ? | Relier le résultat aux mécanismes sans refaire le cours canonique |
| 4. Coûts couplés | Longueur, taille du vocabulaire, paramètres indexés par le vocabulaire, projection de sortie, calcul | Où le coût est-il déplacé ? | Distinguer coût de séquence et coût du modèle |
| 5. Évaluation | Qualité aval, langues, scripts, tâches et budgets | Le gain de représentation améliore-t-il l’usage ? | Distinguer efficacité intrinsèque et utilité réelle |
| 6. Décision bornée | Incertitude, reproductibilité, contraintes et limites | Quel tokenizer choisir pour quel objectif ? | Conclure sous contraintes, sans déclarer un vainqueur universel |

### 1.4 Noyau conceptuel et relations

**Concepts canoniques actuellement associés à cette page dans `data/concepts.yml` :**
- `tokenizer-evaluation` (**supporting**) — évaluation des propriétés intrinsèques du tokenizer et de leurs effets sur le coût et les performances en aval ;
- `token-fertility` (**supporting**) — nombre moyen de tokens par unité de référence explicitement définie ;
- `multilingual-tokenization` (**supporting**) — variation de la segmentation et du coût selon les langues, les écritures et les variations linguistiques.

Ces trois associations correspondent au rôle réel de cette page : elle traite de l'évaluation et des compromis, sans se substituer aux leçons qui définissent le tokenizer, la tokenisation, les sous-mots ou le vocabulaire.

**Notions canoniques mobilisées comme contexte, mais dont la page n'est pas la ressource propriétaire :**
- `tokenizer` et `tokenization` (**core**) — système et opération de transformation du texte, présentés dans `text-data` et `tokenization-strategies` ;
- `subword-tokenization` (**core**) — famille de segmentation développée dans `tokenization-strategies` ;
- `token-vocabulary` (**core**) — ensemble des unités et identifiants, défini dans `text-data` et `tokenization-strategies`.

La mention d'une notion, même nécessaire au raisonnement, ne justifie pas à elle seule une association de ressource, une relation de prérequis ou un nouveau nœud. Les relations restent celles définies et justifiées dans `data/concepts.yml`.

**Relations explicatives à préserver :**
- la normalisation et la pré-tokenisation contraignent les unités candidates ;
- l’algorithme d’apprentissage construit un vocabulaire et des règles ou paramètres de segmentation ;
- l’encodage transforme un texte en séquence d’identifiants ;
- la taille du vocabulaire et la longueur de séquence ont des effets distincts sur les coûts ;
- la dimension cachée $d$ est un paramètre architectural ; elle doit être maintenue constante pour isoler l'effet de $T$ et $V$ ;
- la table d'embeddings $E\in\mathbb{R}^{V\times d}$ contient $Vd$ paramètres ; la matrice de sortie $W_{\mathrm{out}}\in\mathbb{R}^{V\times d}$ ajoute un stockage distinct si les poids ne sont pas liés, tandis que le partage des poids ne supprime pas le calcul des logits ;
- pour un ratio tokens/octet, employer « densité de segmentation » ou « réduction de longueur » ; réserver « compression informationnelle » à un code et à un modèle probabiliste explicités ;
- compression, mémoire, calcul et qualité en aval sont des axes de mesure distincts ;
- les résultats dépendent du corpus, de la langue, du tokenizer, du modèle, du budget et de la tâche.

### 1.5 Résultat attendu pour le lecteur

Le lecteur doit pouvoir concevoir une comparaison contrôlée de tokenizers, expliquer pourquoi les longueurs diffèrent, identifier les coûts associés à la taille du vocabulaire et interpréter les compromis sans assimiler compression, efficacité système et qualité en aval.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette histoire Deepen | Décision de conception, comparaison reproductible, compromis longueur/vocabulaire/coûts/qualité |
| tokenization-strategies | Introduction générale au pipeline et mécanismes WordPiece/Unigramme/BPE |
| tokenizer-multilingual-evaluation | Études empiriques, métriques multilingues et limites des comparaisons |
| Practice | Trace Python d’inspection d’un tokenizer réel et exercices dans exercises-text-data |
| Référentiels canoniques | Concepts et relations dans data/concepts.yml, métadonnées des pages dans leurs fichiers Quarto |

Les prérequis Unicode/UTF-8 et le pipeline général restent des liens vers les pages canoniques lorsque leur rappel n’est pas nécessaire à l’argument. La page ne doit pas répéter le cours de stratégies de tokenisation ni transformer la comparaison en catalogue algorithmique. Elle peut signaler les coûts liés aux paramètres indexés par le vocabulaire et à la projection de sortie, mais ne doit pas enseigner les identifiants de tokens ni le lookup de la table d’embeddings : ces mécanismes restent dans leurs pages propriétaires, notamment Espace des embeddings. Le rôle et le calcul de la projection de sortie restent dans Logits. Cette frontière est définie par les pages canoniques, pas par le numéro d’une porte du calendrier. La trace Practice de cette porte expose les fragments et les comptages uniquement ; la trace complète texte → IDs → vecteurs reste dans l'exercice dédié.

**Position dans le graphe computationnel :** la porte s'ancre sur `tokenization` et `token-id-encoding`, qui représentent la transformation du texte en unités et identifiants. `embedding-lookup` et `vocabulary-projection` sont des nœuds de contexte pour expliquer les coûts induits par $V$ ; la page n'enseigne ni ne remplace leurs pages propriétaires. Ces références sont un crosswalk vers `data/computational-graph.yml`, pas une seconde définition des opérations.

### 1.7 Sources et traçabilité

Les reconstructions des ressources et la comparaison page–sources restent dans la section porte 03 de [first-three-days-pedagogical-models.md](first-three-days-pedagogical-models.md). Les extractions détaillées restent dans data/extractions/<source-id>.yml.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-03-tokenizer
  kind: page-conceptual-model
  version: 2
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 3
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1667
    lesson_pages:
      - fr/tokenizer-design-evaluation
      - en/tokenizer-design-evaluation
    practice_pages:
      - fr/exercises-text-data
      - en/exercises-text-data
  associated_concepts:
    - tokenizer-evaluation
    - token-fertility
    - multilingual-tokenization
  contextual_concepts:
    - tokenizer
    - tokenization
    - subword-tokenization
    - token-vocabulary
  computational_graph:
    source: data/computational-graph.yml
    primary_nodes: [tokenization, token-id-encoding]
    cost_context_nodes: [embedding-lookup, vocabulary-projection]
  related_models:
    source_synthesis: docs/advent-calendar-pilots/first-three-days-pedagogical-models.md
    computational_spine: docs/canonical-computational-spine.md
  tags:
    - type:page-model
    - topic:tokenizer-design-evaluation
    - calendar:advent-2026
    - day:03
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- `model.status: in-progress` décrit l'état de validation de ce modèle conceptuel ; il ne remplace pas le statut de publication des pages FR/EN, qui est `published` dans leurs métadonnées de page.
- Le niveau éditorial `level:advanced` des deux pages décrit la profondeur de l'analyse (métriques, coûts couplés, comparaison et décision) ; il ne crée aucun prérequis technique ni dépendance envers les portes 01 ou 02. La page reste autonome et explicite ses repères d'entrée.
- Distinguer les concepts associés comme ressources dans le registre des notions seulement mobilisées en contexte ; ne pas promouvoir automatiquement ces dernières en associations ou prérequis.
- Vérifier les métriques et leurs dénominateurs ; ne pas assimiler longueur en tokens, taille du vocabulaire, coût système et qualité.
- Le champ `experiment` du manifeste décrit une intention de pratique, pas une expérience déjà exécutée : ne pas le présenter comme un résultat disponible tant qu'une comparaison sur corpus n'est pas réalisée et documentée.
- Toute modification de l’angle ou de la redistribution relève de #1667 ; la cohérence entre portes relève de #1513.
