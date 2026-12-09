# Modélisation conceptuelle — Porte 19 : comment une erreur remonte-t-elle par plusieurs chemins ?

**Rôle :** modèle individuel Content / Meta de l'histoire du jour 19.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1684 — rétropropagation](https://github.com/JM-Brun/llm-lab/issues/1684).  
**Récit FR/EN :** \`site/{fr,en}/advent-calendar-story-day-19.qmd\`.  
**Leçon et Practice canoniques :** \`gradients\` et \`exercises/gradients\`.

## 1. Content — représentation de l'histoire

### 1.1 Question directrice

Pourquoi un paramètre partagé reçoit-il la somme des contributions de tous les chemins différentiables qui dépendent de lui ?

Le sujet n'est pas de réexpliquer toute la rétropropagation ni de refaire la dérivation de la cross-entropy par rapport aux logits. Il s'agit d'isoler une propriété locale de la règle de chaîne dans un graphe ramifié : lorsque plusieurs chemins rejoignent une même variable, leurs contributions au gradient total s'additionnent.

### 1.2 Intention pédagogique

Partir d'une représentation intermédiaire \(h\) utilisée dans deux branches, puis faire reconstruire comment chaque branche contribue à la dérivée de la perte par rapport à \(h\). Un exemple scalaire permet de vérifier les signes et les valeurs à la main. Le calcul est ensuite prolongé jusqu'à un paramètre antérieur \(w\).

La narration doit faire comprendre trois distinctions :

1. le gradient d'une variable partagée agrège toutes les contributions pertinentes ; il n'existe pas un gradient final indépendant par chemin ;
2. une contribution peut être positive ou négative ; l'addition conserve les signes et peut donc renforcer ou réduire la dérivée totale ;
3. la rétropropagation calcule les dérivées ; l'optimiseur utilise ensuite ces dérivées pour mettre à jour les paramètres.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Variable partagée | \(h\), deux branches \(u,v\), réunion \(z\), perte \(\mathcal L\) | Pourquoi suivre un seul chemin est-il incomplet ? | Identifier les chemins qui dépendent de la même variable |
| 2. Règle de chaîne | \(u=f(h)\), \(v=g(h)\), \(z=u+v\) | D'où vient le signe \(+\) ? | Dériver l'addition des contributions à partir de la différentielle de la somme |
| 3. Calcul scalaire | \(u=3h\), \(v=-h\), \(h=2\), \(y=1\) | Comment les contributions se combinent-elles numériquement ? | Obtenir \(d\mathcal L/dh=6\) et interpréter la contribution négative |
| 4. Paramètre amont | \(h=wx\), \(x=2\) | Comment poursuivre vers un paramètre plus précoce ? | Obtenir \(d\mathcal L/dw=12\) par une nouvelle application de la règle de chaîne |
| 5. Graphe de calcul | Différentiation en mode inverse, accumulation, produits vecteur-Jacobien | Comment cette règle se généralise-t-elle ? | Comprendre l'accumulation au nœud partagé sans construire le Jacobien complet |
| 6. Frontière avec l'optimisation | Gradient, optimiseur, mise à jour | Le calcul du gradient change-t-il les paramètres ? | Séparer calcul des dérivées et mise à jour des paramètres |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :**
- \`gradient\` — dérivée de l'objectif par rapport aux paramètres. Dans l'histoire, la même règle de différentiation s'applique aussi aux variables intermédiaires du graphe ; le modèle ne doit pas réduire le calcul aux seuls paramètres.

**Concepts canoniques mobilisés comme contexte :**
- \`optimizer\` — consomme les gradients pour calculer une mise à jour ;
- \`parameter-update\` — modification des paramètres produite par l'optimiseur ;
- \`training-loop\` — place passe avant, perte, gradient et mise à jour dans le cycle d'entraînement.

Aucun concept dédié à l'accumulation au nœud partagé ou à la différentiation en mode inverse n'est créé par cette histoire. Ne pas ajouter de concept au registre pour refléter simplement un mécanisme mathématique local.

**Relations explicatives à préserver :**
- si \(u=f(h)\), \(v=g(h)\), \(z=u+v\) et \(\mathcal L=\ell(z)\), alors
  \[
  \frac{d\mathcal L}{dh}
  =
  \frac{d\mathcal L}{du}\frac{du}{dh}
  +
  \frac{d\mathcal L}{dv}\frac{dv}{dh};
  \]
- le signe \(+\) vient de la dérivée de \(z=u+v\), et non d'une convention arbitraire de l'algorithme ;
- les contributions sont signées ; une branche peut réduire la dérivée totale ;
- un paramètre amont dépend de toutes les branches qui transitent par la variable intermédiaire ;
- en mode inverse, les contributions sont accumulées au nœud correspondant ; les systèmes pratiques propagent généralement des produits vecteur-Jacobien plutôt que de matérialiser le Jacobien complet ;
- le graphe scalaire est un témoin local, pas une représentation complète d'un Transformer ;
- le gradient calculé ne constitue pas encore une mise à jour : l'optimiseur intervient après la rétropropagation.

### 1.5 Exemple numérique de référence

Le graphe est défini par :
\[
u=3h,\qquad v=-h,\qquad z=u+v,\qquad
\mathcal L=\frac12(z-y)^2.
\]

Avec \(h=2\) et \(y=1\) :
- \(u=6\), \(v=-2\), \(z=4\), \(\mathcal L=9/2\) ;
- \(d\mathcal L/dz=z-y=3\) ;
- contribution de la branche \(u\) : \(3\times3=9\) ;
- contribution de la branche \(v\) : \(3\times(-1)=-3\) ;
- somme : \(d\mathcal L/dh=9-3=6\).

En posant ensuite \(h=wx\), avec \(x=2\) :
\[
\frac{d\mathcal L}{dw}
=
\frac{d\mathcal L}{dh}\frac{dh}{dw}
=6\times2=12.
\]

Le contrôle de transfert remplace \(v=-h\) par \(v=2h\), sans changer \(h=2\), \(y=1\) ni \(u=3h\). Alors \(z=10\), \(d\mathcal L/dz=9\), les contributions sont \(27\) et \(18\), et \(d\mathcal L/dh=45\). Le signe de la contribution dépend donc de la dérivée locale de chaque branche.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette histoire | Addition des contributions dans un graphe ramifié ; calcul scalaire inspectable ; propagation jusqu'à un paramètre amont ; distinction gradient / mise à jour |
| \`gradients\` FR/EN | Leçon canonique reliant logits, perte, paramètres, règle de chaîne et optimiseur |
| \`exercises/gradients\` FR/EN | Calcul complet, contributions de branches et vérifications numériques |
| \`training-loop\` | Place du gradient et de l'optimiseur dans la boucle d'entraînement |

Ne pas redériver la cross-entropy par rapport aux logits, ne pas refaire l'anatomie complète d'un Transformer et ne pas présenter le graphe jouet comme un modèle d'interprétabilité. Ne pas affirmer qu'un gradient correct garantit une baisse de perte après la mise à jour.

### 1.7 Sources et limites de preuve

- Rumelhart, Hinton et Williams (1986), *Learning representations by back-propagating errors* : rétropropagation dans les réseaux multicouches.
- Baydin et al. (2018), *Automatic Differentiation in Machine Learning: a Survey* : différentiation automatique, modes direct/inverse et accumulation.
- Documentation PyTorch, *Autograd mechanics* : graphe de calcul et accumulation des gradients.

Le calcul scalaire est entièrement reconstructible à partir des fonctions données. Il illustre une règle locale de différentiation ; il ne constitue ni une mesure d'un Transformer entraîné, ni une description exhaustive de son graphe.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-19-backpropagation-branch-accumulation
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 19
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1684
    lesson_pages:
      - fr/advent-calendar-story-day-19
      - en/advent-calendar-story-day-19
    canonical_pages:
      - fr/gradients
      - en/gradients
    practice_pages:
      - fr/exercises/gradients
      - en/exercises/gradients
  associated_concepts:
    - gradient
  contextual_concepts:
    - optimizer
    - parameter-update
    - training-loop
  tags:
    - type:page-model
    - topic:backpropagation
    - calendar:advent-2026
    - day:19
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- \`model.status: in-progress\` décrit ce document, pas le statut de publication des récits ni l'approbation éditoriale.
- Garder l'exemple scalaire et ses valeurs identiques en FR/EN.
- Conserver les signes des contributions ; ne pas présenter l'addition comme une somme de valeurs absolues.
- Distinguer accumulation des dérivées, produit vecteur-Jacobien et construction explicite du Jacobien.
- Distinguer calcul du gradient et mise à jour par l'optimiseur.
- Le récit est autonome, mais ne remplace ni la leçon canonique \`gradients\` ni Practice.
- Aucun concept ni lien du registre n'est créé par ce modèle.
- Les contrôles techniques déjà passés sur les pages ne valent pas approbation éditoriale du propriétaire.
- Toute modification substantielle du récit relève de #1684 ; la cohérence de la collection relève de #1513.
