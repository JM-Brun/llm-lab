# Parcours principal Understand — architecture, audits et suivi

**État de référence : 2026-12-15.**  
**Rôle :** point d'entrée documentaire et routage vers les propriétaires canoniques. Ce fichier n'est pas un backlog, ne duplique pas les critères des issues et ne crée pas une seconde feuille de route.

## Références canoniques

- [Learning path](learning-path.md) — définition des parcours Understand et Build, leurs frontières et leurs critères de preuve.
- [Guided route](../data/guided-route.yml) — source unique des neuf étapes Understand, de leur ordre, de leurs objectifs et de leurs pages.
- [Canonical computational spine](canonical-computational-spine.md) — calcul prédictif partagé et usages distincts.
- [Understand page-by-page audit](audits/understand-route-page-audit-2026-12.md) — constats et décisions de l'audit source-level 21/21.
- [Page audit inventory](page-audit-inventory.md) — inventaire fondé sur les métadonnées existantes.
- [Project status](project-status.md) et [roadmap](roadmap.md) — maturité générale et priorités du dépôt.

## Principe éditorial bilingue — préserver les fils rouges

Les versions française et anglaise sont deux narrations pédagogiques conçues chacune dans sa langue. Leurs **fils rouges** comprennent les situations motivantes, les exemples filés, l'ordre d'explication, les transitions et les choix rhétoriques. Ils ne sont pas définis par une suite d'exemples identiques et ne doivent pas être ramenés à un simple alignement de traduction.

La revue bilingue doit distinguer :

1. **Cohérence interne FR :** suivre le raisonnement français de bout en bout, vérifier que ses exemples, séquences, notations, dimensions et transitions restent cohérents.
2. **Cohérence interne EN :** effectuer la même vérification indépendamment pour le fil narratif anglais.
3. **Équivalence conceptuelle FR/EN :** vérifier les concepts, mécanismes, hypothèses, limites et acquis attendus communs, sans exiger les mêmes exemples ni le même ordre d'exposition.
4. **Autonomie des supports :** les fiches de révision et exercices peuvent introduire leurs propres exemples et séquences ; ils ne sont pas tenus de reprendre l'exemple filé de la leçon.

Une différence d'exemple entre FR et EN n'est donc pas, en soi, une anomalie. La correction doit viser une rupture démontrée dans une version donnée. Cas de référence : la leçon FR embedding-space conserve son exemple à cinq tokens [5,17,42,5,17] ; seul le paragraphe dimensionnel qui basculait sans explication vers la séquence anglaise à quatre tokens devait être corrigé en T=5 et (5,d). La proposition de normalisation interlinguistique de PR #2341 a été fermée sans fusion ; PR #2343 porte la correction étroite. Cette règle vaut pour l'audit des autres pages et pour toute future contribution.

## État vérifié

Le parcours Understand possède neuf étapes conceptuelles et vingt leçons canoniques, auxquelles s'ajoute la page-pont `language-representation`. Le parcours guidé est ordonné par `data/guided-route.yml`. Le parcours Review reprend la même topologie et le même ordre pour proposer une traversée orientée révision ; il ne crée pas un second curriculum. La navigation et la carte des ressources sont des projections d'orientation, tandis que Practice fournit des activités complémentaires qui ne deviennent pas des étapes ou des prérequis du parcours Understand.

Au 9 décembre :

