# Modélisation conceptuelle — Porte 20 : quand le pas d'optimisation devient-il trop grand ?

**Rôle :** modèle individuel Content / Meta de l'histoire du jour 20.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1685 — taux d'apprentissage](https://github.com/JM-Brun/llm-lab/issues/1685).  
**Récit FR/EN :** \`site/{fr,en}/advent-calendar-story-day-20.qmd\`.  
**Leçon et Practice canoniques :** \`training-loop\` et \`exercises/training-loop\`.

## 1. Content — représentation de l'histoire

### 1.1 Question directrice

Pourquoi un taux d'apprentissage ne peut-il pas être jugé indépendamment de la courbure de la fonction objectif ?

L'histoire isole la stabilité d'une descente de gradient à taux constant sur une quadratique convexe. Elle fait apparaître trois régimes — contraction monotone, convergence oscillante et divergence — puis relie la borne du cas scalaire à la plus grande valeur propre du Hessien dans le cas multidimensionnel.

### 1.2 Intention pédagogique

Partir d'une parabole dont le minimum et le gradient sont connus, puis reconstruire la récurrence exacte des itérations. Faire lire le comportement dans le facteur multiplicatif plutôt que dans une intuition vague de « pas trop grand ».

Le passage à une courbure \(\lambda\), puis à une Hessienne définie positive \(H\), doit faire comprendre que la borne dépend de la raideur de l'objectif. Enfin, la page doit circonscrire le résultat : une borne exacte pour une quadratique strictement convexe, un gradient plein-batch et un taux constant n'est pas une règle universelle pour l'entraînement non convexe et stochastique des LLM.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Pas local | Gradient, taux \(\eta\), minimum | Pourquoi la bonne direction ne suffit-elle pas ? | Comprendre le dépassement du minimum |
| 2. Quadratique unitaire | \(\mathcal L(\theta)=\frac12\theta^2\), facteur \(1-\eta\) | Quand les itérations se rapprochent-elles de zéro ? | Dériver \(0<\eta<2\) |
| 3. Trois régimes | \(0<\eta<1\), \(1<\eta<2\), \(\eta\geq2\) | Comment reconnaître monotonicité, oscillation et divergence ? | Lire le signe et la magnitude du facteur |
| 4. Courbure générale | \(\lambda>0\), facteur \(1-\eta\lambda\) | Pourquoi une courbure plus forte réduit-elle le pas admissible ? | Dériver \(0<\eta<2/\lambda\) |
| 5. Plusieurs dimensions | Hessienne SPD, valeurs propres, conditionnement | Quelle direction contraint le taux global ? | Dériver \(0<\eta<2/\lambda_{\max}(H)\) |
| 6. Portée | Mini-batches, non-convexité, momentum, optimiseurs adaptatifs, schedules | Peut-on appliquer cette borne directement à un LLM ? | Refuser l'universalisation et identifier les hypothèses manquantes |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept du registre ne définit actuellement le taux d'apprentissage ou la stabilité de la descente de gradient sur une quadratique. Ne pas créer un concept uniquement pour compléter les métadonnées.

**Concepts canoniques mobilisés comme contexte :**
- \`training-loop\` — cycle passe avant, perte, gradient et mise à jour ;
- \`gradient\` — dérivée locale de l'objectif ;
- \`optimizer\` — règle qui utilise les gradients et éventuellement un état interne ;
- \`parameter-update\` — modification des paramètres produite par l'optimiseur.

**Relations explicatives à préserver :**
- pour \(\mathcal L(\theta)=\frac12\theta^2\), le gradient vaut \(\theta\) et la mise à jour SGD donne \(\theta_{k+1}=(1-\eta)\theta_k\) ;
- la convergence stricte exige \(|1-\eta|<1\), soit \(0<\eta<2\) ;
- \(0<\eta<1\) produit une convergence monotone ; \(1<\eta<2\), une convergence oscillante amortie ; \(\eta=2\), une oscillation de magnitude constante ; \(\eta>2\), une divergence alternée ;
- pour \(\mathcal L(\theta)=\frac12\lambda\theta^2\), \(\lambda>0\), la récurrence devient \(\theta_{k+1}=(1-\eta\lambda)\theta_k\) et la borne exacte \(0<\eta<2/\lambda\) ;
- pour une quadratique strictement convexe de Hessienne symétrique définie positive \(H\), la décomposition selon les directions propres conduit à la borne \(0<\eta<2/\lambda_{\max}(H)\) pour la descente plein-batch à taux constant ;
- la plus grande courbure contraint le pas global ; la dispersion des valeurs propres peut rendre les vitesses de progression très différentes selon les directions ;
- la borne ne se transpose pas telle quelle à un objectif non convexe, des gradients mini-batch bruités, du momentum, du clipping, des optimiseurs adaptatifs ou un schedule variable.

### 1.5 Exemples et valeurs de référence

**Quadratique unitaire :**
\[
\mathcal L(\theta)=\frac12\theta^2,\qquad
\theta_{k+1}=(1-\eta)\theta_k,\qquad \theta_0=1.
\]

Valeurs représentatives utilisées par le récit :
- \(\eta=0.5\) : convergence monotone ;
- \(\eta=1.5\) : convergence oscillante et amortie ;
- \(\eta=2.2\) : divergence alternée.

La borne est \(0<\eta<2\). Le cas \(\eta=1\) atteint exactement le minimum en un pas pour cette quadratique unitaire ; ce résultat particulier ne définit pas un taux optimal général.

**Courbure générale :**
\[
\mathcal L(\theta)=\frac12\lambda\theta^2,\qquad
\theta_{k+1}=(1-\eta\lambda)\theta_k,\qquad
0<\eta<\frac{2}{\lambda}.
\]

**Cas multidimensionnel :**
\[
\mathcal L(\theta)=\frac12(\theta-\theta^\star)^\top
H(\theta-\theta^\star),\qquad
0<\eta<\frac{2}{\lambda_{\max}(H)}.
\]

**Question de transfert :** pour \(\lambda=4\), la borne est \(0<\eta<0.5\). Avec \(\eta=0.4\), le facteur vaut \(1-0.4\times4=-0.6\) : la convergence est oscillante et amortie.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette histoire | Récurrence exacte sur quadratique ; régimes selon le facteur ; rôle de la courbure ; extension Hessienne SPD ; limites de la borne |
| \`training-loop\` FR/EN | Place du taux d'apprentissage dans la boucle, relation gradient/optimiseur/mise à jour et vue d'ensemble de l'entraînement |
| \`exercises/training-loop\` FR/EN | Calculs des régimes sous-critiques, à la frontière, divergents et des cas de courbure |
| Ressources d'optimisation | Momentum, optimiseurs adaptatifs, clipping et schedules, sans les confondre avec la dérivation quadratique |

Ne pas présenter la borne quadratique comme un seuil de sécurité directement calculable pour un LLM. Ne pas assimiler le second moment d'Adam au Hessien. Ne pas confondre stabilité par itération et vitesse pratique d'entraînement. Ne pas prétendre qu'un taux plus faible est toujours préférable.

### 1.7 Sources et limites de preuve

- Bottou, Curtis et Nocedal (2018), *Optimization Methods for Large-Scale Machine Learning* : optimisation à grande échelle et gradients stochastiques.
- Goodfellow, Bengio et Courville (2016), *Deep Learning*, chapitre 8 : optimisation des réseaux profonds et limites des intuitions locales.

Les équivalences et bornes sont exactes sous les hypothèses indiquées. Les exemples graphiques sont des suites synthétiques calculées à partir de la récurrence ; ils ne sont pas des mesures d'entraînement de LLM.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-20-learning-rate-curvature
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 20
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1685
    lesson_pages:
      - fr/advent-calendar-story-day-20
      - en/advent-calendar-story-day-20
    canonical_pages:
      - fr/training-loop
      - en/training-loop
    practice_pages:
      - fr/exercises/training-loop
      - en/exercises/training-loop
  associated_concepts: []
  contextual_concepts:
    - training-loop
    - gradient
    - optimizer
    - parameter-update
  tags:
    - type:page-model
    - topic:learning-rate-stability
    - calendar:advent-2026
    - day:20
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- \`model.status: in-progress\` décrit ce document, pas le statut de publication des récits ni l'approbation éditoriale.
- Garder les mêmes valeurs, récurrences, bornes et interprétations en FR/EN.
- Toujours préciser les hypothèses : quadratique strictement convexe, gradient exact, plein-batch, taux constant.
- Distinguer convergence monotone, convergence oscillante, oscillation non convergente à la frontière et divergence.
- La borne multidimensionnelle utilise la plus grande valeur propre de la Hessienne SPD.
- Ne pas généraliser ces bornes à l'objectif non convexe d'un Transformer ou aux optimiseurs adaptatifs et stochastiques.
- Aucun concept ni lien du registre n'est créé par ce modèle ; l'absence de concept canonique dédié au taux d'apprentissage reste explicite.
- La leçon \`training-loop\` et sa Practice restent les ressources canoniques ; le récit ne doit pas les dupliquer.
- Les contrôles techniques déjà passés sur les pages ne valent pas approbation éditoriale du propriétaire.
- Toute modification substantielle du récit relève de #1685 ; la cohérence de la collection relève de #1513.
