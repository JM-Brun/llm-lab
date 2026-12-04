# Modélisation conceptuelle — Porte 04 : une direction dans les activations révèle-t-elle une idée ?

**Rôle :** modèle individuel de l’histoire du jour 04.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1668 — géométrie des représentations](https://github.com/JM-Brun/llm-lab/issues/1668).  
**Pages canoniques :** `site/{fr,en}/linearite-embeddings.qmd` et `site/{fr,en}/embedding-linearity.qmd`.

## 1. Content — représentation de l’histoire

### 1.1 Question directrice

Que peut-on réellement déduire de la géométrie des représentations vectorielles, et en particulier de la présence éventuelle d'une caractéristique dans une direction ?

La question n'est pas de décider si « le sens » possède une direction unique. Il faut distinguer trois affirmations : une caractéristique peut être représentée selon une structure linéaire ; elle peut être décodable par un probe linéaire ; le réseau peut effectivement l'utiliser dans son calcul. Ces affirmations demandent des preuves différentes.

### 1.2 Intention pédagogique

Partir d'une inférence tentante mais trop forte : si un probe linéaire prédit correctement une propriété à partir des activations, peut-on conclure que le modèle s'appuie sur cette propriété ? Faire reconstruire la distinction au moyen d'un exemple géométrique contrôlé, puis montrer pourquoi la transposition aux LLM exige des précautions supplémentaires.

Le fil narratif ne doit pas présenter XOR comme un modèle miniature de l'interprétabilité des LLM. XOR isole une propriété mathématique de la représentation ; les résultats sur les activations de modèles viennent ensuite, avec leurs protocoles et limites propres.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question à laquelle l'étape répond | Résultat cognitif attendu |
|---|---|---|---|
| 1. Inférence tentante | Activations, probe linéaire, prédiction sur données tenues à l'écart | Un probe performant révèle-t-il le calcul du réseau ? | Séparer observation de décodabilité et conclusion causale |
| 2. Trois affirmations | Représentation linéaire, accessibilité/décodabilité, utilisation fonctionnelle | Que signifie exactement « linéaire » ? | Employer chaque terme pour une affirmation précise |
| 3. Contre-exemple XOR | Quatre points, séparabilité, transformation de caractéristiques | Pourquoi le résultat dépend-il de l'espace de représentation ? | Reconstruire la transformation et le séparateur dans l'espace transformé |
| 4. Limites géométriques | Superposition, caractéristiques distribuées, géométries multidimensionnelles | Une caractéristique correspond-elle toujours à une direction isolée ? | Comprendre pourquoi une direction unique n'est pas une hypothèse universelle |
| 5. Contrôles des probes | Capacité et régularisation, baselines, tâches de contrôle, partitions | Que mesure réellement un probe ? | Décrire la portée du résultat sans attribuer un mécanisme non observé |
| 6. Qualité de la preuve | Généralisation hors distribution, incertitude, interventions contrôlées | Quelles preuves renforcent une interprétation ? | Distinguer décodabilité, robustesse et usage causal |

### 1.4 Noyau conceptuel et relations

**Concept canonique mobilisé comme contexte, et non comme ressource associée :** `contextualized-representation` décrit l'état vectoriel associé à une occurrence de token ; il aide donc à situer les activations étudiées. Il ne représente toutefois ni l'hypothèse de représentation linéaire, ni la décodabilité, ni l'usage fonctionnel comme concepts distincts. Le modèle le référence dans `contextual_concepts`, tandis que `associated_concepts` reste vide : la page étudie la géométrie et l'interprétation d'activations, sans définir elle-même la représentation contextualisée. Aucun concept ni aucune relation ne sont créés.

**Pages de contexte, non propriétaires de cette histoire :**
- `embedding-space` — introduction à l'espace des embeddings et aux représentations vectorielles ;
- `cosine-similarity` — outil géométrique connexe, sans en faire une preuve de représentation linéaire ;
- `exercises-foundations` — exercices de distinction entre décodabilité linéaire et utilisation fonctionnelle.

**Relations explicatives à préserver :**
- Les activations analysées sont des états internes associés à un point d'extraction et à une couche déterminés. Le crosswalk les situe dans les états cachés contextualisés ; il faut préciser le point d'extraction pour distinguer les états initiaux, avant les blocs, des états transformés par les blocs.
- la séparabilité linéaire est relative à un espace de caractéristiques et à une représentation donnée ;
- la géométrie des directions dépend aussi du produit scalaire : un changement inversible de coordonnées préserve la séparabilité linéaire si le décodeur est transformé en conséquence, mais ne préserve généralement pas les angles ni les similarités cosinus ;
- XOR n'est pas séparable par une droite dans ses coordonnées d'entrée ; après ajout de la caractéristique produit, les points sont séparables dans l'espace transformé ;
- une transformation de caractéristiques change la représentation utilisée par le classifieur, pas la fonction XOR ni les étiquettes ;
- un probe linéaire performant établit une accessibilité selon son protocole, pas l'utilisation causale de la caractéristique par le réseau ;
- un probe qui échoue ne démontre pas l'absence d'information : la représentation peut être distribuée, superposée ou accessible par une transformation non linéaire ;
- les résultats dépendent de la couche, du point d'extraction, de la capacité et de la régularisation du probe, des contrôles, des partitions de données et de la distribution d'évaluation ;
- une preuve d'utilisation fonctionnelle demande des éléments supplémentaires, par exemple des interventions contrôlées ;
- une caractéristique peut avoir une géométrie multidimensionnelle ou non linéaire ; « une idée = une direction » n'est pas une loi générale.

### 1.5 Exemple mathématique à reconstruire

Pour $x_1,x_2\in\{0,1\}$, définir $y=x_1\oplus x_2$. Dans les coordonnées d'origine, les classes alternent aux quatre sommets du carré et ne sont pas séparables par une droite.

Introduire les caractéristiques transformées $u=x_1+x_2$ et $v=x_1x_2$.

Le score $s=u-2v$ et le seuil $s>0.5$ séparent les deux classes dans l'espace $(u,v)$. Les deux exemples positifs se retrouvent au même point $(1,0)$, tandis que les exemples négatifs sont $(0,0)$ et $(2,1).

Le script Python standard intégré à la page vérifie les quatre prédictions après transformation. Il ne constitue ni un entraînement de probe sur un LLM, ni une expérience d'interprétabilité.

La comparaison graphique est distribuée en deux figures indépendantes (`advent-xor-input-space.svg` et `advent-xor-feature-space.svg`) dans une grille responsive : côte à côte sur écran large, empilées sur mobile. Les deux SVG conservent titre, description et textes alternatifs explicites.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette histoire Deepen | Hypothèse de linéarité, distinction représentation/décodabilité/usage, XOR, superposition, limites des probes et de l'inférence causale |
| `embedding-space` | Définition générale des embeddings et de l'espace vectoriel |
| `cosine-similarity` | Similarité angulaire et outil géométrique, sans assimilation à une preuve d'encodage conceptuel |
| Practice | Exercices sur la séparation XOR et la distinction entre décodabilité et usage fonctionnel |
| Référentiels canoniques | Identifiants et relations dans `data/concepts.yml`, métadonnées des pages dans leurs fichiers Quarto |

Ne pas créer une seconde leçon de géométrie des embeddings ou une nouvelle entrée conceptuelle avant l'audit du registre. Le calendrier réutilise la page Deepen existante ; il ne crée ni une copie narrative ni un parcours de prérequis.

### 1.7 Sources et limites de preuve

- Park, Choe & Veitch (2024 ; prépublication 2023), *The Linear Representation Hypothesis and the Geometry of Large Language Models*, ICML 2024, PMLR 235 : formalisation de deux versions de l'hypothèse à partir de paires contrefactuelles et rôle du produit scalaire causal.
- Elhage et al. (2022), *Toy Models of Superposition* : modèles jouets et intuition sur la superposition.
- Hewitt & Liang (2019), *Designing and Interpreting Probes with Control Tasks* : sélectivité des probes et tâches de contrôle.
- Engels et al. (2025), *Not All Language Model Features Are One-Dimensionally Linear* : caractéristiques multidimensionnelles et géométries circulaires dans les cas étudiés.
- Tiblias et al. (2026), *Hypothesis-Driven Feature Manifold Analysis in LLMs via Supervised Multi-Dimensional Scaling*, TMLR : comparaison de géométries candidates, avec résultats principalement centrés sur le raisonnement temporel ; prépublication arXiv v1 intitulée *Shape Happens*.
- Barin-Pacela et al. (2026) : distinguer la version publiée PMLR et la version arXiv v2 avec corrigendum ; ne pas attribuer aux auteurs une explication causale qui a été révisée entre versions.

Les expériences de probe sur un LLM décrites dans la page restent des protocoles proposés, pas des expériences exécutées ou des résultats établis par cette porte. Les illustrations et affirmations empiriques doivent rester liées à leur source et à la version effectivement citée.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-04-linear-representation
  kind: page-conceptual-model
  version: 2
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 4
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1668
    lesson_pages:
      - fr/linearite-embeddings
      - en/embedding-linearity
    practice_pages:
      - fr/exercises-foundations
      - en/exercises-foundations
  associated_concepts: []
  contextual_concepts:
    - contextualized-representation
  contextual_pages:
    - fr/embedding-space
    - en/embedding-space
    - fr/cosine-similarity
    - en/cosine-similarity
  computational_graph:
    source: data/computational-graph.yml
    analyzed_nodes: [contextualized-hidden-states]
  related_models:
    computational_spine: docs/canonical-computational-spine.md
  tags:
    - type:page-model
    - topic:linear-representation
    - calendar:advent-2026
    - day:04
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- `model.status: in-progress` décrit la validation de ce modèle ; il ne remplace pas le statut de publication des pages FR/EN.
- Le niveau avancé des pages décrit la profondeur scientifique ; il ne crée aucun prérequis vers les portes précédentes.
- `contextualized-representation` est un concept de contexte, pas une association de ressource : la page étudie la géométrie et l'interprétation d'activations, elle ne définit pas la représentation contextualisée.
- Conserver `associated_concepts: []` tant qu'aucun concept canonique existant ne décrit précisément l'objet propre de cette page ; ne pas créer un concept de linéarité ou de probing uniquement pour remplir le champ.
- Le nœud `contextualized-hidden-states` situe les activations dans le calcul ; il n'est ni un prérequis pédagogique ni une nouvelle notion du registre.
- Conserver la séparation entre représentation linéaire, décodabilité linéaire et usage fonctionnel dans chaque langue.
- La visualisation XOR et le script valident un exemple mathématique jouet, pas une hypothèse sur un LLM.
- L'expérience de probing/généralisation reste une proposition tant qu'un protocole précis n'a pas été exécuté et documenté.
- Les contrôles de rendu, mobile, accessibilité, sources et interprétation éditoriale restent distincts ; aucune validation humaine ne doit être inférée d'une PR fusionnée ou de contrôles automatisés.
- Toute modification du récit relève de #1668 ; la cohérence entre portes relève de #1664 et #1513.
