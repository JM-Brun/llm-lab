# Audit complémentaire — expérience de lecture du parcours Understand (2026-12-15)

## Objet et statut

Cet audit formalise la revue du 15 décembre 2026 sur ce qui peut rendre les pages du parcours principal Understand plus agréables et plus faciles à lire.

Il porte sur **l'expérience de lecture** : rythme de l'explication, densité informationnelle, progression entre intuition et formalisation, hiérarchie des détails et transitions entre pages. Il ne constitue ni une nouvelle revue scientifique exhaustive, ni un audit visuel, ni une évaluation de l'efficacité pédagogique.

**Statut : audit de cadrage source-level, non validation du site rendu.** Les propositions ci-dessous sont des hypothèses de conception à tester sur un petit nombre de pages. Aucun gain de compréhension ou d'apprentissage n'est revendiqué.

## 1. Conclusion principale

Le levier prioritaire n'est pas une refonte graphique générale ni une réduction systématique du texte. Il s'agit de mieux organiser la première lecture :

1. rendre immédiatement perceptible la question concrète à laquelle la page répond ;
2. donner une intuition ou un modèle mental avant d'exiger la maîtrise de toutes les notations ;
3. introduire les objets mathématiques et leurs dimensions au moment où ils deviennent nécessaires ;
4. alterner explication, exemple vérifiable et représentation lorsque chacun apporte une information distincte ;
5. distinguer le noyau nécessaire à la compréhension des dérivations, variantes et détails d'implémentation ;
6. faire apparaître les dépendances conceptuelles utiles entre pages sans transformer le parcours en chaîne de prérequis rigides.

Cette orientation est déjà largement couverte par le contrat éditorial existant. Le travail nouveau consiste surtout à en faire une grille de lecture opérationnelle et à identifier quelques pages pilotes, pas à inventer une seconde doctrine.

## 2. Périmètre et méthode

### Matériaux consultés

- [Reader experience and editorial method](../reader-experience-and-editorial-method.md), contrat éditorial partagé : économie éditoriale, préservation de l'information, profondeur progressive, rôles distincts des types de pages et conception des liens.
- [Contributor guiding principles](../contributor-guiding-principles.md), synthèse des obligations éditoriales et d'ingénierie.
- [Conceptual skeleton contract](../conceptual-skeleton-contract.md), contrat des vues de reconstruction conceptuelle et de révision.
- [Learning-route page review](learning-route-page-review-2026-11-09.md), audit source-level de la route, de ses transitions, des synthèses et de la parité FR/EN.
- [Page audit inventory](../page-audit-inventory.md), qui renvoie désormais vers le journal d'évidence archivé et précise que le suivi opérationnel appartient aux issues/PR.
- Les issues #320, #337, #415, #447, #575, #754, #1729, #1901, #1928, #1958, #2145, #2190, #2195 et #2346, pour réconcilier les périmètres et les preuves déjà disponibles.

### Échantillon de pages relu

Lecture de sources Quarto françaises représentatives :
- `language-representation.qmd` ;
- `text-data.qmd` ;
- `embedding-space.qmd` ;
- `generation.qmd` ;
- `gradients.qmd` ;
- `training-loop.qmd`.

Cette lecture ciblée sert à formuler des pistes, pas à remplacer l'audit FR/EN complet déjà réalisé sous #754 et documenté dans l'audit de route. Les fichiers sources ne permettent pas, à eux seuls, de conclure sur la lisibilité réelle du rendu, les comportements mobiles ou l'accessibilité.

## 3. Principes éditoriaux applicables — sans nouvelle charte

Les décisions doivent rester subordonnées aux contrats existants.

### 3.1 Économie éditoriale

Une phrase, un encadré ou une transition doit enseigner quelque chose, préciser une hypothèse/limite ou proposer un choix de navigation réel. Supprimer le méta-discours générique qui décrit la page ou annonce les sections. Appliquer le test de suppression défini dans le contrat éditorial : si retirer la phrase ne fait perdre aucune information scientifique ou décision de lecture, ne pas la remplacer par une autre formule générique.

L'objectif est une meilleure densité informationnelle, **pas la brièveté à tout prix**.

### 3.2 Préservation de l'information

