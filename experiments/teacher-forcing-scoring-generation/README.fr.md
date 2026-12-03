# EXP-04 — Teacher forcing, scoring de cibles observées et génération libre

## Question et hypothèse

En quoi diffèrent opérationnellement trois usages d'une même distribution conditionnelle du prochain token lorsqu'ils partent du même prompt et de paramètres fixes ?

**Hypothèse :** le scoring des cibles observées et l'apprentissage en teacher forcing utilisent la même continuation de référence comme cible, mais seul l'apprentissage calcule un gradient de paramètres et applique une mise à jour. La génération libre réinjecte au contraire les tokens sélectionnés par le modèle dans son contexte. Le prefill est une phase d'exécution de l'inférence sur le prompt fourni ; ce n'est pas du teacher forcing.

## Modèle et données

Cette expérience contrôlée utilise un modèle de langage synthétique du premier ordre (bigramme). Son contexte est limité à un token ; une petite matrice associe chaque token de contexte (BOS inclus) à trois logits du prochain token. Le prompt est `[BOS, A]` et la continuation observée `[B, C, A]`.

Il n'y a ni corpus, ni tokenizer, ni checkpoint pré-entraîné, ni séparation train/test, ni service externe. La matrice est spécifiée explicitement dans `run.py` ; toutes les opérations sont déterministes. Le rapport machine-readable conserve les versions de Python et NumPy, la plateforme, les logits, les tokens et les mesures.

## Trois branches, une distribution conditionnelle

1. **Prefill en inférence :** traiter les positions du prompt dans un même appel forward. La dernière position du prompt fournit la distribution utilisée pour sélectionner le premier token généré. Cette expérience utilise le décodage glouton.
2. **Scoring des cibles observées :** conditionner sur le préfixe observé et évaluer `[B, C, A]`. Les contextes sont `[A, B, C]` ; les trois positions cibles sont évaluées ensemble, sans modifier les paramètres. Le rapport donne chaque probabilité cible, son log, la log-vraisemblance de séquence et la NLL de séquence.
3. **Apprentissage en teacher forcing :** utiliser ces mêmes contextes et cibles pour calculer la cross-entropy moyenne, son gradient analytique par rapport à la matrice jouet contexte→logits, puis une mise à jour SGD explicite. La mise à jour est séparée du forward et du calcul de loss. Pour une loss moyenne sur N positions cibles, le gradient des logits à la position i est \(\partial L/\partial z_i = (p_i - e_{y_i})/N\). Les contributions sont accumulées dans la ligne de la matrice correspondant au contexte ; la mise à jour explicite est \(W \leftarrow W - \eta\nabla_W L\).

Les deux continuations peuvent différer : la génération gloutonne produit `[B, C, B]`, tandis que le scoring évalue la séquence observée `[B, C, A]`. C'est précisément la différence entre la réinjection des choix du modèle et le conditionnement sur les tokens observés.

## Résultats

| Mesure | Résultat |
|---|---:|
| Log-vraisemblance de la continuation observée | -2,5563 nats |
| NLL de séquence observée (somme) | 2,5563 nats |
| NLL moyenne avant mise à jour | 0,8521 nat/token |
| NLL moyenne après une mise à jour SGD | 0,7694 nat/token |
| Norme L2 du gradient | 0,4125 |
| Norme L2 du déplacement des paramètres | 0,2062 |
| Continuation générée gloutonnement | `B, C, B` |
| Continuation observée | `B, C, A` |

Les branches scoring et génération ne modifient pas la matrice initiale. Seule la mise à jour d'apprentissage explicite produit une nouvelle matrice de paramètres. La baisse de loss après mise à jour est mesurée sur les trois mêmes cibles que celles utilisées pour calculer le gradient : elle ne démontre pas une généralisation.

## Reproduction

Depuis la racine du dépôt, après `uv sync --locked --dev` :

```bash
uv run --locked python experiments/teacher-forcing-scoring-generation/run.py
```

La commande affiche le rapport JSON et actualise [le rapport machine-readable](../../reports/teacher-forcing-scoring-generation.json). Les tests de non-régression s'exécutent avec :

```bash
uv run --locked pytest tests/unit/test_teacher_forcing_scoring_generation.py
```

## Interprétation et limites

- **Prefill** désigne le forward d'inférence sur le prompt fourni. Il n'implique pas l'utilisation d'une cible de référence pour mettre à jour les poids.
- **Teacher forcing** décrit les tokens précédents fournis lors de la construction des exemples d'apprentissage : les tokens observés de la séquence de référence. Ce n'est ni une fonction de loss ni un optimiseur.
- **Scoring** évalue des cibles observées avec des paramètres fixes. Il ne sélectionne pas et ne réinjecte pas une continuation générée.
- **Loss** est un objectif scalaire ; le **gradient** décrit sa sensibilité locale aux paramètres ; **SGD** est la règle de mise à jour explicite appliquée ensuite.
- Le gradient analytique concerne une matrice à contexte d'un token, pas l'attention Transformer, les embeddings, la normalisation ou un GPT.
- L'expérience porte sur une séquence synthétique et une mise à jour. Elle ne teste ni convergence, ni performance hors échantillon, ni qualité, calibration ou généralisation.
- Le GPT de référence de `src/llm_lab/foundations/gpt.py` reste limité à l'inférence ; cette expérience ne prétend pas l'avoir entraîné.
