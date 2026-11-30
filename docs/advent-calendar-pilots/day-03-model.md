# Modélisation conceptuelle — Porte 03 : le tokenizer comme ingénieur de compression

**Rôle :** modèle individuel de l’histoire du jour 03.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1667 — tokenizer](https://github.com/JM-Brun/llm-lab/issues/1667).  
**Dossier de sources :** synthèse de la porte 03 dans [first-three-days-pedagogical-models.md](first-three-days-pedagogical-models.md).

## 1. Content — représentation de l’histoire

### 1.1 Question directrice

Quel compromis existe entre taille du vocabulaire et longueur des séquences, et dans quelles conditions peut-on parler de compression ?

Le problème ne consiste pas à trouver le tokenizer qui produit le moins de tokens dans l’absolu. Il s’agit de comparer des représentations d’un même contenu sous des contraintes explicites, en tenant compte des coûts que la segmentation déplace vers le vocabulaire, les embeddings, la projection de sortie, le calcul et la qualité en aval.

### 1.2 Intention pédagogique

Faire émerger le compromis à partir d’une décision concrète : deux tokenizers représentent les mêmes textes avec des longueurs différentes, mais la longueur seule ne suffit pas à choisir. Conduire le lecteur du problème à une comparaison reproductible, sans transformer le récit en catalogue d’algorithmes.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question à laquelle l’étape répond | Résultat cognitif attendu |
|---|---|---|---|
| 1. Décision concrète | Même corpus, deux segmentations, budget de contexte | Moins de tokens signifie-t-il toujours mieux ? | Faire émerger le compromis plutôt qu’un classement intuitif |
| 2. Mesure comparable | Texte identique, normalisation, versions, dénominateurs | Que peut-on comparer équitablement ? | Définir un protocole reproductible |
| 3. Mécanismes | Pipeline, vocabulaire, pré-tokenisation, BPE/WordPiece/Unigramme | Pourquoi les segmentations diffèrent-elles ? | Relier le résultat aux mécanismes sans refaire le cours canonique |
| 4. Coûts couplés | Longueur, taille du vocabulaire, embeddings, projection de sortie, calcul | Où le coût est-il déplacé ? | Distinguer coût de séquence et coût du modèle |
| 5. Évaluation | Qualité aval, langues, scripts, tâches et budgets | Le gain de représentation améliore-t-il l’usage ? | Distinguer efficacité intrinsèque et utilité réelle |
| 6. Décision bornée | Incertitude, reproductibilité, contraintes et limites | Quel tokenizer choisir pour quel objectif ? | Conclure sous contraintes, sans déclarer un vainqueur universel |

### 1.4 Noyau conceptuel et relations

**Concepts canoniques candidats à relier dans le registre :**
- tokenizer et tokenization — système et opération qui transforment le texte en unités et identifiants ;
- subword-tokenization — segmentation en sous-mots ;
- token-vocabulary — ensemble des unités disponibles ;
- tokenizer-evaluation — évaluation d’un tokenizer selon des métriques et tâches explicites ;
- token-fertility — nombre de tokens produits par unité de référence ;
- multilingual-tokenization — comportement de la segmentation selon les langues et scripts.

La présence d’un concept dans cette liste ne crée pas automatiquement une relation de prérequis. Les relations doivent rester celles définies et justifiées dans data/concepts.yml.

**Relations explicatives à préserver :**
- la normalisation et la pré-tokenisation contraignent les unités candidates ;
- l’algorithme d’apprentissage construit un vocabulaire et des règles ou paramètres de segmentation ;
- l’encodage transforme un texte en séquence d’identifiants ;
- la taille du vocabulaire et la longueur de séquence ont des effets distincts sur les coûts ;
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

Les prérequis Unicode/UTF-8 et le pipeline général restent des liens vers les pages canoniques lorsque leur rappel n’est pas nécessaire à l’argument. La page ne doit pas répéter le cours de stratégies de tokenisation ni transformer la comparaison en catalogue algorithmique.

### 1.7 Sources et traçabilité

Les reconstructions des ressources et la comparaison page–sources restent dans la section porte 03 de [first-three-days-pedagogical-models.md](first-three-days-pedagogical-models.md). Les extractions détaillées restent dans data/extractions/<source-id>.yml.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-03-tokenizer
  kind: page-conceptual-model
  version: 1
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
  candidate_concepts:
    - tokenizer
    - tokenization
    - subword-tokenization
    - token-vocabulary
    - tokenizer-evaluation
    - token-fertility
    - multilingual-tokenization
  related_models:
    source_synthesis: docs/advent-calendar-pilots/first-three-days-pedagogical-models.md
  tags:
    - type:page-model
    - topic:tokenizer-design-evaluation
    - calendar:advent-2026
    - day:03
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- Distinguer les concepts canoniques réellement mobilisés des pages simplement citées comme approfondissement.
- Vérifier les métriques et leurs dénominateurs ; ne pas assimiler longueur en tokens, taille du vocabulaire, coût système et qualité.
- Toute modification de l’angle ou de la redistribution relève de #1667 ; la cohérence entre portes relève de #1513.