Toute réorganisation doit préserver les définitions, mécanismes, hypothèses, limites, contre-exemples, calculs, figures, références, exercices et liens utiles. Chaque élément significatif doit être conservé, reformulé, fusionné, déplacé avec un lien, scindé ou supprimé avec une justification. Une condition nécessaire à l'interprétation d'une affirmation ne doit pas être cachée dans un détail facultatif.

### 3.3 Divulgation progressive, pas parcours obligatoire

Le contrat éditorial distingue quatre profondeurs de lecture — Orient, Connect, Understand, Investigate — et propose un ordre d'exposition : question et modèle mental, mécanisme essentiel, détails techniques, puis investigation. Ces profondeurs ne sont ni un score ni quatre étapes obligatoires.

Le rythme en six temps proposé lors de la première revue (question, intuition, formalisation, exemple, vérification, synthèse) est donc **une heuristique de conception seulement**. Il ne doit pas devenir un gabarit commun imposé. Une page doit choisir et ordonner uniquement les modules qui servent sa question et son type éditorial.

### 3.4 Types de pages et espaces d'apprentissage

- Understand explique les mécanismes, concepts, hypothèses et exemples nécessaires.
- Build explique les représentations exécutables, interfaces, contrats et vérifications.
- Practice & experiment héberge les exercices, calculs, codes et expériences.
- Deepen accueille les dérivations, variantes, cas limites et recherches spécialisées.
- Review sert à reconstruire et récupérer les connaissances ; il ne remplace pas l'explication canonique.

Ne pas déplacer du contenu vers une autre destination simplement pour raccourcir une page. Ne pas dupliquer dans Understand une explication Build, une collection Practice ou une fiche Review déjà propriétaire de ce contenu. Un lien doit nommer la question précise à laquelle la ressource liée répond.

### 3.5 Parité bilingue

La parité FR/EN concerne les mécanismes, qualifications, niveaux de détail utiles, exercices, références et destinations. Elle n'exige pas une traduction littérale ni des exemples culturels identiques : les fils narratifs français et anglais restent indépendants selon le contrat éditorial. Toute intervention sur une paire de pages doit vérifier l'équivalence de fond dans les deux langues.

### 3.6 Squelette conceptuel et révision

Le squelette conceptuel est une représentation compacte des objets et de leurs relations, destinée à reconstruire le modèle mental. Il ne doit pas devenir une seconde version condensée de la leçon, ni un encadré de synthèse répété dans chaque section. Les fiches Review et les self-checks existants doivent être réutilisés ; ne pas ajouter un second système de synthèse à une page qui en possède déjà un.

## 4. Réconciliation avec les audits existants

| Référence | Propriété déjà établie | Conséquence pour ce travail |
|---|---|---|
| #754 et `learning-route-page-review-2026-11-09.md` | Revue source-level de la route Understand, de ses frontières conceptuelles, de ses synthèses, exercices et transitions FR/EN ; la réconciliation du 15 décembre indique que les 21 pages Understand uniques ont été revues. | Ne pas relancer une revue scientifique exhaustive ou un inventaire de synthèses. Consommer les constats et n'ouvrir que des questions de lecture nouvelles et localisées. |
| #2145 | Coordination/handoff de l'audit de route ; l'audit source est terminé, les validations visuelles propriétaires restent attendues. | Ajouter ce rapport comme complément de cadrage, sans recopier la checklist ni modifier le statut des validations. |
| #1729 | Propriétaire de la qualité explicative des figures, de leur placement, légendes, alt-text, cohérence FR/EN et revue manuelle desktop/tablette/mobile. | Toute question de composition visuelle, équations, lisibilité de figures ou rendu est renvoyée à #1729. Ce rapport ne crée pas une seconde revue visuelle. |
| #337 | Vérification publiée du crosswalk points d'entrée → carte → sidebar et destinations FR/EN. | Les problèmes de destination, langue, navigation ou cohérence du menu restent dans #337. |
| #320 | Ancienne revue navigateur ciblée texte → embeddings, clôturée comme périmètre historique. | Réutiliser ses preuves ; ne pas relancer l'inspection navigateur sans changement ou défaut reproductible. |
| #415 | Séparation déjà intégrée entre parcours guidé et graphe exploratoire. | Ne pas recréer une couche de navigation ni transformer la carte en une succession plus longue. |
| #575 | Architecture computationnelle partagée et branches génération/scoring/apprentissage, intégrées et clôturées. | La fluidité narrative ne doit pas altérer les dépendances ni confondre génération, scoring et entraînement. |
| #2346 | Orientation Understand, public/prérequis et passerelles facultatives vers Build, intégrées dans les pages d'entrée et la carte. | Ne pas rouvrir ces changements ; préserver les prérequis explicites et l'indépendance Understand/Build. |
| #1958 | Règle d'approbation explicite par le propriétaire pour chaque page ou paire FR/EN. | Les tests, audits, PR fusionnées et contrôles automatiques ne valent pas approbation éditoriale d'une page. |
| #447 et #971 | Études indépendantes de compréhension et collecte de résultats apprenants non planifiées. | Ne pas revendiquer d'efficacité pédagogique ni lancer une campagne d'apprenants. Les améliorations peuvent être évaluées par revue éditoriale et preuves techniques disponibles, sans prétendre mesurer les apprentissages. |
| #1901 et #1928 | Propriétaires des observations manuelles clavier/tactile/lecteur d'écran pour le périmètre concerné et pour le menu/carte. | Ne pas assimiler confort de lecture, contrôle Axe ou navigation automatisée à une validation d'accessibilité réelle. |

