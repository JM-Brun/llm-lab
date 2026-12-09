# Modélisation conceptuelle — Porte 11 : pourquoi les réseaux profonds gardent-ils des connexions résiduelles ?

**Rôle :** modèle individuel Content / Meta de la proposition de leçon Deepen du jour 11.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1676 — connexions résiduelles](https://github.com/JM-Brun/llm-lab/issues/1676).  
**Destination proposée FR/EN :** `site/{fr,en}/residual-connections.qmd` (absente de `main`).  
**Pages de contexte :** `transformer`, `transformer-block-walkthrough`, `contextualized-representations-advanced`.

## 1. Content — représentation de la leçon proposée

### 1.1 Question directrice

Comment le chemin identité d'un bloc résiduel modifie-t-il le Jacobien local, et pourquoi cette contribution peut-elle faciliter la propagation du gradient sans la garantir ?

La leçon ne doit pas refaire l'anatomie d'un bloc Transformer ni répéter l'intuition générale du chemin direct. Son apport distinct est une reconstruction mathématique de \(J=I+J_F\), puis une lecture prudente du produit de Jacobiennes à travers plusieurs blocs.

### 1.2 Intention pédagogique

Partir d'un bloc \(x_{l+1}=x_l+F_l(x_l)\). Calculer son Jacobien en appliquant la règle de dérivation d'une somme. Étendre ensuite la règle de chaîne à plusieurs blocs, en précisant que chaque Jacobien est évalué à l'état correspondant et que les matrices ne commutent pas en général.

Un témoin scalaire linéaire répété permet de comparer un réseau sans raccourci et un réseau résiduel. Il doit inclure des cas où le chemin identité améliore la magnitude du gradient, où il ne l'améliore pas, et où il l'annule. Le but est précisément de montrer que l'identité ajoute un chemin, pas une garantie de stabilité.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Bloc résiduel | \(x_{l+1}=x_l+F_l(x_l)\) | Qu'ajoute le raccourci à la transformation ? | Distinguer identité et branche transformée |
| 2. Jacobien local | \(J_l=I+J_{F_l}(x_l)\) | D'où vient le terme identité ? | Dériver le Jacobien de la somme |
| 3. Plusieurs blocs | Produit \(J_{L-1}\cdots J_0\) | Comment les dérivées se composent-elles ? | Appliquer la règle de chaîne sans supposer les matrices identiques ou commutatives |
| 4. Témoin scalaire | \(F(x)=ax\), facteurs \(a\) et \(1+a\) | Le raccourci empêche-t-il toujours la disparition du gradient ? | Comparer un cas favorable, un contre-exemple et un cas nul |
| 5. Réseau réel | Spectres, valeurs singulières, directions, non-linéarités, normalisation | Pourquoi le témoin ne suffit-il pas ? | Comprendre les limites du modèle scalaire |
| 6. Frontières | Architecture, calcul des gradients, optimisation | Que peut-on conclure sur l'entraînement ? | Ne pas transformer une identité algébrique en garantie de convergence |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept du registre ne décrit actuellement les connexions résiduelles ou le Jacobien d'un bloc. Ne pas créer de concept pour compléter artificiellement les métadonnées.

**Concepts mobilisés comme contexte :**
- `gradient` — la quantité dont la propagation est étudiée ;
- `training-loop` — contexte où les gradients sont calculés puis utilisés par l'optimiseur.

**Relations explicatives à préserver :**
- pour \(x_{l+1}=x_l+F_l(x_l)\), le Jacobien local est \(J_l=I+J_{F_l}(x_l)\) ;
- pour \(L\) blocs, \(J_{\mathrm{total}}=J_{L-1}\cdots J_1J_0=\partial x_L/\partial x_0\), les Jacobiennes étant évaluées aux états successifs ;
- avec la convention de gradients colonnes, la rétropropagation applique la transposée : si \(g_L=\nabla_{x_L}\mathcal L\), alors \(g_0=J_{\mathrm{total}}^{\mathsf T}g_L\) (et localement \(g_l=J_l^{\mathsf T}g_{l+1}\)). Le produit \(J_{\mathrm{total}}\) décrit la dérivée du passage avant ; sa transposée agit sur le gradient pendant le passage arrière ;
- en général, ces matrices dépendent de l'état et ne commutent pas ; il est incorrect de remplacer le produit par \((I+J_F)^L\) sans hypothèses supplémentaires ;
- le témoin scalaire linéaire \(F(x)=ax\), identique à chaque bloc, donne \(a^L\) sans raccourci et \((1+a)^L\) avec raccourci ;
- \(a=0.1\) donne \(0.1^L\to0\) sans raccourci et \(1.1^L\to\infty\) avec raccourci : disparition remplacée ici par amplification ;
- \(a=-0.9\) donne \(0.9^L\to0\) sans raccourci et \(0.1^L\to0\) avec raccourci : la disparition est plus rapide dans le modèle résiduel ;
- \(a=-1\) annule le Jacobien résiduel d'un bloc ;
- dans un réseau vectoriel réel, le comportement dépend des spectres et valeurs singulières, des directions, des non-linéarités, des normalisations et des états successifs ;
- le terme identité ajoute un chemin direct mais ne garantit ni gradients non nuls, ni gradients bornés, ni convergence.

### 1.5 Témoin mathématique de référence

Pour un bloc scalaire :
\[
y=x+F(x),\qquad F(x)=ax,
\]
donc
\[
y=(1+a)x,\qquad \frac{dy}{dx}=1+a.
\]

Sans raccourci, la dérivée locale est \(a\). Pour \(L\) blocs scalaires identiques, les facteurs sont respectivement \(a^L\) et \((1+a)^L\).

| \(a\) | Sans raccourci | Avec raccourci | Interprétation |
|---:|---:|---:|---|
| 0.1 | \(0.1^L\to0\) | \(1.1^L\to\infty\) | disparition remplacée par amplification |
| -0.9 | \(0.9^L\to0\) | \(0.1^L\to0\) | disparition plus rapide avec le raccourci |
| -1 | \((-1)^L\) | \(0^L\) pour \(L\geq1\) | Jacobien résiduel nul |

Les courbes éventuelles doivent montrer la magnitude des facteurs sur une échelle logarithmique et être explicitement légendées comme témoins algébriques synthétiques. Elles ne sont pas des mesures de gradients dans un Transformer entraîné.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette leçon proposée | Dérivation du Jacobien résiduel, produit de Jacobiennes, témoin scalaire et contre-exemples |
| `transformer` | Architecture générale et flux de calcul du GPT |
| `transformer-block-walkthrough` | Anatomie du bloc et placement Pre-LN |
| `contextualized-representations-advanced` | États contextualisés, flux résiduel et dépendances entre positions/couches |
| Practice à définir si la porte est conservée | Balayages paramétriques et expériences multi-blocs |

Ne pas redessiner le bloc Transformer ou le schéma Pre-LN déjà existants. Ne pas affirmer que les connexions résiduelles empêchent le vanishing gradient, garantissent la convergence ou rendent tout réseau profond entraînable.

### 1.7 Sources et limites de preuve

Les pages canoniques établissent déjà le contexte architectural. Le résultat distinct de cette proposition repose sur les identités de dérivation et la règle de chaîne. Les affirmations sur les réseaux profonds réels nécessitent des hypothèses ou résultats supplémentaires ; le témoin scalaire ne les remplace pas.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-11-residual-jacobian
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 11
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1676
    lesson_pages:
      - fr/residual-connections
      - en/residual-connections
    contextual_pages:
      - fr/transformer
      - en/transformer
      - fr/transformer-block-walkthrough
      - en/transformer-block-walkthrough
      - fr/contextualized-representations-advanced
      - en/contextualized-representations-advanced
  associated_concepts: []
  contextual_concepts:
    - gradient
    - training-loop
  tags:
    - type:page-model
    - topic:residual-jacobian
    - calendar:advent-2026
    - day:11
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- `model.status: in-progress` décrit le modèle ; le manifeste `page_status: create` reste une proposition et ne vaut pas décision éditoriale.
- Garder le produit de Jacobiennes évaluées aux états successifs ; ne pas le réduire à une puissance sans hypothèses.
- Distinguer facteur signé et magnitude du gradient.
- Conserver les trois témoins \(a=0.1\), \(a=-0.9\) et \(a=-1\).
- Ne pas présenter le raccourci comme une garantie contre vanishing/exploding gradients.
- Réutiliser les schémas architecturaux existants ; ne pas redessiner le bloc.
- Aucun concept ni lien du registre n'est créé par ce modèle.
- La création de la page Deepen reste soumise à l'arbitrage du propriétaire.
- Toute modification substantielle relève de #1676 ; la cohérence de la collection relève de #1513.
