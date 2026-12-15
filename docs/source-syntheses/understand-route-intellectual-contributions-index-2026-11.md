# Issue #1739 — matrice consolidée des contributions du parcours Understand

**Date de consolidation :** 2026-11-27  
**Périmètre :** leçons canoniques du parcours principal définies par `data/guided-route.yml`, une ligne par sujet bilingue. Les dossiers de lots et pilotes restent les preuves détaillées ; ce document est leur index de couverture, pas un registre de connaissances supplémentaire.

## 1. Matrice de couverture page par page

| Étape canonique | Leçon FR / EN | Apports distinctifs à préserver | Preuve détaillée / état de l'audit source |
|---|---|---|---|
| Orientation | `llm-overview` | Une distribution prédictive commune à trois usages ; distinction LLM / Transformer / GPT ; axes indépendants architecture, apprentissage, utilisation ; poids ≠ base documentaire ; transfert non automatique. | [Audit panorama et entrée texte](understand-overview-text-input-intellectual-contributions-audit-2026-11.md), 2026-11-27 ; [destination evidence batch 2](understand-destination-evidence-batch-2-2026-11.md#overview). |
| Entrée texte | `text-data` | Token ≠ mot ; ID local au vocabulaire et non quantitatif ; contrat tokenizer–poids couvrant vocabulaire et conventions ; exemples de segmentation/Unicode ; longueur de tokens ≠ qualité linguistique ; prompt encoding ≠ préparation du corpus. | [Audit panorama et entrée texte](understand-overview-text-input-intellectual-contributions-audit-2026-11.md), 2026-11-27 ; [destination evidence batch 2](understand-destination-evidence-batch-2-2026-11.md#text-data). |
| Représentations | `embedding-space` | Lookup d'une ligne par ID ; égalité des occurrences répétées à table fixée ; invariance sous renumérotation cohérente des IDs et des lignes ; limites d'interprétation géométrique. | [Pilote embeddings et matrice des destinations](embedding-space-intellectual-contributions-pilot-2026-11.md) (PR #1794). L'invariance de renumérotation est développée dans le contrat tokenizer–modèle, Practice et la fiche de révision, pas dans la leçon core. |
| Représentations | `positional-encoding` | Taxonomie par point d'insertion (entrée, score/valeurs, biais, rotations Q/K) ; information positionnelle ≠ visibilité causale ; computabilité d'un encodage ≠ généralisation en longueur. | [Audit représentations](understand-representations-intellectual-contributions-audit-2026-11.md), 2026-11-27 ; [destination evidence batch 2](understand-destination-evidence-batch-2-2026-11.md#positional-encoding). |
| Représentations | `contextualized-representations` | Même ID et même embedding initial, mais états cachés dépendants du préfixe ; frontière causale sur le futur ; contextualisation ≠ géométrie sémantique propre ou interprétation garantie d'une tête. | [Audit représentations](understand-representations-intellectual-contributions-audit-2026-11.md), 2026-11-27 ; [destination evidence batch 2](understand-destination-evidence-batch-2-2026-11.md#contextualized-representations). |
| Calcul | `transformer` | Distinguer réseau et boucle de génération ; attention inter-position et MLP position-wise ; entraînement parallèle et génération séquentielle ; profondeur/largeur sans prédiction directe des performances. | [Matrice de destinations FR/EN](understand-destination-evidence-batch-3-2026-11.md#transformer), 2026-11-28 ; [journal d'audit](../page-audit-inventory.md#2026-11-26-main-understand-route--transformer-block-qkv-and-causal-attention). |
| Calcul | `queries-keys-values` | Q/K déterminent les compatibilités ; V transporte le contenu agrégé ; projections calculées à l'intérieur de chaque bloc à partir de ses états d'entrée ; distinction self-attention/cross-attention ; RoPE après projection Q/K. | [Matrice de contributions et destinations Q/K/V](qkv-four-source-comparison-2026-11.md) (PR #1794), [pilote Q/K/V #1739](https://github.com/JM-Brun/llm-lab/pull/1740) et [journal d'audit](../page-audit-inventory.md#2026-11-26-main-understand-route--transformer-block-qkv-and-causal-attention). |
| Calcul | `scaled-dot-product-attention` | Séparer scores, scaling, masque, softmax sur les positions de clés et agrégation de V ; distinguer softmax d'attention et softmax vocabulaire ; poids ≠ pertinence sémantique ni attribution causale. | [Pilote pédagogique attention et matrice des destinations](scaled-dot-product-attention-learning-page-pilot-2026-11.md) (PR #1794) et [journal d'audit](../page-audit-inventory.md#2026-11-26-main-understand-route--transformer-block-qkv-and-causal-attention). |
| Calcul | `causal-masking` | Définir les positions accessibles ; appliquer le masque avant softmax ; distinguer masques d'attention et de loss ; vérifier l'invariance de préfixe au niveau du modèle complet. | [Matrice de destinations FR/EN](understand-destination-evidence-batch-3-2026-11.md#causal-masking), 2026-11-28 ; [journal d'audit](../page-audit-inventory.md#2026-11-26-main-understand-route--transformer-block-qkv-and-causal-attention). |
| Prédiction | `logits` | Projection de l'état final vers une classe par token du vocabulaire ; logits ≠ probabilités ni vérité ; invariance par décalage commun ; axes batch/temps/vocabulaire. | [Journal d'audit — logits, probabilités et entropie](../page-audit-inventory.md#2026-11-26-main-understand-route--logits-probabilities-and-predictive-entropy), 2026-11-26 ; [preuves de destination — lot 4](understand-destination-evidence-batch-4-2026-11.md#logits). |
| Prédiction | `probabilites` / `probabilities` | Softmax sur l'axe vocabulaire ; normalisation ≠ calibration ni vérité ; distinguer softmax sur positions et sur tokens ; température/top-k/top-p relèvent de la politique de décodage, pas de la distribution brute. | [Journal d'audit — logits, probabilités et entropie](../page-audit-inventory.md#2026-11-26-main-understand-route--logits-probabilities-and-predictive-entropy), 2026-11-26 ; [preuves de destination — lot 4](understand-destination-evidence-batch-4-2026-11.md#probabilities). |
| Prédiction | `entropy` | Entropie prédictive sur toute la distribution ≠ surprisal d'une cible observée ≠ cross-entropy ; faible entropie ≠ vérité ou calibration. | [Journal d'audit — logits, probabilités et entropie](../page-audit-inventory.md#2026-11-26-main-understand-route--logits-probabilities-and-predictive-entropy), 2026-11-26 ; [preuves de destination — lot 4](understand-destination-evidence-batch-4-2026-11.md#entropy). |
| Inférence | `generation` | Forward pass → distribution ; décodage → sélection ; génération → boucle et arrêt ; choix local modifie le préfixe futur sans maximiser la vraisemblance globale ; paramètres fixes ; prefill/decode/KV cache situés comme phases/optimisations. | [Audit génération, scoring et apprentissage](understand-generation-scoring-training-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 5](understand-destination-evidence-batch-5-2026-11.md#generation). |
| Usage du contexte | `in-context-learning` | Adaptation conditionnée par les démonstrations à paramètres fixes ; portée du terme ICL variable selon les travaux ; ICL ≠ fine-tuning ni RAG ; imitation de format ≠ généralisation ; induction heads = mécanisme partiel, non universel. | [Audit contexte](understand-context-use-intellectual-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 6](understand-destination-evidence-batch-6-2026-11.md#in-context-learning). |
| Usage du contexte | `context-engineering` | Trois niveaux : informations disponibles au système, séquence transmise/fenêtre, positions accessibles ; stocké/récupéré ≠ transmis ; fenêtre plus grande ≠ meilleure réponse ; provenance et injection indirecte ; sélection/organisation/sécurité/évaluation. | [Audit contexte](understand-context-use-intellectual-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 6](understand-destination-evidence-batch-6-2026-11.md#context-engineering). |
| Scoring | `vraisemblance` / `likelihood` | Factorisation autorégressive sur préfixes de référence sans hypothèse d'indépendance ; scoring ≠ sélection ; greedy local ≠ maximum de vraisemblance de séquence ; perplexité dépend du tokenizer, corpus et agrégation. | [Audit génération, scoring et apprentissage](understand-generation-scoring-training-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 7](understand-destination-evidence-batch-7-2026-11.md#likelihood). |
| Scoring | `cross-entropy` | NLL d'une cible one-hot ; coût d'une prédiction confiante mais erronée ; gradient local p−y ; cibles souples et lien KL dans Deepen ; stabilité numérique et contrats d'API bornés. | [Pilote cross-entropy et matrice des destinations](cross-entropy-intellectual-contributions-pilot-2026-11.md) (PR #1794). |
| Apprentissage | `loss` | Indexation par position cible et décalage ; erreur d'alignement pouvant produire une loss plausible pour la mauvaise tâche ; teacher forcing comme conditionnement ; masque de loss ≠ masque d'attention ; réduction et dénominateur explicités. | [Audit génération, scoring et apprentissage](understand-generation-scoring-training-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 7](understand-destination-evidence-batch-7-2026-11.md#loss). |
| Apprentissage | `gradients` | Gradient logits p−y ; règle de chaîne ; gradient ≠ update ; après update, nouvelle passe avant ; position exclue comme cible peut encore transmettre un gradient indirect via clés/valeurs d'une position supervisée. | [Audit génération, scoring et apprentissage](understand-generation-scoring-training-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 7](understand-destination-evidence-batch-7-2026-11.md#gradients). |
| Apprentissage | `training-loop` | Seule l'étape de l'optimiseur modifie les paramètres ; distinguer gradient, optimiseur et taux d'apprentissage ; validation à paramètres fixes sans update ; une étape stochastique ne garantit pas une baisse de loss. | [Audit génération, scoring et apprentissage](understand-generation-scoring-training-contributions-audit-2026-11.md), 2026-11-27 ; [preuves de destination — lot 7](understand-destination-evidence-batch-7-2026-11.md#training-loop). |

## Page-pont de représentation — hors décompte des leçons canoniques

`language-representation` est référencée dans `data/guided-route.yml` comme page de prévisualisation (`visit: preview`) pour les concepts token, token ID, token embedding et contextualized representation. Elle relie le contrat d'entrée symbolique aux représentations apprises, mais ne constitue pas une étape autonome supplémentaire parmi les 20 leçons requises.

Ses apports distinctifs sont documentés dans l'[audit du panorama, de l'entrée texte et de la représentation](understand-overview-text-input-intellectual-contributions-audit-2026-11.md#23-page-pont-de-representation-du-langage--fren). Ils doivent être conservés lors d'une refonte sans modifier artificiellement le décompte 20/20 ni créer un nouveau concept ou une nouvelle étape de route.

## 2. Ce que cette matrice signifie — et ne signifie pas

- **Couverture source :** chaque sujet canonique du parcours Understand est associé à une contribution identifiée et à une preuve d'audit ou un pilote. Pour les lots 2026-11-27, les sources FR/EN ont été relues individuellement ; pour les lots antérieurs, les dossiers datés cités sont la preuve de référence.
- **Pas de certification de rendu :** plusieurs audits sont source-only. Aucun statut « validé » ne doit être déduit de la seule présence d'un dossier ou d'un workflow CI.
- **Pas de quota :** deux ou trois apports sont une cible indicative. La matrice consigne les contributions réellement présentes ; elle n'invente pas une idée supplémentaire pour chaque page.
- **Pas de duplication :** les dossiers détaillés conservent preuves, localisations, limites et décisions. Cette matrice sert à l'orientation et à vérifier la couverture, pas à remplacer les extractions ou le graphe.
- **Traçabilité des destinations :** vingt leçons sur vingt disposent maintenant d'une matrice de destination FR/EN avec source/contribution, claim, ancre et preuve de présence : `llm-overview`, `text-data`, `embedding-space`, `positional-encoding`, `contextualized-representations`, `transformer`, `queries-keys-values`, `scaled-dot-product-attention`, `causal-masking`, `cross-entropy`, `logits`, `probabilites` / `probabilities`, `entropy`, `generation`, `in-context-learning`, `context-engineering`, `vraisemblance` / `likelihood`, `loss`, `gradients` et `training-loop`. Les quatre familles de la première vague ont été couvertes par PR #1794 ; quatre pages sont documentées dans [le lot 2](understand-destination-evidence-batch-2-2026-11.md), `transformer` / `causal-masking` dans [le lot 3](understand-destination-evidence-batch-3-2026-11.md), `logits`, `probabilites` / `probabilities`, `entropy` dans [le lot 4](understand-destination-evidence-batch-4-2026-11.md), `generation` dans [le lot 5](understand-destination-evidence-batch-5-2026-11.md), `in-context-learning` et `context-engineering` dans [le lot 6](understand-destination-evidence-batch-6-2026-11.md), et les quatre pages de scoring/apprentissage dans [le lot 7](understand-destination-evidence-batch-7-2026-11.md). La traçabilité source → claim → destination couvre désormais les 20 leçons ; le contrôle 20/20 ci-dessous porte toujours uniquement sur l'identité des pages et ne certifie pas le rendu, l'accessibilité ou l'efficacité pédagogique.

## 3. Contrat de modélisation retenu

Les représentations existantes répondent à des questions distinctes et doivent rester séparées :

| Représentation | Ce qu'elle décrit | Rôle dans l'audit |
|---|---|---|
| `data/sources.yml` et `data/extractions/<source-id>.yml` | Identité des sources et contributions atomiques avec preuves/localisateurs, concepts, appréciations et décisions d'usage. | Traçabilité des idées dérivées de sources ; une extraction ne doit pas être confondue avec l'apport éditorial final d'une page. |
| Dossiers `docs/source-syntheses/` et journal `docs/page-audit-inventory.md` | Comparaison, synthèse éditoriale, choix de placement et conservation des apports par page ou groupe. | Localisation de l'inventaire de contributions et justification des décisions. |
| `data/concepts.yml` | Entités scientifiques canoniques, indépendantes de la langue, et leurs ressources/relations. | Relier les idées aux concepts sans créer un concept par contribution éditoriale. |
| `data/computational-graph.yml` | Opérations, données, contraintes, modes et boucles de calcul. | Vérifier la justesse computationnelle ; ne pas y stocker des qualités éditoriales. |
| `data/guided-route.yml` | Ordre et objectifs pédagogiques, branches et contrats de leçons. | Vérifier la progression et les usages de la distribution ; ne pas en faire le graphe de calcul. |
| `LLM-LAB-PAGE-MAP v1` | Scope, purpose, navigation, hiérarchie et associations d'une page publiée. | Définir la responsabilité pédagogique de la page ; ne pas ajouter un champ de contributions redondant. |

Le document architectural transmis avec cette tâche formule le même invariant : le graphe de connaissances décrit les relations, le graphe computationnel ce qui se calcule, et le parcours l'ordre d'apprentissage. Ils communiquent sans devenir interchangeables.

### Décision sur le schéma

**Ne pas ajouter de champ `intellectual_contributions` à `LLM-LAB-PAGE-MAP v1` à ce stade.** Les pilotes et les lots n'ont pas montré de besoin transversal justifiant une migration de toutes les pages. Un tel champ mélangerait contenu éditorial, provenance source et relations conceptuelles ; il risquerait de devenir une liste redondante avec `purpose`, les ressources de concepts et les extractions.

La limite actuelle est plutôt documentaire : l'identité des apports propres à une page doit être retrouvable dans les dossiers d'audit et, lorsque l'apport est dérivé d'une source, reliée aux extractions atomiques. Le présent index ferme la lacune de découverte sans créer un registre exécutable parallèle.

**Règle de conservation :** lors d'une refonte, ne supprimer ni déplacer un apport inventorié sans décision explicite, destination précise et vérification FR/EN. Une modification de `purpose` n'est pas une preuve que les apports distinctifs ont été préservés.

## 4. Vérifications restantes

1. **Rendu et accessibilité :** compléter les vérifications Quarto/browser, mobile, figures, formules, navigation, clavier et lecteur d'écran. Les audits source du 27 novembre ne les remplacent pas.
2. **Revue de chaque page dans le navigateur :** vérifier que les apports recensés sont réellement visibles, compréhensibles et non masqués par des accordéons ou une surcharge de premier écran.
3. **Traçabilité des contributions dérivées du projet :** si un apport résulte d'une démonstration, d'une conséquence mathématique ou d'une synthèse interne, le dossier doit le marquer `project-derived`, documenter ses prémisses et son raisonnement, puis vérifier sa destination ; ne pas inventer un item source.
4. **Maintenance :** toute création, scission, fusion ou refonte d'une leçon du parcours doit ajouter/mettre à jour sa ligne dans cette matrice et vérifier les destinations des apports déplacés.
5. **Périmètre :** les pages facultatives/deepen, les pages Build et les collections Practice ne sont pas toutes incluses dans la matrice Understand ; elles peuvent avoir leurs propres audits de contributions sans être artificiellement ajoutées au parcours canonique.

## 5. Références de méthode et de modèle

- [Issue #1739 — valeur ajoutée intellectuelle distinctive](https://github.com/JM-Brun/llm-lab/issues/1739)
- [Contrat des métadonnées de page](../page-metadata-schema.md)
- [Méthode de synthèse des sources](../source-synthesis-method.md)
- [Audit des contributions du panorama, de l'entrée texte et de la page-pont de représentation](understand-overview-text-input-intellectual-contributions-audit-2026-11.md)
- [Audit des contributions des représentations](understand-representations-intellectual-contributions-audit-2026-11.md)
- [Audit des contributions génération/scoring/apprentissage](understand-generation-scoring-training-contributions-audit-2026-11.md)
- [Audit des contributions autour du contexte](understand-context-use-intellectual-contributions-audit-2026-11.md)


## 6. Contrôle de couverture par rapport au parcours canonique

Un contrôle de cohérence a comparé les pages requises de chaque étape de `data/guided-route.yml` (champ `pages.fr`, en excluant volontairement `optional_pages`) aux identifiants de page de cette matrice.

- **20 pages Understand requises** dans le parcours.
- **20/20 identifiants retrouvés** dans la matrice.
- **Aucune page requise manquante.**
- Les pages optionnelles, pages Deepen, Build et Practice ne sont pas comptées dans ce contrôle : elles relèvent d'audits complémentaires et ne doivent pas être assimilées aux leçons canoniques du parcours.

Ce contrôle vérifie la couverture des identifiants, pas la qualité du contenu, la visibilité effective des apports ou leur rendu. Il devra être rejoué à chaque modification de `data/guided-route.yml`.


### Portée de cette décision par rapport aux autres extensions PAGE-MAP

La conclusion ci-dessus est **spécifique à la modélisation des contributions intellectuelles** : les sources, extractions, dossiers de synthèse et relations conceptuelles suffisent ; un champ `intellectual_contributions` serait redondant.

Elle ne constitue pas une interdiction générale d'étendre PAGE-MAP v1. L'audit distinct du contrat PAGE-MAP daté du 27 novembre autorise en principe des extensions additives facultatives, si chaque champ est documenté, validé et testé dans ses consommateurs. Son cas d'usage `estimated_reading_minutes` répond à une autre question éditoriale et doit suivre son propre contrat et sa propre calibration.

Il faut donc appliquer une règle de décision par usage : **ne pas ajouter un champ parce qu'une dimension éditoriale est intéressante ; l'ajouter uniquement si aucune représentation existante ne répond au besoin et si tous ses consommateurs sont explicitement pris en charge.** Les décisions « pas de champ pour les contributions » et « extension facultative possible pour une durée de lecture » sont compatibles.


## 7. Comparaison transversale des contributions — audit de synthèse (2026-11-30)

**Nature de cette section :** comparaison des vingt lignes de la matrice et des dossiers de synthèse qu'elles référencent. Elle identifie les frontières conceptuelles à préserver et les transitions qui méritent une attention éditoriale. Ce n'est pas une nouvelle relecture indépendante de chaque page ni une certification de leur rendu ; les preuves page/FR/EN restent dans les dossiers cités par ligne.

### 7.1 Les frontières qui donnent sa cohérence au parcours

| Frontière | Ce que la première page établit | Ce que la suivante doit ajouter — sans répéter | Risque de confusion à contrôler |
|---|---|---|---|
| `text-data` → `embedding-space` | Le tokenizer transforme le texte en unités et IDs ; l'ID est une adresse dans un vocabulaire, pas une coordonnée numérique. | Le lookup associe cet ID à une ligne vectorielle ; l'égalité des occurrences à table fixée et l'invariance sous renumérotation cohérente sont des propriétés du contrat d'indexation. | Prendre la valeur numérique de l'ID pour une grandeur, ou attribuer au seul tableau d'embeddings l'invariance du modèle complet alors que les autres structures indexées par vocabulaire doivent aussi être permutées. |
| `embedding-space` → `positional-encoding` → `contextualized-representations` | Le lookup fournit un vecteur initial ; il ne constitue pas encore un état dépendant du contexte. | L'information positionnelle introduit une information d'ordre ; les blocs transforment ensuite les états en fonction des positions accessibles. | Confondre position et visibilité causale, ou appeler « contextualisé » le vecteur de lookup initial. La contextualisation ne garantit ni une géométrie sémantique particulière ni une interprétation causale d'une tête. |
| `transformer` → `queries-keys-values` → `scaled-dot-product-attention` → `causal-masking` | Le bloc combine sous-couches d'attention et MLP ; l'entraînement exploite le parallélisme sur les positions tandis que la génération reste autorégressive. | Q/K calculent les compatibilités, V porte le contenu agrégé ; l'opérateur sépare scores, scaling, masque, softmax sur les clés et agrégation ; le masque causal définit les positions accessibles. | Traiter Q/K/V comme trois flux indépendants, interpréter les poids comme explication/attribution, confondre softmax d'attention et softmax vocabulaire, ou confondre masque d'attention et masque de loss. |
| `logits` → `probabilities` → `entropy` | Les logits sont des scores non normalisés par classe du vocabulaire ; softmax produit une distribution. | L'entropie caractérise la dispersion de toute la distribution prédictive. | Lire un logit comme une probabilité, une distribution normalisée comme une garantie de calibration/vérité, ou une faible entropie comme une certitude correcte. |
| `entropy` → `generation` / `likelihood` / `cross-entropy` | L'entropie porte sur la distribution prédictive complète. | La génération sélectionne un token ; le scoring évalue la probabilité d'une cible observée sur un préfixe de référence ; la cross-entropy exprime le coût d'une cible sous la distribution prédite. | Confondre surprisal d'une cible, entropie prédictive et cross-entropy ; traiter le décodage glouton local comme un maximum de vraisemblance de séquence ; présenter génération et scoring comme une même opération. |
| `cross-entropy` → `loss` → `gradients` → `training-loop` | La cross-entropy donne la pénalité associée à une cible et une distribution prédite. | La loss définit quelles positions cibles sont agrégées et comment ; les gradients propagent la dérivée ; l'optimiseur met ensuite à jour les paramètres, puis une nouvelle passe avant recalcule les prédictions. | Confondre pénalité locale et objectif agrégé, décalage cible et contexte, masque de loss et masque causal, gradient et mise à jour des paramètres. |
| `generation` / `likelihood` → `in-context-learning` / `context-engineering` | Génération et scoring réutilisent la même distribution conditionnelle mais suivent des préfixes et objectifs différents. | ICL étudie l'adaptation conditionnée par des démonstrations à paramètres fixes ; l'ingénierie du contexte traite la sélection, l'organisation, la transmission et l'accès aux informations dans un système. | Transformer l'ordre de lecture en dépendance computationnelle ; assimiler ICL à fine-tuning ou RAG ; confondre informations stockées/récupérées, séquence effectivement transmise et positions visibles par le modèle. |

### 7.2 Redondances apparentes qui sont en réalité des distinctions nécessaires

Les récurrences suivantes ne justifient pas de fusionner les pages : elles correspondent à des objets ou niveaux différents et doivent être maintenues explicitement.

- **Softmax et normalisation** apparaissent dans l'attention, la distribution sur le vocabulaire et la cross-entropy, mais leurs axes, leurs objets et leurs conséquences diffèrent.
- **Les masques** apparaissent dans l'attention causale et l'objectif d'apprentissage ; le premier contraint l'information accessible au calcul, le second détermine quelles prédictions contribuent à la loss.
- **Les préfixes** interviennent dans la contextualisation, la génération, le scoring et l'ICL ; il faut distinguer préfixe accessible, préfixe généré et préfixe de référence.
- **L'incertitude et les probabilités** traversent logits, probabilités, entropie, surprisal et cross-entropy ; les objets mathématiques ne sont pas interchangeables.
- **Les paramètres** sont présents dans l'architecture, l'ICL, le scoring et l'entraînement ; « paramètres fixes pendant l'usage » et « paramètres modifiés par l'optimiseur » décrivent des régimes distincts.

### 7.3 Transitions et risques à conserver dans les revues de page

1. **Contrat tokenizer–poids.** La matrice place correctement l'ID et le lookup dans des pages voisines. L'invariance par renumérotation est utile comme conséquence du contrat, mais son développement est actuellement distribué entre text-data, Practice et fiche de révision. Ne pas déplacer toute la démonstration dans le cœur d'embedding-space sans constater un besoin de compréhension dans cette leçon.
2. **Position versus causalité.** C'est une frontière transversale particulièrement importante : l'encodage positionnel renseigne sur l'ordre ; le masque détermine la visibilité ; la contextualisation dépend du préfixe accessible. Garder les trois étapes distinctes plutôt que créer une relation de prérequis artificielle.
3. **Distribution prédictive comme point de branchement.** Génération, scoring, évaluation et entraînement réutilisent une distribution conditionnelle commune, mais leurs cibles, boucles et effets sur les paramètres diffèrent. Le parcours de lecture ne doit pas être interprété comme un ordre d'exécution ou un DAG de dépendances computationnelles.
4. **Context-use est un niveau système/pédagogique.** ICL et context engineering sont des usages et méthodes de conditionnement du modèle, non des opérations supplémentaires du forward pass. Leur position dans le parcours est une progression de compréhension, pas une étape de calcul.
5. **Contribution de la page versus preuve de source.** Les conséquences dérivées par le projet (par exemple une propriété d'invariance ou un gradient indirect) doivent rester explicitement marquées comme telles, avec prémisses et raisonnement ; elles ne doivent pas être attribuées à une source qui n'énonce pas ce résultat.

### 7.4 Résultat de cette comparaison

- **Aucune fusion de leçons ni nouveau concept/edge/étape de route n'est justifié par cette comparaison.**
- Les distinctions les plus structurantes sont déjà représentées dans les vingt contributions et dans le [graphe computationnel et ses branches](../canonical-computational-spine.md).
- Les répétitions identifiées sont majoritairement des réapparitions d'un même mot pour des objets différents ; elles constituent des garde-fous pédagogiques, pas des doublons à supprimer.
- Le contrôle éditorial utile consiste à vérifier que chaque page explicite sa frontière avec la page voisine, sans reprendre tout son contenu. Les points 1–5 ci-dessus servent de critères ciblés pour les prochaines revues rendues.
- Cette comparaison ne ferme pas les contrôles de rendu FR/EN, mobile, clavier, lecteur d'écran ou compréhension par les apprenants. Elle ne modifie pas le statut de ces contrôles.


## 8. Application du cadre information / compréhension / perspective — 2026-12-15

Le cadre éditorial à trois niveaux est maintenant appliqué aux **20 leçons canoniques** dans les dossiers de destination et pilotes existants. Cette synthèse ne crée pas de quatrième catégorie de contribution, de registre ou de champ PAGE-MAP : elle distingue la connaissance factuelle transmise, le mécanisme que le lecteur peut reconstruire et la perspective qui donne sa valeur distinctive à la leçon.

| Lot / leçons couvertes | Dossier de travail | PR de consolidation |
|---|---|---|
| Embedding space, Q/K/V, scaled dot-product attention, cross-entropy | Pilotes embeddings, Q/K/V, attention et cross-entropy | [#2335](https://github.com/JM-Brun/llm-lab/pull/2335) |
| LLM overview, text data, positional encoding, contextualized representations | Destination evidence — batch 2 | [#2336](https://github.com/JM-Brun/llm-lab/pull/2336) |
| Transformer, causal masking | Destination evidence — batch 3 | [#2334](https://github.com/JM-Brun/llm-lab/pull/2334) |
| Logits, probabilités, entropie | Destination evidence — batch 4 | [#2326](https://github.com/JM-Brun/llm-lab/pull/2326) |
| Génération autorégressive | Destination evidence — batch 5 | [#2336](https://github.com/JM-Brun/llm-lab/pull/2336) |
| In-context learning, context engineering | Destination evidence — batch 6 | [#2336](https://github.com/JM-Brun/llm-lab/pull/2336) |
| Vraisemblance, loss, gradients, training loop | Destination evidence — batch 7 | [#2336](https://github.com/JM-Brun/llm-lab/pull/2336) |

**Statut :** couverture documentaire 20/20 représentée par les changements référencés ci-dessus ; le statut de fusion ou de clôture de chaque PR reste celui affiché sur GitHub. Cette matrice ne déduit pas une fusion de la seule présence d'une référence. Les ajouts n'impliquent pas que chaque leçon doive recevoir un nouvel encadré : lorsque les trois niveaux sont déjà présents, le dossier consigne leur valeur et la règle de non-régression.

**Validation encore distincte :** rendu Quarto final, vérification des ancres déployées, revue visuelle FR/EN et mobile, accessibilité clavier/lecteur d'écran et validation par des apprenants. La couverture des dossiers ne vaut pas preuve de ces résultats.

Aucune modification de PAGE-MAP, du registre de concepts, du parcours ou du graphe computationnel n'est proposée.