## 5. Observations et hypothèses de conception

### 5.1 Points d'appui déjà présents

Les pages échantillonnées utilisent déjà plusieurs dispositifs pertinents :
- une entrée par question ou situation ;
- des objectifs d'apprentissage lorsque cela sert la page ;
- des rappels concis sur certaines leçons ;
- des exemples numériques et traces reproductibles ;
- des figures et des liens vers les pages propriétaires ;
- des disclosures pour les détails secondaires.

La génération constitue notamment un bon cas à étudier comme modèle de rythme : la trace des tours de prédiction, sélection et réinjection rend visible la mécanique avant la formalisation complète.

### 5.2 Pistes à vérifier, pas défauts établis

| Page / groupe | Question de lecture à vérifier | Intervention possible si le rendu confirme le problème |
|---|---|---|
| `language-representation` | La distinction ID → vecteur initial → état contextualisé est-elle immédiatement visible, sans anticiper les détails des pages spécialisées ? | Renforcer la hiérarchie de la chaîne et conserver les développements détaillés dans leurs pages propriétaires ; ne pas répéter trois fois la même définition. |
| `text-data` | Le fil principal texte → tokens → IDs → lookup reste-t-il facile à suivre lorsque les détails GPT-2, UTF-8 et les comparaisons de tokenizers apparaissent ? | Distinguer visuellement l'exemple central des précisions de segmentation et d'encodage ; ne déplacer aucun détail nécessaire à la validité de l'exemple. |
| `embedding-space` | La différence entre position dans la séquence, ID et ligne lue est-elle perceptible avant les notations de matrice ? | Faire porter la première explication sur une occurrence suivie de bout en bout ; réserver les généralisations matricielles au moment où elles deviennent utiles. |
| `gradients` | Le lecteur comprend-il la chaîne loss → gradient des logits → rétropropagation → gradient des paramètres avant la densité des équations ? | Tester un court fil explicatif et un schéma existant avant toute réécriture ; garder les conditions mathématiques et les cas limites au niveau où ils sont nécessaires. |
| `generation` | La trace interactive aide-t-elle à distinguer calcul du modèle, règle de sélection et réinjection ? | Conserver cette trace comme motif positif si le rendu reste lisible et accessible ; éviter de la dupliquer dans d'autres pages sans gain démontré. |
| `training-loop` | La distinction entre passe avant, loss, gradient, mise à jour et validation est-elle claire avant l'expérience et les détails d'optimisation ? | Mettre en évidence le cycle conceptuel avec les éléments existants ; ne pas présenter la validation comme une étape qui met à jour les paramètres. |

Ces questions sont volontairement localisées. Les audits scientifiques antérieurs ont déjà vérifié plusieurs distinctions mathématiques et les frontières des pages ; elles ne doivent pas être réouvertes sans indice précis.

## 6. Grille de revue de lisibilité

Pour une page pilote, examiner seulement les dimensions pertinentes :

