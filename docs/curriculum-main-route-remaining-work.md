# Parcours principal Understand — architecture, audits et suivi

**État de référence : 2026-12-09.**  
**Rôle :** point d'entrée documentaire et routage vers les propriétaires canoniques. Ce fichier n'est pas un backlog, ne duplique pas les critères des issues et ne crée pas une seconde feuille de route.

## Références canoniques

- [Learning path](learning-path.md) — définition des parcours Understand et Build, leurs frontières et leurs critères de preuve.
- [Guided route](../data/guided-route.yml) — source unique des neuf étapes Understand, de leur ordre, de leurs objectifs et de leurs pages.
- [Canonical computational spine](canonical-computational-spine.md) — calcul prédictif partagé et usages distincts.
- [Understand page-by-page audit](audits/understand-route-page-audit-2026-12.md) — constats et décisions de l'audit source-level 21/21.
- [Page audit inventory](page-audit-inventory.md) — inventaire fondé sur les métadonnées existantes.
- [Project status](project-status.md) et [roadmap](roadmap.md) — maturité générale et priorités du dépôt.

## État vérifié

Le parcours Understand possède neuf étapes conceptuelles et vingt leçons canoniques, auxquelles s'ajoute la page-pont `language-representation`. Le parcours guidé est ordonné par `data/guided-route.yml`. Le parcours Review reprend la même topologie et le même ordre pour proposer une traversée orientée révision ; il ne crée pas un second curriculum. La navigation et la carte des ressources sont des projections d'orientation, tandis que Practice fournit des activités complémentaires qui ne deviennent pas des étapes ou des prérequis du parcours Understand.

Au 9 décembre :

