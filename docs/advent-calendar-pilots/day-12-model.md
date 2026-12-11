# Modélisation conceptuelle — Porte 12 : que stabilisent LayerNorm et RMSNorm ?

**Rôle :** modèle individuel Content / Meta de la proposition de leçon Deepen du jour 12.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1677 — normalisation](https://github.com/JM-Brun/llm-lab/issues/1677).  
**Destination proposée FR/EN :** `site/{fr,en}/normalization-and-conditioning.qmd` (absente de `main`).  
**Page de contexte :** `contextualized-representations-advanced` FR/EN.

## 1. Content — représentation de la leçon proposée

### 1.1 Question directrice

Quelles propriétés algébriques distinguent LayerNorm et RMSNorm, et pourquoi ces propriétés ne suffisent-elles pas à garantir une amélioration universelle de l'optimisation ?

La leçon doit reconstruire les deux opérateurs sur un même vecteur, préciser l'axe normalisé, les paramètres affines et le rôle de \(\epsilon\), puis démontrer leurs invariances respectives. Elle ne doit pas confondre ces identités avec des affirmations empiriques sur le conditionnement, les gradients ou la convergence.

### 1.2 Intention pédagogique

Partir d'un vecteur de quatre composantes correspondant à l'axe de caractéristiques d'une position. Calculer LayerNorm et RMSNorm avec gain égal à 1, biais égal à 0 et \(\epsilon=0\) pour rendre les invariances d'échelle exactes. Comparer ensuite les transformations \(x+c\mathbf 1\) et \(ax\), puis réintroduire \(\epsilon>0\) pour préciser ce qui reste exact et ce qui ne l'est plus.

La distinction centrale est la suivante :
- LayerNorm centre le vecteur et le normalise par son écart-type ;
- RMSNorm ne centre pas le vecteur et le normalise par sa racine quadratique moyenne ;
- LayerNorm est exactement invariante par translation même avec \(\epsilon>0\) ;
- l'invariance d'échelle positive des deux opérateurs est exacte seulement pour \(\epsilon=0\).

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Axe et vecteur | Vecteur d'activation, dimension \(d_{\mathrm{model}}\), moyenne, second moment | Que normalise-t-on exactement ? | Expliciter l'axe et la convention de variance |
| 2. LayerNorm | Centrage, variance de population, \(\epsilon\), gain et biais | Quelle transformation est appliquée ? | Reconstruire l'opérateur complet |
| 3. RMSNorm | Second moment, RMS, \(\epsilon\), gain | Que change l'absence de centrage ? | Distinguer moyenne nulle et RMS unitaire |
| 4. Exemple commun | \(x=(1,2,3,4)\) | Quels résultats obtient-on numériquement ? | Calculer les deux sorties |
| 5. Invariances | Translation et homothétie positive | Quelles transformations laissent la sortie inchangée ? | Démontrer les propriétés exactes de chaque opérateur |
| 6. Rôle de \(\epsilon\) | Dénominateur régularisé, invariance approchée | Que change le terme de stabilité numérique ? | Séparer \(\epsilon=0\) de \(\epsilon>0\) |
| 7. Portée | Conditionnement, gradients, convergence, Pre-LN/Post-LN | Ces propriétés garantissent-elles un meilleur entraînement ? | Distinguer algèbre des opérateurs et résultats empiriques |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept du registre ne décrit actuellement LayerNorm, RMSNorm ou leurs invariances. Ne pas créer de concept pour compléter artificiellement les métadonnées.

**Concepts mobilisés comme contexte :** la page avancée sur les représentations contextualisées situe déjà LayerNorm/RMSNorm et leur placement Pre-LN/Post-LN dans le bloc Transformer. Aucun identifiant canonique distinct n'est forcé dans le crosswalk.

**Relations explicatives à préserver :**
- pour un vecteur \(x\in\mathbb R^d\), \(\mu(x)=\frac1d\sum_i x_i\) et \(v(x)=\frac1d\sum_i(x_i-\mu(x))^2\) ;
- \(LN_\epsilon(x)=\frac{x-\mu(x)\mathbf1}{\sqrt{v(x)+\epsilon}}\), avant application éventuelle du gain et du biais appris ;
- \(RMS_\epsilon(x)=\frac{x}{\sqrt{\frac1d\sum_i x_i^2+\epsilon}}\), avant application éventuelle du gain appris ;
- LayerNorm est invariante par translation \(x\mapsto x+c\mathbf1\), même pour \(\epsilon>0\), car la moyenne se translate et la variance centrée reste inchangée ;
- RMSNorm n'est pas généralement invariante par translation, car le second moment moyen change ;
- pour \(\epsilon=0\), les deux opérateurs sont invariants par homothétie positive \(x\mapsto ax\), \(a>0\), sous réserve que les dénominateurs soient définis : \(v(x)>0\) pour LayerNorm et \(m(x)>0\) pour RMSNorm ;
- pour \(\epsilon>0\), cette invariance d'échelle exacte est rompue ; après simplification par \(a\), le dénominateur fait intervenir \(\epsilon/a^2\) ;
- une homothétie négative inverse le signe de la sortie même dans le cas idéal \(\epsilon=0\) ;
- avec \(\epsilon>0\), le RMS de la sortie RMSNorm vaut \(\sqrt{m/(m+\epsilon)}\), avec \(m=\operatorname{mean}(x^2)\), et non exactement 1 ;
- les invariances algébriques ne prouvent pas à elles seules une amélioration universelle du conditionnement, des gradients ou de la convergence ;
- le choix de l'opérateur et son placement Pre-LN/Post-LN sont deux questions distinctes.

### 1.5 Exemple numérique de référence

Convention : normalisation sur les quatre composantes, variance de population, gain égal à 1, biais égal à 0 et \(\epsilon=0\).

Pour \(x=(1,2,3,4)\) :
\[
\mu(x)=2.5,\qquad v(x)=1.25.
\]

LayerNorm :
\[
LN(x)=\frac{x-2.5}{\sqrt{1.25}}
\approx(-1.3416,-0.4472,0.4472,1.3416).
\]

RMSNorm :
\[
RMS(x)=\sqrt{\frac{1^2+2^2+3^2+4^2}{4}}
=\sqrt{7.5}\approx2.7386,
\]
\[
RMSNorm(x)=\frac{x}{RMS(x)}
\approx(0.3651,0.7303,1.0954,1.4606).
\]

Pour les transformations de contrôle déjà documentées, \(c=2\) et \(a=2\) :
- \(x+2\mathbf1=(3,4,5,6)\) laisse LayerNorm inchangée, mais modifie RMSNorm : \((0.6470,0.8627,1.0783,1.2940)\) ;
- \(2x=(2,4,6,8)\) laisse les deux sorties inchangées dans le cas idéal \(\epsilon=0\).

Ces valeurs illustrent les invariances exactes dans la convention annoncée. Elles ne doivent pas être réinterprétées comme des mesures de conditionnement ou d'entraînement.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette leçon proposée | Formules LayerNorm/RMSNorm, axe, paramètres affines, \(\epsilon\), exemple commun et invariances |
| `contextualized-representations-advanced` | Contexte du bloc Transformer et placement Pre-LN/Post-LN |
| Porte 11 / #1676 | Chemin résiduel, Jacobien \(I+J_F\) et propagation du gradient |
| Practice à définir si la porte est conservée | Balayages de paramètres et expériences étendues, distincts des identités algébriques |

Ne pas redessiner le bloc Transformer ni refaire l'explication Pre-LN/Post-LN. Ne pas présenter l'invariance de l'opérateur comme une garantie de convergence ou de meilleur conditionnement.

### 1.7 Sources et limites de preuve

- Ba, Kiros et Hinton (2016), *Layer Normalization*.
- Zhang et Sennrich (2019), *Root Mean Square Layer Normalization*.
- Xiong et al. (2020), *On Layer Normalization in the Transformer Architecture* — référence pour le placement Pre-LN/Post-LN, à distinguer du choix de l'opérateur.

Les calculs de référence sont algébriques et utilisent \(\epsilon=0\). Les effets de \(\epsilon>0\), les paramètres affines et les conventions d'implémentation doivent rester explicites. Les affirmations empiriques sur le conditionnement et la convergence demandent des preuves distinctes.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-12-normalization-invariances
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 12
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1677
    lesson_pages:
      - fr/normalization-and-conditioning
      - en/normalization-and-conditioning
    contextual_pages:
      - fr/contextualized-representations-advanced
      - en/contextualized-representations-advanced
  associated_concepts: []
  contextual_concepts: []
  tags:
    - type:page-model
    - topic:normalization-invariances
    - calendar:advent-2026
    - day:12
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- `model.status: in-progress` décrit le modèle ; le manifeste `page_status: create` reste une proposition et ne vaut pas décision éditoriale.
- Garder le même vecteur, les mêmes conventions et les mêmes valeurs en FR/EN.
- Expliciter l'axe normalisé, la variance de population, les paramètres affines et \(\epsilon\).
- Maintenir l'invariance de translation de LayerNorm même pour \(\epsilon>0\).
- Ne présenter l'invariance d'échelle positive comme exacte que pour \(\epsilon=0\).
- Distinguer invariances algébriques et effets empiriques sur le conditionnement, les gradients et la convergence.
- Distinguer choix de l'opérateur et placement Pre-LN/Post-LN.
- Aucun concept ni lien du registre n'est créé par ce modèle.
- La création de la page Deepen reste soumise à l'arbitrage du propriétaire.
- Toute modification substantielle relève de #1677 ; la cohérence de la collection relève de #1513.
