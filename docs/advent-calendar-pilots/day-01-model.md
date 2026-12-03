# Modélisation conceptuelle — Porte 01 : loi de Zipf

**Rôle :** modèle individuel de l’histoire du jour 01.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1653 — histoire Zipf](https://github.com/JM-Brun/llm-lab/issues/1653).  
**Dossier de sources :** [day-01-source-dossier.md](day-01-source-dossier.md).

## 1. Content — représentation de l’histoire

### 1.1 Question directrice

Quelle forme mathématique décrit la décroissance des fréquences lexicales avec le rang, sur quelle plage l’approximation est-elle pertinente, et que permet réellement de conclure cet ajustement ?

Les corpus de démonstration FR et EN sont deux textes indépendants, pas deux traductions d'un même extrait ; leurs comptages locaux ne doivent donc pas être comparés comme une mesure de différences entre langues.

Cette question contient deux problèmes distincts :
1. **Décrire les observations :** comment construire une distribution à partir d’un texte, avec une unité de comptage et des conventions explicites ?
2. **Évaluer un modèle :** la décroissance observée des fréquences peut-elle être approximée par une loi de puissance, sur quelle plage et avec quelles limites ?

Le classement décroissant est une opération de construction. La loi de Zipf est une hypothèse descriptive supplémentaire sur la forme quantitative de la relation rang–fréquence. Un classement décroissant ne démontre donc pas une loi de Zipf.

### 1.2 Intention pédagogique

Partir d’un court texte à la première personne comme support de comptage, puis déplacer rapidement l’attention vers la question scientifique : le tri construit une courbe décroissante, mais ne démontre pas une loi de puissance. Le lecteur construit la distribution, distingue données et modèle, puis constate brièvement que les estimations publiées varient selon le corpus et la méthode ; les courbes reconstruites et leur analyse détaillée sont renvoyées vers l'approfondissement Zipf. Le corpus jouet rend visibles les choix de normalisation et de comptage ; il n’est pas représentatif du français ou de l’anglais.

Le lecteur doit comprendre ce que les données décrivent, comment le modèle les résume et ce qu’il ne permet pas d’inférer. L’histoire ne doit pas transformer une régularité empirique en loi universelle ni une description statistique en explication causale.

### 1.3 Progression argumentative

| Étape | Objets et notions | Question à laquelle l’étape répond | Résultat cognitif attendu |
|---|---|---|---|
| 1. Accroche | Texte, corpus, fréquence intuitive de « je » / « I » | Pourquoi compter ce texte ? | Comprendre que les répétitions peuvent être décrites |
| 2. Opérationnalisation | Normalisation, type lexical, occurrence lexicale, type de token et occurrence de token | Qu’est-ce qui est compté à chaque niveau ? | Distinguer formes, positions lexicales, IDs du vocabulaire et positions dans la séquence tokenisée |
| 3. Construction | Comptage, fréquence, classement, rang, ex æquo | Comment passe-t-on du texte au tableau ? | Construire et lire une distribution rang–fréquence |
| 4. Observation | Hapax, longue traîne, concentration des fréquences | Que montre la distribution ? | Identifier la coexistence de quelques formes fréquentes et de nombreuses formes rares |
| 5. Modèle | Loi de Zipf, `f(r) ∝ r^(-α)` | Quelle relation peut approximer les données ? | Distinguer le tri de l’hypothèse de puissance |
| 6. Paramètres | `C`, `α`, puis `β` dans Zipf–Mandelbrot | Que modifient les paramètres ? | Interpréter échelle, décroissance et correction des premiers rangs |
| 7. Lecture | Axes log–log, pente, résidus, estimation | Une droite apparente suffit-elle ? | Distinguer visualisation, ajustement et validation |
| 8. Mise en perspective empirique | Variabilité des estimations selon le corpus, l’unité et la méthode | Pourquoi un résultat publié ne se généralise-t-il pas automatiquement ? | Reconnaître la dépendance au corpus et savoir où consulter les comparaisons multilingues, les courbes et l’analyse de taille/stabilité |
| 9. Connexion LLM | Fréquence marginale, distribution des tokens, contexte, probabilité conditionnelle et règle de chaîne | Qu’est-ce que le modèle prédit réellement ? | Distinguer fréquence agrégée, probabilité du prochain token et probabilité d’une séquence multi-token |
| 10. Retour critique | Représentativité, causalité, diversité lexicale, limites | Que peut-on conclure ? | Formuler une conclusion circonscrite et défendable |

**Convention de rang à expliciter dans la page :** classement par fréquence décroissante avec rangs de compétition. En cas d’ex æquo, les formes partagent l’intervalle de positions correspondant et le rang suivant tient compte de toutes les formes déjà classées (par exemple, deux formes aux rangs 4–5 sont suivies du rang 6). Cette convention doit correspondre aux tableaux FR et EN ; elle ne doit pas être laissée à deviner.

### 1.4 Noyau conceptuel et relations

**Concepts canoniques explicitement associés à la page dans `data/concepts.yml` :**
- `word-frequency-distribution` — distribution empirique des occurrences de formes lexicales dans un corpus défini ;
- `zipf-law` — approximation empirique rang–fréquence, dépendante du corpus, de l’unité et de la méthode d’estimation ;
- `heaps-law` — régularité distincte décrivant la croissance du nombre de types avec le nombre d'occurrences, développée dans `heaps-law-deep-dive` ;
- `lexical-richness` — objet d'analyse portant sur la variété des formes lexicales et les protocoles de mesure, développé dans `lexical-richness-deep-dive` ;

**Autres objets mobilisés dans l’explication, sans exiger une carte dédiée :**
- corpus, convention de segmentation et normalisation ;
- type lexical, occurrence lexicale, type de token et occurrence de token ;
- fréquence, rang, ex æquo, hapax et longue traîne ;
- paramètres `C`, `α`, `β`, axes logarithmiques, pente et résidus ;
- fréquence marginale d’une forme, moyenne des probabilités conditionnelles sur les contextes, et distribution conditionnelle du prochain token ;
- relation théorique possible entre les exposants Zipf et Heaps sous échantillonnage aléatoire idéal, et contre-exemples montrant que cette relation n'est pas universelle ;
- rapport type-token (TTR), où *token* désigne une occurrence lexicale en linguistique de corpus et non un token de tokenizer ; son interprétation et sa dépendance à la longueur sont approfondies dans `lexical-richness-deep-dive`.

Ne pas créer une carte pour chaque paramètre, symbole ou terme si une définition locale suffit. Ne pas ajouter Zipf au graphe computationnel du Transformer.

**Relations conceptuelles établies dans le registre :**
- `zipf-law — approximates → word-frequency-distribution` ;
- `conditional-distribution — contrasts-with → word-frequency-distribution`.
- `heaps-law — contrasts-with → zipf-law` (ordre canonique du registre pour cette relation symétrique).
- `lexical-richness — contrasts-with → zipf-law` : la variété du vocabulaire et la distribution rang–fréquence sont deux objets distincts ; une courbe de Zipf ne mesure pas directement la richesse lexicale.

Ces relations décrivent une approximation statistique et une distinction entre objets probabilistes. Elles ne définissent pas un ordre de prérequis.

**Relations explicatives à préserver dans le récit :**
- les conventions de segmentation et de normalisation déterminent les unités observées ;
- les occurrences produisent les fréquences ; le tri de ces fréquences attribue les rangs ;
- la loi de Zipf approxime la relation rang–fréquence, sans être garantie par le tri ;
- Zipf–Mandelbrot ajoute un décalage qui peut améliorer certains ajustements, sans être universellement préférable ;
- la fréquence marginale est une agrégation sur les contextes, tandis que le modèle estime `pθ(x_t | x_<t)` pour un préfixe donné ;
- si un mot est encodé par plusieurs tokens, sa probabilité conditionnelle est le produit des probabilités successives selon la règle de chaîne ;
- la tokenisation transforme les unités observées et définit une distribution différente ;
- la correspondance entre types lexicaux et types de tokens n'est pas nécessairement bijective : un type lexical peut produire plusieurs IDs, et un même ID de sous-mot peut être partagé par plusieurs types lexicaux ; au niveau des occurrences, une occurrence lexicale produit une ou plusieurs positions de tokens.

### 1.5 Résultat attendu pour le lecteur

À la fin de l’histoire, le lecteur doit pouvoir :
- expliquer pourquoi une distribution de fréquences dépend du texte et des conventions de comptage ;
- distinguer type lexical, occurrence lexicale, type de token et occurrence de token, et expliquer quand leurs comptages coïncident ou divergent ;
- lire un rang, une fréquence, un ex æquo et une longue traîne ;
- expliquer la loi de Zipf comme approximation rang–fréquence ;
- interpréter le rôle de `C` et `α`, et situer le rôle de `β` sans confondre les modèles ;
- comprendre ce qu’un graphique log–log suggère et ce qu’il ne prouve pas ;
- reconnaître que les estimations publiées dépendent du corpus, de l'unité et de la méthode ; consulter l'approfondissement pour les courbes reconstruites et les diagnostics de taille/stabilité ;
- distinguer fréquence marginale de corpus et probabilité conditionnelle d’un LLM ;
- expliquer pourquoi l’exposant de Zipf peut dépendre de l’échantillon et de la méthode sans converger vers une constante universelle ;
- distinguer la question rang–fréquence de Zipf de la croissance du vocabulaire décrite par Heaps ;
- expliquer pourquoi une courbe de Zipf ne mesure pas directement la richesse lexicale et pourquoi le TTR dépend de la longueur.

### 1.6 Frontières éditoriales

| Destination | Contenu |
|---|---|
| Cette histoire Deepen | Corpus jouet, distinction des unités lexicales et tokenizer, distribution rang–fréquence, interprétation de l’exposant, lecture log–log, brève mise en garde sur la dépendance des estimations, fréquence marginale et prédiction conditionnelle |
| Deepen complémentaire | Zipf–Mandelbrot détaillée, données multilingues, effets de taille, stabilité des estimations, histoire et applications : `zipf-law-deep-dive` ; croissance du nombre de types, loi de Heaps et relation conditionnelle entre exposants : `heaps-law-deep-dive` ; distinction entre fréquence, taille du vocabulaire, richesse lexicale et dépendance du TTR à la longueur : `lexical-richness-deep-dive` |
| Practice | Exercices, estimation, comparaison de corpus, rééchantillonnage et analyse de discours : `exercises-zipf-law` |
| Référentiels canoniques | Définitions et relations dans `data/concepts.yml`, métadonnées des pages dans leurs fichiers Quarto |

L’exemple travaillé de l’histoire sert à enseigner une opération. Les questions de transfert, calculs à réaliser et expériences restent dans Practice.

### 1.7 Sources et traçabilité

- Le dossier source détaillé est [day-01-source-dossier.md](day-01-source-dossier.md).
- La figure multilingue et les comparaisons de paramètres sont désormais dans l’approfondissement empirique ; elles reconstruisent des courbes à partir de paramètres publiés et ne représentent pas des fréquences brutes. L’histoire principale conserve un renvoi bref ; les observations et ajustements de Koplenig (2018) restent dans le deep dive.
- Les reconstructions des ressources ingérées et la comparaison de leurs apports sont conservées dans [le dossier historique des modèles des portes 01–03](first-three-days-pedagogical-models.md), sous la section des ressources de la porte 01.
- Les extractions canoniques restent dans `data/extractions/<source-id>.yml`. Cette page ne les remplace pas et ne prétend pas reproduire le modèle des auteurs.
- La relecture novice est définie dans [day-01-novice-review.md](day-01-novice-review.md). Son protocole n’est pas une preuve de réussite tant qu’il n’a pas été exécuté et documenté.

## 2. Meta — métadonnées de la modélisation individuelle

Les valeurs qui décrivent la porte (titre, question, pages, statut éditorial, domaine et destinations) restent détenues par le manifeste. Ce bloc identifie la modélisation et ses références ; il ne crée pas un deuxième manifeste.

```yaml
model:
  id: advent-calendar-2026-day-01-zipf
  kind: page-conceptual-model
  version: 5
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 1
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1653
    lesson_pages:
      - fr/advent-calendar-story-day-01
      - en/advent-calendar-story-day-01
    practice_pages:
      - fr/exercises-zipf-law
      - en/exercises-zipf-law
  canonical_concepts:
    - word-frequency-distribution
    - zipf-law
    - heaps-law
    - lexical-richness
  empirical_evidence:
    - source: Lavi-Rotbain and Arnon (2023)
      use: reconstructed Zipf-Mandelbrot curves from published alpha/beta estimates; not raw observations
      page: fr/zipf-law-deep-dive#observations-multilingues
    - source: Koplenig (2018)
      use: comparison of observed rank-frequency distributions with Zipf and Zipf–Mandelbrot fits for two one-million-occurrence corpora
      page: fr/zipf-law-deep-dive#empirical-evaluation
  related_models:
    source_dossier: docs/advent-calendar-pilots/day-01-source-dossier.md
    source_synthesis: docs/advent-calendar-pilots/first-three-days-pedagogical-models.md
    novice_review: docs/advent-calendar-pilots/day-01-novice-review.md
  tags:
    - type:page-model
    - topic:zipfs-law
    - calendar:advent-2026
    - day:01
    - language:fr
    - status:in-progress
```

### 2.1 Règles de maintenance

- Mettre à jour ce modèle lorsque la question, le raisonnement, les concepts mobilisés, les frontières éditoriales ou les destinations changent.
- Mettre à jour les métadonnées uniquement à partir des propriétaires canoniques ; ne pas recopier le statut du manifeste comme preuve de validation.
- Toute nouvelle relation conceptuelle doit être justifiée dans `data/concepts.yml`, avec un type déjà défini et une rationale lorsque le registre l’exige.
- Une modification de contenu doit déclencher les validations pertinentes dans #1653 ; une modification de la cohérence des 24 portes relève de #1513.
