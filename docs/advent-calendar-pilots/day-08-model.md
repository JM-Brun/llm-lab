# Modélisation conceptuelle — Porte 08 : pourquoi diviser par la racine carrée de la dimension ?

**Rôle :** modèle individuel Content / Meta de la ressource Deepen candidate du jour 08.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1673 — mise à l'échelle des scores d'attention](https://github.com/JM-Brun/llm-lab/issues/1673).  
**Destination candidate FR/EN :** \`site/{fr,en}/attention-score-scaling.qmd\`.  
**Leçon canonique de contexte :** \`site/{fr,en}/scaled-dot-product-attention.qmd\`.  
**Practice :** \`site/{fr,en}/exercises-attention.qmd\`.

> Ce modèle formalise le contenu déjà présent dans la page Deepen publiée. Il ne vaut ni décision du propriétaire sur sa réutilisation comme porte autonome, ni changement du manifeste, ni nouvelle autorisation de publication.

## 1. Content — représentation de l'histoire

### 1.1 Question directrice

Pourquoi diviser le produit scalaire \(q\cdot k\) par \(\sqrt{d_k}\), et jusqu'où cette justification tient-elle lorsque ses hypothèses sont explicitées ?

La question porte sur l'échelle des scores avant softmax. Elle ne porte ni sur la dérivation complète de l'attention, ni sur le masque causal, ni sur l'architecture multi-tête dans son ensemble.

### 1.2 Intention pédagogique

Partir du produit scalaire de deux vecteurs de dimension \(d_k\). Sous des hypothèses explicites de centrage, variance unitaire et indépendance, reconstruire la variance de la somme des produits composante par composante. En déduire l'ordre de grandeur de l'écart-type brut, puis examiner l'effet de la division par \(\sqrt{d_k}\).

Confronter ensuite la prédiction théorique à une simulation reproductible pour \(d_k=64\). Terminer en bornant l'interprétation : une dispersion plus forte des scores peut concentrer le softmax et réduire ses dérivées locales, mais ce modèle simplifié ne garantit ni saturation, ni absence de saturation, ni stabilité générale de l'entraînement avec des projections apprises.

### 1.3 Progression argumentative

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Produit scalaire | \(q\), \(k\), \(d_k\), somme des produits | De quoi dépend l'échelle du score ? | Identifier la somme de \(d_k\) termes |
| 2. Hypothèses probabilistes | Moments centrés et unitaires, indépendance dans chaque paire | Quand la variance d'un terme vaut-elle 1 ? | Distinguer hypothèses de moments et hypothèse gaussienne |
| 3. Somme des termes | Indépendance entre dimensions, covariances nulles | Pourquoi la variance totale vaut-elle \(d_k\) ? | Appliquer la variance d'une somme sans omettre les covariances |
| 4. Mise à l'échelle | Division par \(\sqrt{d_k}\) | Que devient la variance ? | Retrouver une variance théorique égale à 1 dans le modèle simplifié |
| 5. Vérification numérique | Simulation NumPy, \(d_k=64\), seed 42, \(N=10\,000\) | L'échantillon suit-il l'ordre de grandeur attendu ? | Distinguer prédiction théorique et fluctuation empirique |
| 6. Interprétation et limites | Dispersion des scores, concentration du softmax, dérivées locales | Que permet réellement de conclure le facteur ? | Ne pas transformer une motivation de conception en garantie universelle |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept distinct n'est ajouté au registre par ce modèle. Le concept général d'attention et ses ressources canoniques restent propriétaires de leurs pages et du registre existant.

**Concepts et pages mobilisés comme contexte :**
- \`scaled-dot-product-attention\` — calcul complet des scores, mise à l'échelle, softmax et agrégation des valeurs ;
- \`probabilities\` — comportement du softmax et sensibilité aux écarts entre scores ;
- \`exercises-attention\` — dérivation et manipulation des quantités liées aux scores.

**Relations explicatives à préserver :**

- Le score brut est \(s=q\cdot k=\sum_{i=1}^{d_k}q_i k_i\).
- Pour chaque dimension, on suppose \(\mathbb E[q_i]=\mathbb E[k_i]=0\), \(\mathbb E[q_i^2]=\mathbb E[k_i^2]=1\), et \(q_i\) indépendant de \(k_i\). Alors \(\mathbb E[q_i k_i]=0\) et \(\operatorname{Var}(q_i k_i)=1\).
- Les paires \((q_i,k_i)\) sont supposées indépendantes entre dimensions. Cette hypothèse annule les covariances entre termes et donne \(\operatorname{Var}(q\cdot k)=d_k\).
- L'écart-type théorique du score brut vaut donc \(\sqrt{d_k}\). Après division par \(\sqrt{d_k}\), la variance théorique vaut 1.
- La gaussianité n'est pas nécessaire à la dérivation. Elle est uniquement le choix de distribution de la simulation numérique.
- Si les paires de composantes sont dépendantes entre dimensions, les covariances ne sont plus nécessairement nulles et la dérivation doit être réexaminée.
- Des écarts importants entre scores d'une même ligne peuvent concentrer le softmax et réduire ses dérivées locales. Cette implication motive la mise à l'échelle ; elle ne démontre pas une saturation systématique.
- Le facteur \(1/\sqrt{d_k}\) stabilise l'ordre de grandeur de la variance dans le modèle simplifié. Il ne force pas chaque score près de zéro et ne garantit pas une distribution softmax particulière.
- La simulation ne calcule ni les poids softmax, ni les gradients, ni les activations d'un Transformer entraîné.

### 1.5 Reconstruction mathématique de référence

On pose :

\[
s=q\cdot k=\sum_{i=1}^{d_k}q_i k_i.
\]

Sous les hypothèses indiquées :

\[
\mathbb E[q_i k_i]
=\mathbb E[q_i]\mathbb E[k_i]=0,
\]

\[
\operatorname{Var}(q_i k_i)
=\mathbb E[q_i^2 k_i^2]
=\mathbb E[q_i^2]\mathbb E[k_i^2]=1.
\]

L'indépendance des paires entre dimensions annule les covariances :

\[
\operatorname{Var}(q\cdot k)
=\sum_{i=1}^{d_k}\operatorname{Var}(q_i k_i)
=d_k.
\]

Par conséquent :

\[
\operatorname{Var}\left(\frac{q\cdot k}{\sqrt{d_k}}\right)
=\frac{d_k}{d_k}=1.
\]

| \(d_k\) | Variance brute | Écart-type brut | Écart-type après mise à l'échelle |
|---:|---:|---:|---:|
| 16 | 16 | 4 | 1 |
| 64 | 64 | 8 | 1 |
| 256 | 256 | 16 | 1 |
| 512 | 512 | \(\sqrt{512}\approx22{,}63\) | 1 |

La simulation existante fixe \(d_k=64\), \(N=10\,000\), la graine NumPy à 42 et tire des vecteurs gaussiens standards indépendants. Elle compare l'écart-type empirique des produits scalaires bruts à celui des mêmes produits divisés par \(\sqrt{d_k}\). Elle vérifie une tolérance de 0,05 autour de l'écart-type normalisé théorique 1.

La simulation illustre la prédiction ; elle ne remplace pas la preuve sous hypothèses et ne balaie pas plusieurs dimensions.

### 1.6 Frontières éditoriales et propriétaires

| Ressource | Responsabilité |
|---|---|
| Cette histoire candidate | Dériver la variance des scores, expliciter les hypothèses, interpréter le facteur \(1/\sqrt{d_k}\) et ses limites |
| \`scaled-dot-product-attention\` | Présenter le calcul complet scores → mise à l'échelle → softmax → agrégation |
| \`probabilities\` | Expliquer les propriétés générales du softmax |
| \`exercises-attention\` | Porter la dérivation et les manipulations pratiques |
| \`transformer\` / bloc Transformer | Situer les opérations dans l'architecture sans refaire cette histoire |

Ne pas dupliquer le calcul complet de l'attention. Ne pas ajouter une seconde expérience ou une figure d'histogrammes par défaut : l'issue #1673 conclut que la figure proposée visualiserait seulement une transformation linéaire de l'échantillon existant, sans démontrer le comportement du softmax ou des gradients.

### 1.7 Sources et limites de preuve

- Vaswani et al. (2017), [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762) : introduction du facteur \(1/\sqrt{d_k}\) et comparaison avec l'attention additive.
- La page FR/EN fournit la dérivation sous hypothèses, le tableau théorique et la simulation reproductible.
- Les affirmations sur la concentration du softmax et la réduction des dérivées locales restent qualitatives dans cette histoire : la simulation ne calcule pas ces quantités.

Les résultats mathématiques sont conditionnels aux hypothèses de moments et d'indépendance. Ils ne constituent pas une loi générale sur les projections apprises d'un modèle entraîné.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-08-attention-score-scaling
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 8
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1673
    lesson_pages:
      - fr/attention-score-scaling
      - en/attention-score-scaling
    contextual_pages:
      - fr/scaled-dot-product-attention
      - en/scaled-dot-product-attention
      - fr/probabilities
      - en/probabilities
    practice_pages:
      - fr/exercises-attention
      - en/exercises-attention
  associated_concepts: []
  contextual_concepts: []
  tags:
    - type:page-model
    - topic:attention-score-scaling
    - calendar:advent-2026
    - day:08
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- \`model.status: in-progress\` décrit le modèle documentaire ; il ne remplace pas le \`page_status: reuse-audit\` du manifeste.
- La page Deepen existe et est publiée ; son adéquation comme histoire autonome de la porte 08 reste soumise à l'acceptation explicite du propriétaire.
- Maintenir les hypothèses de moments et d'indépendance dans la preuve et dans les deux langues.
- Ne pas présenter la gaussianité comme une hypothèse du résultat théorique.
- Conserver la distinction entre variance théorique et simulation empirique.
- Ne pas affirmer que le facteur garantit l'absence de saturation, une distribution softmax donnée ou la stabilité générale de l'entraînement.
- Ne pas ajouter d'histogramme, d'expérience ou de figure sans difficulté pédagogique précise établie.
- Aucun concept ni aucune relation du registre n'est créé par ce modèle.
- Toute modification de la page relève de #1673 ; la cohérence de la collection relève de #1513.
- Ce modèle ne modifie ni le manifeste, ni les pages QMD, ni le rendu Quarto, ni la navigation, ni le statut de publication.