- **Audit source-level : 21/21 paires FR/EN examinées**, consigné dans le rapport daté et coordonné par [#2145](https://github.com/JM-Brun/llm-lab/issues/2145). Cela ne signifie pas que chaque suggestion est une modification obligatoire.
- **Projection Review :** implémentation et contrat clos dans [#1541](https://github.com/JM-Brun/llm-lab/issues/1541). Le sign-off éditorial humain reste différé dans [#1905](https://github.com/JM-Brun/llm-lab/issues/1905).
- **Classification des ressources Review dans la carte :** le menu latéral distingue déjà Review de Practice, mais les 25 paires FR/EN portant `revision_role` sont encore étiquetées `destination:practice` et le hub Review `destination:orient`. Le correctif de vocabulaire, de labels et de projections est suivi dans [#2193](https://github.com/JM-Brun/llm-lab/issues/2193). La clarification éditoriale de la page Review et de l'orientation de la carte est proposée par la PR [#2190](https://github.com/JM-Brun/llm-lab/pull/2190), encore ouverte à la date de cette mise à jour ; CI et secret scanning sont réussis, mais le rendu Quarto a échoué sur le contrôle tactile mobile de la Skeleton View du jour 02 (`surprisal-information-content.html/en/mobile/light`) : délai de 2 s sans progression de `scrollLeft`. Le rendu complet, les contrôles de carte/liens et MathJax passent ; aucun débordement horizontal n'est signalé. Ce contrôle indépendant reste à diagnostiquer et ne doit pas être contourné.
- **Continuité texte → représentations :** suivi spécialisé dans [#2127](https://github.com/JM-Brun/llm-lab/issues/2127). Les corrections dimensionnelles et de renvoi Q/K/V sont intégrées ; la vérification ciblée de l'artefact publié FR/EN reste le reliquat décrit dans l'issue.
- **Audit des visuels :** [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) a été rouvert le 9 décembre : son dernier compte rendu signalait encore la revue visuelle publiée du parcours et l'investigation MathJax non terminées, sans preuve de clôture ultérieure. Réutiliser les audits source et inspections d'artefacts déjà réalisés ; compléter uniquement les contrôles réellement manquants ou documenter explicitement leur report.
- **Accessibilité manuelle :** les observations différées sur Q/K/V et le spine sont centralisées dans [#1901](https://github.com/JM-Brun/llm-lab/issues/1901). Elles ne sont pas assimilées aux contrôles automatisés.
- **Temps de lecture :** les valeurs publiées sont des estimations source-level ; la calibration humaine est différée dans [#1914](https://github.com/JM-Brun/llm-lab/issues/1914).
- **Études apprenants externes :** les issues [#447](https://github.com/JM-Brun/llm-lab/issues/447) et [#1902](https://github.com/JM-Brun/llm-lab/issues/1902) sont closes comme non planifiées. Aucun résultat de maîtrise ou d'efficacité pédagogique ne doit être revendiqué.

La coordination transversale [#130](https://github.com/JM-Brun/llm-lab/issues/130) et la décision architecturale [#575](https://github.com/JM-Brun/llm-lab/issues/575) sont closes. Elles restent des références historiques et architecturales, pas des propriétaires de tâches ouvertes.

## Propriétaires des travaux encore pertinents

| Besoin | Propriétaire actuel | Interprétation |
|---|---|---|
| Audit éditorial/scientifique page par page | [#2145](https://github.com/JM-Brun/llm-lab/issues/2145) | Coordination active ; l'audit source 21/21 est réalisé. Traiter les écarts avérés et les décisions restantes, sans refaire les audits terminés. |
| Continuité des quatre pages texte → représentations | [#2127](https://github.com/JM-Brun/llm-lab/issues/2127) | Vérification ciblée des pages publiées FR/EN et des transitions après les changements intégrés. |
| Crosswalk rendu panorama → carte → menu → destinations | [#337](https://github.com/JM-Brun/llm-lab/issues/337) | Contrôle rouvert le 9 décembre : #988 couvre déjà les appartenances et continuations ; PR #2141 couvre déjà recherche/erreur/reprise. Ne pas répéter ces preuves. |
| Taxonomie Review / Practice de la carte | [#2193](https://github.com/JM-Brun/llm-lab/issues/2193) | Introduire `destination:review`, migrer les 25 paires définies par `revision_role`, conserver les activités sans ce rôle en Practice, corriger labels/ordre/validateur et régénérer toutes les projections FR/EN. Dépendance préalable aux contrôles de rendu de #2188 et à la clôture du crosswalk #337. |
| Vérification publiée de l'expérience Review | [#2188](https://github.com/JM-Brun/llm-lab/issues/2188) | La projection et son contrat structurel sont livrés sous #1541 ; l'inventaire des trois cartes visuelles et l'évaluation des supports sont déjà documentés. Vérifier seulement le rendu publié FR/EN, le changement de route, les repères de progression et les interactions clavier propres à Review. |
| Sign-off de la matrice des contributions intellectuelles | [#1905](https://github.com/JM-Brun/llm-lab/issues/1905) | Relecture propriétaire différée ; ne pas réingérer les sources ni refaire la matrice. |
| Revue visuelle publiée du parcours | [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) | Revue FR/EN desktop/tablette/mobile et issue MathJax 4 ; réutiliser les preuves existantes, ne pas refaire les audits source. |
| Accessibilité manuelle Q/K/V et spine | [#1901](https://github.com/JM-Brun/llm-lab/issues/1901) | Contrôles clavier, tactile et lecteur d'écran différés ; aucune validation manuelle n'est présumée. |
| Accessibilité manuelle du menu et de la carte | [#1928](https://github.com/JM-Brun/llm-lab/issues/1928) | Essais réels clavier, tactile et lecteur d'écran ; distincts du crosswalk fonctionnel #337. |
| Calibration réelle du temps de lecture | [#1914](https://github.com/JM-Brun/llm-lab/issues/1914) | Étude humaine différée ; les estimations automatiques ne sont pas des mesures. |
| Décisions sur les fiches de synthèse candidates | [#1109](https://github.com/JM-Brun/llm-lab/issues/1109) | Pilote limité à trois candidates ; aucune obligation de créer trois nouvelles pages. |
| Convergence progressive des archétypes éditoriaux | [#280](https://github.com/JM-Brun/llm-lab/issues/280) | Chantier transversal P2 ; consommer les audits existants, sans réauditer les mêmes pages ni imposer un template uniforme. |
| Construction logicielle du GPT | [#78](https://github.com/JM-Brun/llm-lab/issues/78) | Parcours Build indépendant ; ne conditionne pas la clôture éditoriale d'Understand. |
| Entraînement effectif des paramètres | [#656](https://github.com/JM-Brun/llm-lab/issues/656) | Propriétaire exclusif de G8, toujours soumis à sa gate privée. |
| Parité avec le checkpoint GPT-2 | [#2143](https://github.com/JM-Brun/llm-lab/issues/2143) | Preuve empirique G9 distincte du contenu Understand et de l'évaluation de tâche E1. |

## Ordre opérationnel de finalisation

Les issues ci-dessous forment un chemin de clôture ; elles ne sont pas des chantiers indépendants à traiter dans n'importe quel ordre.

1. **Clarifier la lecture du parcours Review** — PR [#2190](https://github.com/JM-Brun/llm-lab/pull/2190). Attendre le succès du rendu Quarto, en plus de CI et du secret scanning, puis faire relire/fusionner la PR. Cette étape fixe les libellés, le rôle de la page d'entrée et l'explication de la carte ; elle ne migre pas encore les destinations des fiches.
2. **Séparer Review et Practice dans la taxonomie** — issue [#2193](https://github.com/JM-Brun/llm-lab/issues/2193). La source de sélection est le champ existant `revision_role`, pas un préfixe de fichier ni le seul champ `type`. Migrer les pages FR/EN en conservant leurs rôles et relations ; ajouter `review` au vocabulaire, au validateur, aux libellés et à l'ordre ; régénérer les listes, fragments et JSON depuis les sources canoniques et la liste Quarto. Les exercices et expériences sans `revision_role` restent Practice ; ne pas modifier le contenu, le registre `guided-route.yml` ou l'ordre des leçons.
3. **Vérifier l'expérience Review publiée** — issue [#2188](https://github.com/JM-Brun/llm-lab/issues/2188), après intégration de #2193. Contrôler FR/EN, desktop/mobile, les neuf groupes, les repères de progression, les liens d'exercices et les interactions clavier. Le test structurel automatisé ne remplace pas cette vérification dans le site publié.
4. **Fermer le crosswalk de navigation** — issue [#337](https://github.com/JM-Brun/llm-lab/issues/337), en consommant le résultat de #2193. Vérifier la cohérence publiée entre panorama, menu, carte interactive, listes statiques et destinations ; ne pas refaire les audits source-level ni dupliquer la migration des métadonnées.
5. **Terminer la revue visuelle globale** — issue [#1729](https://github.com/JM-Brun/llm-lab/issues/1729). Réutiliser les preuves produites aux étapes précédentes ; compléter les vues FR/EN desktop/tablette/mobile et résoudre ou reporter explicitement MathJax 4. Les essais d'accessibilité manuelle restent sous #1901 et #1928.

**Règle de preuve :** une PR fusionnée et des tests verts établissent la cohérence des sources et des artefacts testés ; ils ne prouvent pas à eux seuls le rendu interactif réel, l'accessibilité manuelle, la calibration du temps de lecture ou l'apprentissage effectif.

## Comment un audit doit conduire — ou non — à une modification

Un audit n'est pas une commande de réécriture. Chaque constat doit être qualifié avant toute modification :

1. **Défaut scientifique ou mathématique** : corriger la formulation, les hypothèses, les équations ou le calcul ; vérifier les pages dépendantes.
2. **Rupture pédagogique réelle** : corriger la transition, l'exemple ou l'ordre explicatif si le contrat de l'étape n'est pas atteint.
3. **Mauvaise frontière éditoriale** : déplacer ou résumer uniquement si la destination canonique est explicite (Understand, Build, Deepen/Foundations ou Practice).
4. **Défaut de navigation ou de métadonnées** : corriger la source canonique puis régénérer les projections ; ne pas éditer manuellement les artefacts générés.
5. **Défaut visuel ou d'accessibilité** : distinguer inspection de source/SVG, inspection d'artefact publié, rendu navigateur et arbre d'accessibilité. Ne déclarer que le niveau effectivement vérifié.
6. **Préférence stylistique sans effet démontré** : documenter si utile, mais ne pas en faire une tâche prioritaire.

Pour chaque correction retenue, conserver la matière utile, la parité FR/EN et les références ; relier la PR à l'issue propriétaire. Si le constat relève d'un autre domaine, le transférer à son propriétaire au lieu de créer un doublon. Une page satisfaisante reste stable.

## Critères de clôture du parcours Understand

La clôture doit être formulée à trois niveaux indépendants :

- **Structure et contenu** : les neuf étapes sont cohérentes avec le registre ; les vingt leçons et la page-pont ont un rôle explicite ; les corrections justifiées par les audits sont intégrées ou affectées à un propriétaire avec un statut explicite.
- **Intégration technique et navigation** : les projections sont générées depuis les sources canoniques ; les contrôles de liens, ancres, rendu et parité sont documentés pour le périmètre réellement vérifié.
- **Validation humaine** : les sign-offs, tests manuels et mesures différés restent identifiés comme tels. Leur report ne doit pas être maquillé en validation réussie ; inversement, ils ne bloquent pas les corrections techniques indépendantes.

La clôture d'Understand ne signifie ni que Build sait entraîner un modèle, ni que les apprenants maîtrisent les notions. Build conserve son propre parcours et ses preuves dans [#78](https://github.com/JM-Brun/llm-lab/issues/78).

## Historique

Le plan détaillé et ses instantanés du 24 novembre au 2 décembre sont conservés dans [l'archive des audits de parcours](archive/route-audits/curriculum-main-route-audit-history-2026-12-02.md). Ils sont utiles pour comprendre les décisions et les migrations, mais ne doivent pas être réutilisés comme état courant sans revalidation.
