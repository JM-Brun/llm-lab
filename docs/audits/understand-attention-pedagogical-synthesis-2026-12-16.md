# Audit pédagogique comparatif — parcours Understand : attention et calcul Transformer

**Date :** 2026-12-16  
**Périmètre :** parcours principal *Understand / Théorie*, étape `computation` de `data/guided-route.yml`.  
**Hors périmètre :** parcours Build, exercices, ateliers d'entraînement, implémentation et benchmark de performance.  
**Nature :** audit comparatif documentaire et éditorial ; ce n'est ni une évaluation des acquis d'apprenants ni un audit du rendu actuel dans tous les navigateurs.

## 1. Objet et méthode

LLM Lab vise une synthèse pédagogique évolutive des meilleures ressources disponibles. Pour vérifier cette ambition, la question n'est pas seulement de savoir si les notions sont présentes ou si les équations sont exactes. Il faut déterminer si le parcours sélectionne et articule les meilleures façons de faire comprendre chaque notion.

L'audit compare les pages canoniques avec des ressources pédagogiques externes en examinant :

1. le problème qui rend le concept nécessaire ;
2. l'intuition et le modèle mental proposés ;
3. la progression entre exemples, objets et formalisme ;
4. les visualisations et la continuité entre représentation individuelle et calcul matriciel ;
5. les prérequis, distinctions et limites d'interprétation ;
6. la place de la page dans la progression globale ;
7. les apports réellement nouveaux par rapport à ce que LLM Lab enseigne déjà.

Une source utile n'implique pas automatiquement une modification de page. Une répétition, une analogie séduisante mais fragile ou une simplification incompatible avec le modèle de référence ne justifie pas une intégration.

### Périmètre du parcours vérifié

La source canonique est `data/guided-route.yml`, étape `computation` :

| Ordre | Page Understand | Responsabilité pédagogique |
|---:|---|---|
| 1 | [Transformer](../../site/fr/transformer.qmd) | Situer le calcul dans le réseau et dans un bloc |
| 2 | [Q/K/V](../../site/fr/queries-keys-values.qmd) | Expliquer les trois projections, leur provenance et leurs rôles |
| 3 | [Scaled dot-product attention](../../site/fr/scaled-dot-product-attention.qmd) | Calculer les scores, les poids et l'agrégation |
| 4 | [Masque causal](../../site/fr/causal-masking.qmd) | Définir les positions accessibles et la contrainte autorégressive |

La séparation Understand / Build est intentionnelle et doit être préservée : la route théorique organise la compréhension conceptuelle ; Build suit les dépendances d'implémentation. Les exercices et ateliers ne sont pas utilisés ici comme substituts à une explication manquante.

## 2. État de la recherche déjà présente dans le dépôt

La recherche comparative sur Q/K/V est déjà substantielle. Il ne faut pas la recommencer ni créer un deuxième catalogue :