- **Audit source-level : 21/21 paires FR/EN examinées**, consigné dans le rapport daté et coordonné par [#2145](https://github.com/JM-Brun/llm-lab/issues/2145). Cela ne signifie pas que chaque suggestion est une modification obligatoire.
- **Projection Review :** implémentation et contrat clos dans [#1541](https://github.com/JM-Brun/llm-lab/issues/1541). Le sign-off éditorial humain reste différé dans [#1905](https://github.com/JM-Brun/llm-lab/issues/1905).
- **Classification des ressources Review dans la carte : intégrée.** PR [#2190](https://github.com/JM-Brun/llm-lab/pull/2190) a clarifié la page d'entrée et l'orientation de la carte ; PR [#2195](https://github.com/JM-Brun/llm-lab/pull/2195) a ajouté `destination:review`, migré le hub et les 25 paires FR/EN portant `revision_role`, puis régénéré les projections. Le contrôle de `main` confirme le vocabulaire `review` dans le validateur et le schéma, ainsi que 167 pages publiées par langue : 2 Orient, 24 Understand, 26 Review, 8 Build, 43 Deepen, 61 Practice et 3 Reference. Les 26 entrées Review correspondent au hub et aux 25 ressources de révision. CI, Quarto/browser et Secret Scanning ont réussi sur le head réconcilié de #2195. Ne pas refaire cette migration ni la génération ; le contrôle de l'expérience Review publiée reste sous #2188.
- **Continuité texte → représentations :** suivi spécialisé dans [#2127](https://github.com/JM-Brun/llm-lab/issues/2127). Les corrections dimensionnelles et de renvoi Q/K/V sont intégrées. Le script `scripts/site-browser-review.mjs` contient déjà des cas desktop et mobile FR/EN pour `text-data`, `embedding-space`, `positional-encoding` et `tensors` ; ne pas ajouter de doublons. Le workflow navigateur du commit de branche `9edea1c` a réussi (run [#48415170603](https://github.com/JM-Brun/llm-lab/actions/runs/48415170603), artefact [captures et rapport](https://github.com/JM-Brun/llm-lab/actions/runs/48415170603/artifacts/16341281403)). Cette preuve porte sur le rendu de branche ; les transitions et liens du site publié restent à vérifier.
- **Audit des visuels :** [#1729](https://github.com/JM-Brun/llm-lab/issues/1729) a été rouvert le 9 décembre : son dernier compte rendu signalait encore la revue visuelle publiée du parcours et l'investigation MathJax non terminées, sans preuve de clôture ultérieure. Réutiliser les audits source et inspections d'artefacts déjà réalisés ; compléter uniquement les contrôles réellement manquants ou documenter explicitement leur report.
- **Baseline navigateur Review :** PR [#2206](https://github.com/JM-Brun/llm-lab/pull/2206) est fusionnée le 9 décembre (commit `5fb9bdb`). Elle ajoute les quatre cas Review FR/EN desktop/mobile à la matrice Playwright et une assertion ciblée sur le lien Review de la liste statique de la carte. La publication Quarto et Secret Scanning ont réussi ; le job CI « Test suite » était encore en cours lors du contrôle. Les trois contrôles du commit de fusion — CI, publication Quarto et Secret Scanning — sont désormais terminés avec succès. Le run navigateur de PR #2206 [#48415170603](https://github.com/JM-Brun/llm-lab/actions/runs/48415170603) a réussi sur le rendu de branche ; son artefact conserve les captures et le rapport. Cette preuve automatisée ne clôt pas #2188 : l'inspection humaine du site publié, des neuf groupes, des onze transferts et de leurs destinations, ainsi que des interactions Review spécifiques, reste à consigner.
- **Accessibilité manuelle :** les observations différées sur Q/K/V et le spine sont centralisées dans [#1901](https://github.com/JM-Brun/llm-lab/issues/1901). Elles ne sont pas assimilées aux contrôles automatisés.
- **Temps de lecture :** les valeurs publiées sont des estimations source-level ; la calibration humaine est différée dans [#1914](https://github.com/JM-Brun/llm-lab/issues/1914).
- **Études apprenants externes :** les issues [#447](https://github.com/JM-Brun/llm-lab/issues/447) et [#1902](https://github.com/JM-Brun/llm-lab/issues/1902) sont closes comme non planifiées. Aucun résultat de maîtrise ou d'efficacité pédagogique ne doit être revendiqué.

La coordination transversale [#130](https://github.com/JM-Brun/llm-lab/issues/130) et la décision architecturale [#575](https://github.com/JM-Brun/llm-lab/issues/575) sont closes. Elles restent des références historiques et architecturales, pas des propriétaires de tâches ouvertes.

## Propriétaires des travaux encore pertinents

| Besoin | Propriétaire actuel | Interprétation |
|---|---|---|
| Audit éditorial/scientifique page par page | [#2145](https://github.com/JM-Brun/llm-lab/issues/2145) | Coordination active ; l'audit source 21/21 est réalisé. Traiter les écarts avérés et les décisions restantes, sans refaire les audits terminés. |
| Continuité des quatre pages texte → représentations | [#2127](https://github.com/JM-Brun/llm-lab/issues/2127) | Réutiliser la matrice existante et vérifier le rendu publié, les transitions et les liens. Auditer chaque fil FR/EN dans sa cohérence propre ; ne pas normaliser les exemples. Ne pas dupliquer la matrice ni refaire l'audit scientifique. |
| Crosswalk rendu panorama → carte → menu → destinations | [#337](https://github.com/JM-Brun/llm-lab/issues/337) | Contrôle rouvert le 9 décembre : #988 couvre déjà les appartenances et continuations ; PR #2141 couvre déjà recherche/erreur/reprise. Ne pas répéter ces preuves. |
| Taxonomie Review / Practice de la carte | [#2193](https://github.com/JM-Brun/llm-lab/issues/2193) + [PR #2195](https://github.com/JM-Brun/llm-lab/pull/2195) | Livré et intégré sur `main` : destination contrôlée `review`, hub + 25 paires `revision_role`, labels FR/EN, ordre, validateur et projections régénérées. Aucun nouveau travail de migration ; consommer le résultat dans #2188 et #337. |
| Vérification publiée de l'expérience Review | [#2188](https://github.com/JM-Brun/llm-lab/issues/2188) | Vérification publiée clôturée le 14 décembre ; ne pas réouvrir sans régression documentée. La projection et son contrat restent clos sous #1541. |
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

Les issues ci-dessous forment un chemin de clôture ; elles ne sont pas des chantiers indépendants à traiter dans n'importe quel ordre. Les deux étapes de migration Review (#2190 et #2195) sont terminées : ne pas les réexécuter.

1. **Terminer la vérification de l'expérience Review publiée** — [#2188](https://github.com/JM-Brun/llm-lab/issues/2188). La clarification de la page d'entrée (#2190), la classification `destination:review` (#2195) et la baseline Playwright FR/EN desktop/mobile (#2206) sont intégrées. Vérifier humainement le rendu publié, les neuf groupes, les repères de progression, les liens des 11 transferts, les cartes de rappel existantes et les interactions clavier propres à Review. Ne pas créer de nouvelles fiches ou cartes.
2. **Fermer le crosswalk de navigation** — [#337](https://github.com/JM-Brun/llm-lab/issues/337). Consommer les destinations Review désormais corrigées ; le lien de la liste statique est couvert par le run #48415170603. Suivre sur le site publié les points d'entrée, sidebars, cartes interactives et autres destinations en FR/EN. Réutiliser #988, #2136 et #2141 ; ne pas refaire leurs tests.
3. **Terminer la continuité publiée texte → représentations** — [#2127](https://github.com/JM-Brun/llm-lab/issues/2127). Les corrections dimensionnelles et les renvois Q/K/V sont intégrés ; il reste la vérification ciblée de l'artefact publié FR/EN, des transitions et des liens. Ne pas rouvrir l'audit scientifique déjà effectué.
4. **Terminer la revue visuelle globale** — [#1729](https://github.com/JM-Brun/llm-lab/issues/1729). Réutiliser les audits source-level et inspections d'artefacts déjà consignés ; compléter uniquement les vues FR/EN desktop/tablette/mobile réellement manquantes et résoudre ou reporter explicitement l'investigation MathJax 4 sur `embedding-space` EN. Les contrôles manuels d'accessibilité restent sous #1901 et #1928.
5. **Traiter les écarts éditoriaux résiduels** — [#2145](https://github.com/JM-Brun/llm-lab/issues/2145), sans refaire les 21 audits source-level. Chaque défaut doit rester chez son propriétaire spécialisé ou être corrigé dans une PR bornée ; une page satisfaisante reste stable.

La phase Foundations 2/3 (#2178 / #2183) reste un chantier distinct : elle ne modifie pas le parcours Understand tant que ses livrables et décisions ne sont pas acceptés. Build demeure indépendant sous #78 ; l'entraînement G8 reste exclusivement sous #656 et sa gate privée.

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

## Mise à jour opérationnelle — 2026-12-14

Cette section actualise l'état des PR et les priorités depuis le 9 décembre. Elle ne remplace pas les propriétaires canoniques ci-dessus.

### Corrections de leçons issues de l'audit #2145

- **#2281 — alignement de l'explorateur next-token** : fusionnée dans `main` le 14 décembre (merge commit `c7f88adf2835e2b3fe32d45ca825359c9cc8cdf3`). Tous les contrôles du head fusionné ont réussi (suite de tests, qualité Python/domaines, Quarto/browser et secret scanning). La vérification navigateur confirme que le préfixe et la distribution de l'explorateur correspondent à la leçon Generation en FR/EN, desktop/mobile.
- **#2276 — lisibilité de la chaîne de représentations sur mobile** : le défaut de qualité des données MiniTwins a été résolu par #2279 (fusionnée). Le head actuel a passé la qualité Python et le secret scanning ; suite de tests et Quarto/browser sont en cours après synchronisation. Inspecter le rapport final avant de conclure sur la lisibilité mobile.
- **#2277 — questions de rappel contextualisées** : la correction de l'explorateur #2281 est désormais intégrée. Le head actuel a passé la qualité Python et le secret scanning ; suite de tests et Quarto/browser sont en cours. Vérifier le rendu du disclosure ciblé après ces contrôles.
- **#2282 — grammaire visuelle du squelette global** : PR ouverte et prête pour revue. Elle ajoute les styles dédiés et un test de contrat visuel sans modifier les données canoniques. Le premier contrôle Python a échoué uniquement sur le formatage Ruff d'une ligne vide dans le test ; correction committée dans le head `98df1c55d65b618ef686a73858b7f7c28d766277`. Le nouveau head doit encore recevoir ses contrôles CI/Quarto/browser. Ne pas traiter le premier run comme une validation finale.

Aucune de ces PR n'est fusionnée dans cette mise à jour. La fusion reste une décision distincte du contrôle technique.

### Squelette conceptuel global — #2116

L'issue a été rouverte : la création de #2282 ne satisfait pas encore ses critères de rendu et de validation. Le contenu canonique était déjà disponible dans `guided-route.yml`, `concepts.yml` et les contrats de leçon ; le travail en cours porte sur sa projection visuelle globale. Les transitions locales par leçon restent inchangées. La PR #2282 ne crée aucun registre, graphe ou prérequis supplémentaire.

### Autres propriétaires — état et séquence

- **#1698** : le découpage Understand / Deepen / Build est livré. Le reliquat est une revue navigateur/accessibilité ciblée des pages affectées par #1706, surtout mobile FR/EN et `tokenizer-multilingual-evaluation`. Aucun nouveau hub ou découpage n'est requis.
- **#2127** : les corrections dimensionnelles et de continuité source-level sont intégrées. Reste le contrôle du rendu publié et des transitions/liens ; ne pas refaire l'audit scientifique.
- **#2188** : la structure Review et les transferts sont en place ; restent l'inspection humaine du parcours publié, des destinations et des interactions spécifiques à Review.
- **#337** : reste le crosswalk publié entre points d'entrée, carte, liste statique, sidebar et destinations FR/EN.
- **#1729** : reste la revue visuelle manuelle des 20 paires de leçons et l'issue MathJax 4 sur `embedding-space` EN.
- **#2145** : l'audit source-level 21/21 est terminé ; ne traiter que les écarts avérés et les PR correctives ciblées.

### Ordre de travail actualisé

1. Après la fusion de #2281, laisser terminer les contrôles de #2276 et #2277 ; corriger uniquement les nouveaux échecs propres à leur périmètre et inspecter leurs captures FR/EN.
2. Valider le head de #2282 (tests et qualité Python réussis ; Quarto/browser encore en cours au moment de cette mise à jour), puis examiner le rendu du squelette global avant toute fusion.
3. Consommer ces résultats dans #2145 ; poursuivre ensuite les vérifications publiées #2127, #2188 et #337, puis la revue visuelle #1729.
4. Garder les validations manuelles #1901, #1928 et #1914 comme travaux distincts et explicitement différés.

### Limites de preuve

Les contrôles CI réussis sur une PR établissent uniquement la conformité de son head testé. Ils ne prouvent ni fusion, ni publication sur le site, ni validation manuelle, ni apprentissage effectif. Les contrôles Quarto/browser encore en cours ou exécutés sur un ancien head doivent être revalidés après chaque changement de branche.