1. **Entrée :** la première lecture identifie-t-elle le problème réel et son importance pour un LLM ?
2. **Modèle mental :** les objets et relations principaux sont-ils visibles avant les détails secondaires ?
3. **Progression :** chaque nouveau terme, symbole et dimension est-il introduit au moment utile ?
4. **Rythme :** les explications alternent-elles avec des exemples ou représentations qui apportent une preuve ou une intuition supplémentaire, plutôt qu'une répétition ?
5. **Hiérarchie :** le lecteur peut-il distinguer le contenu nécessaire, les détails techniques et l'investigation facultative ?
6. **Transitions :** les liens amont/aval expliquent-ils la dépendance conceptuelle précise sans imposer une chaîne de lecture artificielle ?
7. **Densité :** les paragraphes, tableaux, callouts et disclosures sont-ils justifiés par leur contenu, sans surcharge ni fragmentation excessive ?
8. **Préservation :** les affirmations, conditions, exemples, références, exercices et limitations restent-ils accessibles après modification ?
9. **FR/EN :** les deux versions restent-elles équivalentes en substance, avec leurs exemples culturels respectifs ?
10. **Rendu et accessibilité :** les problèmes de largeur, typographie, figures, focus ou lecteur d'écran sont-ils transmis à leur issue propriétaire et non traités comme de simples défauts de prose ?

Ne pas transformer cette grille en nouveau registre de conformité pour toutes les pages. Elle sert à cadrer les interventions ciblées.

## 7. Ordre d'intervention proposé

Un pilote limité est préférable à une refonte globale :

1. `language-representation` — page de raccord conceptuel et point d'entrée de la chaîne de représentation ;
2. `text-data` — page dense en exemples concrets et détails de tokenisation ;
3. `gradients` — cas de formalisation mathématique et de progression entre intuition et dérivation.

Pour chaque page, travailler sur la paire FR/EN dans le même lot. Avant toute modification, établir une courte trace des éléments conservés/reformulés/fusionnés/déplacés/supprimés, conformément au contrat éditorial. N'effectuer une réorganisation que si un obstacle de lecture précis est observé. Réutiliser les composants et figures existants avant d'en créer de nouveaux.

La validation doit distinguer :
- comparaison des sources avant/après ;
- vérification des liens et des ancres ;
- build Quarto et contrôles automatiques applicables ;
- rendu navigateur ciblé, transmis à #1729 ou #337 selon le défaut ;
- approbation éditoriale explicite de la page par son propriétaire selon #1958.

Aucune étude d'apprenant n'est prévue et aucun résultat d'apprentissage ne peut être déduit de ces contrôles.

## 8. Hors périmètre et garde-fous

- Pas de nouvelle charte éditoriale concurrente de `reader-experience-and-editorial-method.md`.
- Pas de gabarit obligatoire en six sections ou six étapes.
- Pas de nouvelle taxonomie, de registre de lisibilité, de système de navigation, de composant de synthèse ou de graphe.
- Pas de réécriture générale des 20/21 pages Understand déjà auditées.
- Pas de seconde revue scientifique, de nouvelle ingestion de sources ou de modification du graphe computationnel.
- Pas de duplication des audits visuels, de navigation, d'accessibilité ou de validations apprenants.
- Pas de suppression de contenu dans le seul but de raccourcir les pages.
- Pas de revendication d'approbation d'une page à partir d'une CI verte ou d'un contrôle navigateur.

## 9. Décision

Conserver ce rapport comme **complément de l'audit de route**, et non comme son remplacement. Le travail suivant, s'il est engagé, doit être un pilote éditorial borné sur trois paires de pages, avec un défaut de lecture observable pour chaque changement proposé. Les corrections visuelles et de navigation restent dans leurs issues propriétaires. Le contrat éditorial partagé demeure la référence normative.

## Références de coordination

- [Reader experience and editorial method](../reader-experience-and-editorial-method.md)
- [Contributor guiding principles](../contributor-guiding-principles.md)
- [Conceptual skeleton contract](../conceptual-skeleton-contract.md)
- [Learning-route page review](learning-route-page-review-2026-11-09.md)
- [Page audit inventory](../page-audit-inventory.md)
- [#754 — strengthen text-to-representation learning path](https://github.com/JM-Brun/llm-lab/issues/754)
- [#1729 — pedagogical visuals](https://github.com/JM-Brun/llm-lab/issues/1729)
- [#2145 — consolidated route audit](https://github.com/JM-Brun/llm-lab/issues/2145)
- [#2346 — Understand orientation and Build bridges](https://github.com/JM-Brun/llm-lab/pull/2346)