- [Collection de sources Q/K/V](../source-reviews/qkv-source-collection.md) : six tutoriels pédagogiques et une documentation complémentaire, avec leurs limites de scan ;
- [Matrice de couverture pédagogique Q/K/V](../source-syntheses/qkv-pedagogical-coverage-matrix-2026-11.md), revue le 2026-12-15 ;
- [Comparaison de quatre sources Q/K/V](../source-syntheses/qkv-four-source-comparison-2026-11.md) ;
- [Comparaison des graphes d'apprentissage Q/K/V](../source-reviews/qkv-learning-graph-comparison-2026-11.md) ;
- [Audit de positionnement de la page Q/K/V](../source-reviews/llm-lab-qkv-self-audit-2026-11.md).

Ces documents établissent déjà que les analogies de recherche/base de données, la distinction matching/payload, les projections apprises, les exemples linguistiques, les dimensions et les limites d'interprétation ont été étudiés. Le présent audit ne les duplique pas.

## 3. Ressources externes comparées

### 3.1 Grant Sanderson / 3Blue1Brown — Attention in Transformers, step-by-step

- [Leçon officielle](https://www.3blue1brown.com/lessons/attention/)
- [Vidéo](https://www.youtube.com/watch?v=eMlx5fFNoYc)
- Publiée le 2024-04-07.
- Périmètre effectivement consulté : adaptation textuelle de la leçon et structure des chapitres. Les images intégrées sont signalées dans la page, mais les images originales et les séquences animées n'ont pas fait l'objet d'une inspection image par image dans cet audit. Les droits de réutilisation ne sont pas établis.

**Apports pédagogiques observés dans le texte :**

- Partir de la limite des embeddings initiaux : un même token peut recevoir le même vecteur de base dans des contextes différents.
- Motiver l'attention par plusieurs exemples de désambiguïsation et de contextualisation.
- Introduire un scénario illustratif continu où des adjectifs peuvent enrichir la représentation d'un nom.
- Faire émerger Q comme question, K comme réponse potentielle, puis le produit scalaire comme mesure de compatibilité.
- Construire le motif d'attention avant d'introduire V et l'agrégation pondérée.
- Revenir ensuite à la représentation matricielle, au masquage, aux têtes multiples et aux blocs successifs.
- Préciser que le scénario grammatical est hypothétique et ne constitue pas une interprétation garantie du comportement d'une tête entraînée.

**Limites à ne pas importer sans précaution :**

- La leçon choisit une convention de vecteurs-colonnes et explicite que sa matrice d'attention est transposée par rapport à la convention de l'article original. LLM Lab utilise des représentations par lignes ; toute reprise de schéma ou d'équation doit donc être transposée et vérifiée.
- La séquence explicative simplifie certaines opérations de multi-head attention et la factorisation de la projection des valeurs. Ces détails ne doivent pas être recopiés dans la leçon de base sans contextualisation architecturale.
- Les exemples « adjectif vers nom » sont des scénarios explicatifs, pas des observations empiriques sur une tête réelle.

**Disposition :** référence forte pour la progression narrative et la construction de l'intuition. S'inspirer de l'ordre des questions et de la continuité de l'exemple, pas recopier ses conventions matricielles ou ses simplifications.

### 3.2 Jay Alammar — The Illustrated Transformer

- [Article original](https://jalammar.github.io/illustrated-transformer/)
- Périmètre consulté : sections textuelles sur l'auto-attention, les projections Q/K/V, le calcul position par position et le passage aux matrices. Les images originales n'ont pas été auditées au niveau des octets ni leurs droits établis.

**Apports pédagogiques observés :**

- Commencer par une requête individuelle et ses comparaisons avec plusieurs clés.
- Décomposer le calcul en opérations successives : score, mise à l'échelle, softmax, pondération des valeurs et somme.
- Passer ensuite du calcul par vecteurs à la formulation matricielle.
- Montrer que les dimensions des projections sont des choix d'architecture et non des égalités universelles.
- Donner une représentation concrète de la contribution pondérée des valeurs.

**Limites :**

- L'article historique présente l'architecture encodeur-décodeur de 2017 ; son vocabulaire et certains exemples ne doivent pas être transposés sans adaptation à un GPT décodeur seul.
- Les tailles 512 et 64 sont celles de l'exemple exposé, non des constantes générales.
- Certaines formulations intuitives de « focus » ou de « pertinence » doivent être accompagnées des réserves déjà présentes dans LLM Lab : les poids sont relatifs aux scores et ne prouvent ni pertinence sémantique ni causalité.

**Disposition :** référence particulièrement utile pour la transition vecteur individuel → matrice. Cette transition peut améliorer l'ordre d'exposition de la page d'attention sans ajouter une nouvelle page.

### 3.3 Harvard NLP — The Annotated Transformer

- [Article et code annotés](https://nlp.seas.harvard.edu/annotated-transformer/)
- Périmètre consulté : explication du masque du décodeur et extrait de la construction du masque triangulaire.

**Apport :** relier le masquage des positions futures au décalage des entrées/sorties, et montrer comment la règle de visibilité est matérialisée dans une matrice triangulaire.

**Limite :** ressource orientée implémentation et architecture de 2017 ; elle n'est pas à utiliser comme progression principale d'une leçon conceptuelle.

**Disposition :** référence de corroboration pour le lien masque causal / décalage de la cible. La page LLM Lab explique déjà ce lien plus explicitement.

### 3.4 Hugging Face Course — How do Transformers work?

- [Leçon](https://huggingface.co/docs/course/chapter1/4)
- Périmètre consulté : passage expliquant l'accès aux tokens précédents dans le décodeur et les usages possibles des masques.

**Apport :** distinguer le masque causal du masque qui écarte des tokens spéciaux ou de padding, dans le contexte des architectures encodeur-décodeur.

**Disposition :** corroboration utile, mais pas de nouvelle explication à ajouter : LLM Lab distingue déjà masque causal, padding, frontière de document et masque de loss.

### 3.5 Stanford CS224n — Scaled Dot-Product Attention

- [Support de cours, page 37](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1204/slides/cs224n-2020-lecture14-contextual-representations.pdf#page=37)
- Périmètre consulté : une diapositive sur la variance des produits scalaires et le facteur $\sqrt{d_k}$.

**Apport :** représentation compacte du problème de saturation du softmax et de la motivation du facteur d'échelle.

**Limite :** une diapositive ne constitue pas une explication complète des hypothèses statistiques. La page LLM Lab développe déjà les hypothèses, la dérivation et leurs limites.

**Disposition :** corroboration scientifique, pas un modèle de réécriture.

## 4. Comparaison page par page

### 4.1 Transformer — donner une carte sans pré-enseigner toutes les pages suivantes

**État constaté :** la page situe le GPT, la pile de blocs, l'attention, le MLP, les résidus et les logits. Elle préannonce aussi Q/K/V, les têtes multiples, le calcul parallèle à l'entraînement et le décodage séquentiel.

**Force pédagogique :** elle répond à la question « où se trouve l'attention dans le réseau ? » avant d'entrer dans ses opérations. Elle distingue le réseau complet, le bloc répété et la sous-couche d'attention.

**Point de vigilance :** la page présente déjà une équation de multi-head attention et les projections Q/K/V avant la leçon dédiée. C'est utile comme aperçu, mais le niveau de détail risque de brouiller la frontière entre orientation et explication approfondie.

**Décision :** conserver cette page comme carte du calcul. Vérifier lors d'une révision éditoriale que les détails de Q/K/V et de multi-head attention restent des aperçus avec renvoi explicite, sans concurrencer les leçons dédiées. Aucun nouveau contenu n'est justifié par les sources comparées.

### 4.2 Q/K/V — une base conceptuelle déjà robuste

**État constaté :** la page part du besoin de contexte, utilise un exemple de pronom, distingue Q/K de V, montre les trois projections depuis un état commun, explique pourquoi elles sont distinctes et apprises conjointement, précise les dimensions et distingue auto-attention et attention croisée.

**Forces :**

- La provenance de Q/K/V est explicite : l'état courant à l'entrée de la sous-couche, et non toujours l'embedding initial.
- Le texte distingue compatibilité/routage et contenu transmis.
- La page prévient les interprétations anthropomorphiques et les lectures abusives des poids.
- La responsabilité du calcul détaillé est confiée à la page suivante, évitant une duplication complète.

**Comparaison :**

- 3Blue1Brown apporte une construction narrative très progressive : situation à expliquer → requête → clés → compatibilité → valeurs.
- Jay Alammar apporte une transition nette du calcul individuel vers les matrices.
- Les sources déjà présentes dans la collection Q/K/V couvrent déjà la plupart des analogies et distinctions fonctionnelles. Le dossier existant conclut qu'aucune nouvelle page ni aucun nouveau concept canonique ne sont nécessaires.

**Décision :** ne pas réécrire la page et ne pas ajouter une seconde analogie. Son contenu conceptuel est déjà suffisamment riche. L'amélioration potentielle est éditoriale : vérifier que le lecteur comprend bien pourquoi Q/K servent à calculer la pondération tandis que V fournit le contenu, avant de rencontrer les équations. L'exemple du pronom peut servir de fil rouge dans la page suivante au lieu d'introduire un nouveau contexte sans nécessité.

**Suivi déjà engagé :** la progression explicite d'une requête individuelle vers les matrices, ainsi que l'intégration raisonnée de 3Blue1Brown et Jay Alammar, sont déjà proposées dans le [PR #2375](https://github.com/JM-Brun/llm-lab/pull/2375). Le présent audit ne crée pas de deuxième modification concurrente de la page Q/K/V ; il documente le diagnostic et la place de cette amélioration dans la séquence.

### 4.3 Attention à produit scalaire — faire comprendre une requête avant la matrice complète

**État constaté :** la page distingue les scores bruts, la mise à l'échelle, le masque, les poids softmax et l'agrégation. Elle explicite les formes, l'axe du softmax, les hypothèses de la mise à l'échelle, un exemple numérique, les limites d'interprétation et la relation avec l'information mutuelle.

**Forces :**

- Rigueur mathématique supérieure aux présentations introductives.
- Distinction claire entre scores, poids et sortie.
- Exemple numérique suivi d'un lien vers le masque causal.
- Limites d'interprétation bien développées.
- La responsabilité du masque causal reste séparée.

**Écart pédagogique identifié :** le but déclaré est de calculer les poids d'une requête et d'agréger les valeurs, mais l'exposition commence rapidement par les matrices complètes $Q$, $K$, $V$ et les équations globales. Jay Alammar et 3Blue1Brown montrent l'intérêt d'expliquer d'abord une requête et ses clés candidates, puis de généraliser.

**Décision P1 :** envisager une réorganisation légère, sans supprimer les mathématiques :

1. prendre une requête $q_i$ ;
2. comparer cette requête à plusieurs clés $k_j$ ;
3. former les scores ;
4. mettre les scores à l'échelle et appliquer le masque éventuel ;
5. normaliser sur les clés accessibles ;
6. calculer $o_i=\sum_j a_{ij}v_j$ ;
7. généraliser à $S=QK^\top$ puis $O=AV$.

Le contenu actuel peut être conservé. La priorité est l'ordre de découverte, pas l'ajout d'une nouvelle démonstration ou d'un nouvel atelier.

### 4.4 Masque causal — bonne séparation conceptuelle, continuité à renforcer

**État constaté :** la page explique la motivation autorégressive, la règle $j\leq i$, le masque additif, le softmax sur les positions accessibles, la diagonale autorisée, le décalage des cibles, un exemple numérique avec une position future et la différence entre plusieurs types de masques.

**Forces :**

- La règle de visibilité est exprimée mathématiquement et visuellement.
- La page explique pourquoi la diagonale est autorisée.
- L'exemple contrefactuel montre que la valeur future ne contribue plus après masquage.
- Les masques causal, padding, frontière de document et loss ne sont pas confondus.
- L'invariance de préfixe donne une propriété conceptuelle claire.

**Comparaison :** 3Blue1Brown, Jay Alammar, Harvard NLP et Hugging Face fournissent des explications convergentes sur l'interdiction des positions futures. Ils n'apportent pas ici de distinction manquante par rapport à la page LLM Lab.

**Décision :** ne pas ajouter de nouvelle explication du masque. Le seul candidat d'amélioration est la continuité du scénario et des notations avec la page d'attention précédente.

## 5. Synthèse transversale : les améliorations réellement justifiées

| Priorité | Observation | Décision |
|---|---|---|
| P0 | La recherche comparative Q/K/V existe déjà mais ses résultats doivent guider explicitement les décisions éditoriales | Réutiliser les dossiers existants, ne pas refaire les scans |
| P1 | La page d'attention peut partir d'une requête individuelle avant de généraliser aux matrices | Réordonner l'explication, conserver les équations |
| P1 | Les exemples et notations changent entre Q/K/V, attention et masque | Étudier un fil rouge commun et expliciter les changements d'exemple quand ils sont utiles |
| P1 | La page Transformer préannonce certains détails approfondis | Vérifier le niveau de détail et clarifier les renvois vers les leçons propriétaires |
| P2 | 3Blue1Brown offre un candidat important pour une référence visuelle externe | Formaliser séparément sa revue de source avant de l'ajouter à la collection ou de réutiliser ses médias |
| P2 | Les ressources Harvard/Hugging Face/Stanford corroborent des points précis mais ne remplacent pas les pages | Les garder comme références, sans créer de nouvelles leçons |

### Fil rouge proposé

Un fil rouge ne signifie pas répéter le même exemple dans chaque page. Il s'agit de conserver les mêmes objets quand ils permettent de comprendre les transitions :

- **Transformer :** une position possède un état d'entrée dans le bloc.
- **Q/K/V :** cette position produit une requête ; les positions accessibles produisent des clés et des valeurs.
- **Attention :** la requête est comparée aux clés ; les poids calculés combinent les valeurs.
- **Masque causal :** certaines clés sont exclues parce qu'elles appartiennent au futur.

Le contexte d'Astérix et du pronom « lui » est déjà introduit dans la page Q/K/V. Il peut être repris comme illustration de continuité, mais il ne faut pas prétendre que le mécanisme réalise nécessairement une résolution de coréférence interprétable. Les exemples numériques restent utiles pour isoler les opérations mathématiques ; ils doivent être présentés comme tels.

## 6. Principes éditoriaux à généraliser au parcours Understand

Pour chaque page principale, l'audit comparatif doit répondre aux questions suivantes :

1. **Motivation :** quel problème rend cette notion nécessaire ?
2. **Intuition :** quel modèle mental aide sans induire en erreur ?
3. **Progression :** l'explication part-elle d'un cas compréhensible avant de généraliser ?
4. **Visualisation :** les objets, transformations et relations sont-ils visibles ?
5. **Formalisation :** les équations arrivent-elles au moment où elles répondent à une question ?
6. **Précision :** hypothèses, conventions, variantes et limites sont-elles explicites ?
7. **Articulation :** la page reprend-elle les acquis antérieurs et prépare-t-elle la suivante ?
8. **Différenciation :** les détails sont-ils au bon endroit entre Understand, Deepen et Practice ?
9. **Valeur ajoutée :** l'intégration améliore-t-elle réellement la compréhension par rapport au contenu existant ?

Chaque apport externe reçoit une disposition explicite : intégrer, intégrer par référence, déjà couvert, différer, rejeter ou conserver comme ressource facultative. Une ressource ne doit pas être intégrée simplement parce qu'elle est réputée excellente.

## 7. Limites de preuve

- Cet audit est une lecture documentaire des pages sources du dépôt sur `main`, pas une vérification complète du rendu web FR/EN.
- Le texte adapté de 3Blue1Brown a été consulté ; ses animations et médias n'ont pas été inspectés image par image.
- Les illustrations de Jay Alammar n'ont pas fait l'objet d'une inspection complète de leurs fichiers ni d'une vérification de droits.
- Les extraits consultés de Harvard, Hugging Face et Stanford ont des périmètres limités indiqués dans leurs sections.
- Aucun test avec des apprenants n'a été conduit. Les constats sur la charge cognitive ou la qualité de l'intuition sont des jugements éditoriaux argumentés, pas des résultats expérimentaux.
- Aucun contenu Build, exercice, atelier d'entraînement ou résultat de benchmark n'est évalué.

## 8. Références et artefacts propriétaires

### Ressources externes

- [3Blue1Brown — Attention in Transformers](https://www.3blue1brown.com/lessons/attention/)
- [3Blue1Brown — vidéo](https://www.youtube.com/watch?v=eMlx5fFNoYc)
- [Jay Alammar — The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- [Harvard NLP — The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/)
- [Hugging Face Course — How do Transformers work?](https://huggingface.co/docs/course/chapter1/4)
- [Stanford CS224n — Scaled Dot-Product Attention, slide 37](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1204/slides/cs224n-2020-lecture14-contextual-representations.pdf#page=37)
- [Vaswani et al. (2017) — Attention Is All You Need](https://arxiv.org/abs/1706.03762)

### Sources et décisions LLM Lab

- [Learning path](../learning-path.md)
- [Guided route](../../data/guided-route.yml)
- [Q/K/V source collection](../source-reviews/qkv-source-collection.md)
- [Q/K/V pedagogical coverage matrix](../source-syntheses/qkv-pedagogical-coverage-matrix-2026-11.md)
- [Q/K/V learning-graph comparison](../source-reviews/qkv-learning-graph-comparison-2026-11.md)
- [Canonical computational spine](../canonical-computational-spine.md)
- [Understand / Build boundary — issue #78](https://github.com/JM-Brun/llm-lab/issues/78)

**Conclusion :** sur cette première séquence, LLM Lab dispose déjà d'une base conceptuelle et scientifique solide. La valeur ajoutée recherchée ne viendra pas d'un ajout massif de contenu, mais d'une meilleure orchestration des explications : exemple individuel avant généralisation matricielle, fil rouge maîtrisé, frontières explicites entre aperçu et leçon propriétaire, et intégration sélective des apports externes. Le prochain audit doit poursuivre la même méthode sur l'étape suivante du parcours Understand, sans ouvrir de chantier Build ou d'exercices.
