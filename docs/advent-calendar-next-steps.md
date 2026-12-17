# Advent calendar — operational entry point

**Status snapshot:** 2026-12-17 (final human review consolidated; operational and publication work remains open)  
**Current focus:** complete J24 quantization technical admission; resolve the remaining J09/J18 scope decisions and collection reconciliation; keep the single human review of all 24 published stories as the final, non-blocking stage. Do not treat technical integration as editorial approval.  
**Live source of truth:** the canonical manifest and owning GitHub issues/PRs. This page routes work; it does not duplicate day-level checklists or maintain a second backlog.

## Séquencement opérationnel — 2026-12-17

La règle de validation humaine a été clarifiée par le propriétaire :

- **Une seule passe humaine globale** sur les 24 portes FR/EN, après achèvement de toutes les autres tâches du calendrier.
- Issue unique : [#2407 — Final human review of all 24 published stories (FR/EN)](https://github.com/JM-Brun/llm-lab/issues/2407).
- #2407 est volontairement différée : elle ne bloque ni la rédaction, ni les corrections, ni les contrôles techniques, ni l'admission au rendu/navigation, ni la publication.
- Les issues de porte ne doivent plus rester ouvertes uniquement pour une lecture humaine finale ; elles renvoient à #2407. Leur fermeture éventuelle ne vaut jamais approbation.
- Les arbitrages de périmètre qui déterminent si une porte doit créer un contenu distinct ou réutiliser une ressource restent des décisions de conception nécessaires avant toute création. Ils ne sont pas la validation humaine finale des pages.

### Travail opérationnel à terminer avant #2407

1. **Contrat de collection et destinations :** le contrat est désormais arbitré dans #1513 et reflété dans `docs/advent-calendar-model.md`. Pour chaque porte, vérifier la question, la contribution propre et la destination (leçon Understand/Deepen, histoire Deepen, ou les deux avec des rôles complémentaires). Ne pas imposer une histoire autonome ni une nouvelle page par défaut.
2. **Arbitrages de périmètre :** J09 (Gibbs/Boltzmann et fonction de partition) dans #1674 ; J18 (stabilité numérique/log-softmax) dans #1683 ; pour J07 et J13–17/23, consommer les audits propriétaires et décider si la ressource réutilisée répond réellement à la question de la porte ou si un apport narratif distinct manque. Aucun doublon ne doit être créé pour remplir artificiellement une porte.
3. **Practice J10 :** [PR #2409](https://github.com/JM-Brun/llm-lab/pull/2409) est fusionnée et intègre le témoin contrôlé de fuite d'information dans les exercices FR/EN existants. Le rendu complet du site et l'audit navigateur ont réussi sur le head technique de J11–12 ; la revue humaine globale reste dans #2407.
4. **J11–12 :** [PR #2412](https://github.com/JM-Brun/llm-lab/pull/2412) est fusionnée. Les pages Deepen FR/EN, le manifeste, le rendu explicite, la sidebar et les artefacts canoniques de la carte sont synchronisés. Contrôles sur le head propre : 969 tests réussis, contrôles Python/domaines et rendu Quarto réussis, audit Playwright réussi. Quatre signalements Axe concernent des pages existantes RoPE/Transformer, hors de J11–12 ; ils ne sont pas bloquants. Les issues #1676/#1677 sont closes comme tâches techniques, sans approbation humaine.
5. **J24 :** la paire quantization et son modèle existent. L'admission technique est en cours dans une PR dédiée : statut `published`, manifeste, rendu explicite, navigation Deepen et régénération des artefacts canoniques. Ne pas confondre cette admission avec la revue humaine finale #2407.
6. **Réconciliation finale de collection :** synchroniser manifeste, modèles, liens, navigation, statuts de publication et issues après les décisions et intégrations. Ne pas refaire les audits source-level ou calculs déjà validés sans signal concret.
7. **Dernière étape seulement :** lancer #2407 sur le site effectivement publié, réutiliser les preuves techniques existantes, consigner les observations et router les corrections vers leurs propriétaires.

**Contraintes d'exécution :** ne pas dépendre de GitHub Actions tant que les crédits des dépôts privés sont indisponibles ; ne pas demander au propriétaire d'exécuter des commandes locales. Les contrôles techniques non exécutés doivent rester explicitement indiqués comme tels.

---

## Point de contrôle opérationnel — 2026-12-14

La PR documentaire [#2249](https://github.com/JM-Brun/llm-lab/pull/2249), qui consolidait le contrôle des 48 destinations FR/EN et les arbitrages de collection, a été fusionnée le 14 décembre. Elle ne modifiait ni les pages, ni le manifeste, ni le rendu ou la navigation. La PR ouverte #2247 porte sur les tests de bascule de sidebar Understand/Review et n'est pas un chantier éditorial du calendrier.

**Mise à jour J11–12 :** les quatre pages Deepen FR/EN sont désormais présentes sur `main`. Les défauts de rendu mathématique et de tableaux mobiles ont été corrigés dans #2208 ; la précision sur le domaine des invariances à epsilon nul pour J12 a été intégrée dans #2245. Le contrôle scientifique du 14 décembre n'a identifié aucun défaut mathématique supplémentaire : la dérivation du Jacobien et les témoins scalaires de J11 sont cohérents ; les invariances et calculs de J12 sont cohérents. La correction typographique `\(\epsilon=0\)` des tableaux FR/EN de J12 a été intégrée par [PR #2284](https://github.com/JM-Brun/llm-lab/pull/2284), fusionnée après succès des tests, contrôles Python/domaines, rendu Quarto/audit navigateur bilingue et Secret Scanning. Cette PR ne modifie aucun statut de page ou de manifeste. Les pages restent toutefois hors de `project.render` et de la navigation publique, avec `page_status: in-progress`. Le reliquat est la lecture éditoriale du propriétaire et la décision d'admission/publication ; il ne s'agit plus d'une autorisation de création.


Le manifeste `data/calendars/advent-2026.yml` a été confronté aux 48 destinations `lesson_page` FR/EN des 24 portes : 18 paires de fichiers existent (J01–08, J11–12, J17–24) ; les six paires absentes (J09–10, J13–16) correspondent exactement aux entrées `page_status: create`. Ce contrôle vérifie la cohérence fichier/manifeste, pas l'acceptation éditoriale ni la validité d'une destination Deepen.

### Priorités réellement ouvertes

- **J07 et J13–18 :** conflit de collection, pas manque de fichiers. Les audits propriétaires concluent à la réutilisation de ressources existantes pour une partie du contenu, mais plusieurs destinations actuelles sont des leçons Understand ou Practice et ne satisfont donc pas à elles seules la promesse d'une histoire Deepen autonome par porte. Ne pas remapper une page Deepen large ou facultative par simple commodité ; arbitrage explicite du propriétaire requis.
- **J09 :** seul candidat distinct identifié dans ce lot : interprétation Gibbs/Boltzmann, fonction de partition (Z) et identité (H(p)=\log Z+\beta\mathbb{E}_p[E]). La question doit être reformulée autour de cet objectif, puis approuvée avant toute création.
- **J10 :** le témoin contrôlé de fuite dans le graphe de calcul est reproductible, mais chevauche la leçon causale ; extension Practice préférable à une seconde leçon, sous réserve d'arbitrage.
- **J13–16 :** perplexité, température, top-k/top-p et greedy/beam sont déjà traités par les leçons canoniques et Practice. Aucun résultat Deepen distinct n'est établi ; ne pas créer les six fichiers FR/EN absents pour reproduire ces contenus.
- **J17 :** réutiliser `cross-entropy` ; le codage, KL, le regret et l'exercice numérique sont déjà intégrés. Ne pas créer de doublon.
- **J18 :** ne pas répéter la règle de chaîne ni l'exercice Practice. Une histoire Deepen distincte reste candidate si elle traite la plage représentable de float64, la perte d'information au sous-flux et le calcul direct du log-softmax ; voir la proposition détaillée dans #1683. Aucun fichier ni manifeste ne doit être créé avant arbitrage.
- **J19–22 :** intégration technique des récits/pages et contrôles déjà réalisés ; reliquat éditorial du propriétaire. Pour J19, J20 et J22, conserver séparément le statut de publication et le libellé visible « aperçu » à arbitrer.
- **J23 :** réutilisation de `rag-memory-boundaries` ; aucun second contenu RAG justifié par l'audit actuel.
- **J24 :** leçon quantification FR/EN présente dans les sources, mais toujours planifiée et hors rendu/navigation publics ; lecture éditoriale puis décision d'admission distincte.

Aucun statut du manifeste, fichier QMD, liste `project.render`, navigation ou publication n'a été modifié par ce contrôle. Le commentaire de vérification fichier/manifeste est consigné dans [#1513](https://github.com/JM-Brun/llm-lab/issues/1513#issuecomment-7678022525). Les issues propriétaires restent les sources des preuves détaillées.

---

## Mise à jour opérationnelle — réconciliation des portes 01–18 (2026-12-09)

Cette section est le snapshot courant des issues propriétaires #1653 et #1666–#1683. Elle complète les sections historiques plus bas sans les réécrire. Les commentaires de synthèse correspondants sont consignés dans [#1513](https://github.com/JM-Brun/llm-lab/issues/1513#issuecomment-7565526922), et les précisions de statut dans les issues individuelles.

### Décisions et reliquats par lot

| Portes | État technique confirmé | Prochaine action réelle |
|---|---|---|
| 01 | PR #1896 intégrée. Le propriétaire a explicitement demandé de préserver la densité et l'intégralité du contenu. Heaps et richesse lexicale restent des approfondissements séparés. | Lecture finale et décision de statut ; provenance des médias via #156 ; migration des exercices Heaps vers Practice suivie séparément. |
| 02 | PR #1932 et #2010 intégrées ; distinction surprisal / entropie / NLL préservée. Aucun déplacement de contenu n'est justifié. | Inspection ciblée du rendu publié FR/EN, puis décision éditoriale. La porte reste intacte ; les calculs détaillés restent dans Practice. |
| 03 | PR #2093, #2086 et #2184 intégrées ; clarification tokenizer/compression et libellé d'audit cohérents. | Décision explicite de réutilisation autonome de `tokenizer-design-evaluation`. |
| 04 | Clarifications scientifiques, figures XOR responsives et définition du vecteur d'activation intégrées. | Décision explicite de réutilisation de la page avancée comme porte autonome ; ne pas réécrire la page. |
| 05 | Contraste contrôlé `bank` et validations techniques intégrés. La page avancée est plus large que le résultat de la porte. | Décider si cette page est la destination Deepen autonome avec le contraste comme point d'entrée, ou seulement une référence ; ne pas créer de copie. |
| 06 | Modèle #2165 et correction #2155 intégrés ; 180 cas navigateur sans échec, 51/51 MathJax par langue et aucune équation débordante. Destination Practice vérifiée via PAGE-MAP. | Lecture éditoriale et décision de publication. Les pages restent planned et le manifeste in-progress ; ne pas modifier le render set. |
| 07 | La décision antérieure réutilise la leçon Understand Q/K/V et maintient l'approfondissement avancé facultatif. | Conflit réel avec l'invariant des 24 stories Deepen : le propriétaire doit réviser explicitement la question pour faire de l'approfondissement avancé la story, ou réviser le contrat/la sélection des portes. Pas de remappage silencieux. |
| 08 | Dérivation et simulation cohérentes sous les hypothèses explicites ; le tableau et le micro-atelier suffisent, histogramme redondant écarté par défaut. | Inspection publiée FR/EN ciblée, puis décision de réutilisation de la leçon comme destination. |
| 09 | La seule contribution distincte identifiée est Gibbs/Boltzmann, la fonction de partition \(Z\) et l'identité entropie–énergie ; la question actuelle sur la température chevauche la leçon de décodage. | Reformuler la question et faire approuver ce périmètre avant tout modèle ou page. Garder le témoin unique \(z=(\ln 6,\ln 2,0,0)\). |
| 10 | Le masque causal et l'invariance de préfixe sont déjà traités par Understand et Practice. | Réutilisation de `causal-masking` recommandée ; décider si le témoin d'ouverture d'une arête future mérite une extension Practice. Aucune seconde leçon. |
| 11 | Pages Deepen FR/EN créées (#2207), corrigées après inspection visuelle (#2208) ; contrôles techniques réussis. | Lecture éditoriale du propriétaire, puis décision d'admission dans le rendu et la navigation. |
| 12 | Pages Deepen FR/EN créées (#2207), corrigées (#2208) ; domaine des invariances à ε = 0 précisé dans #2245 ; contrôles techniques réussis. | Lecture éditoriale du propriétaire, puis décision d'admission dans le rendu et la navigation. Le titre corrigé est intégré. |
| 13 | PPL, tokenisation et comparabilité déjà couverts par `vraisemblance/likelihood`. Aucun récit autonome comparatif distinct n'est établi. | Ne pas créer de seconde définition ; décider si un protocole comparatif réellement distinct justifie une story ou si la porte/la collection doit être révisée. |
| 14–16 | Température, top-k/top-p, greedy/beam et leurs exemples sont déjà couverts par `decoding-strategies` et Practice. | Ne pas créer trois pages redondantes ni compter la même page trois fois. Décider d'un nouvel objectif démontrable ou réviser la sélection/le contrat. |
| 17 | Cross-entropy, codage, KL et regret sont déjà dans la leçon canonique et Practice. | Ne pas recopier ces contenus ; décider si un résultat Deepen autonome existe ou réviser la porte/la collection. |
| 18 | Règle de chaîne et scoring déjà couverts ; sous-flux numérique déjà illustré dans Practice. | Ne créer une story que si la stabilité numérique devient un argument Deepen distinct ; sinon arbitrer la porte/la collection. |

### Ordre d'exécution sans dépendances artificielles

1. **Portes 01–08 :** les corrections techniques générales sont intégrées. Avancer sur les inspections publiées ciblées et les décisions de réutilisation, sans répéter les audits déjà réussis. Préserver impérativement le contenu accepté des jours 01 et 02.
2. **Portes 09–12 :** J09 attend une reformulation et une approbation de son périmètre ; J10 relève d'une réutilisation/éventuelle extension Practice ; J11–12 sont rédigées et techniquement corrigées, en attente de lecture éditoriale et d'admission/publication.
3. **Portes 13–18 :** pas de rédaction par défaut. Les audits ont identifié des recouvrements substantiels ; le propriétaire doit décider entre un résultat autonome réellement distinct et une révision explicite de la sélection ou du contrat de collection.
4. **Après arbitrage seulement :** réconcilier en une seule passe les destinations et `page_status` du manifeste, les pages, les liens de navigation et les issues. Ne jamais modifier le manifeste pour faire disparaître artificiellement une exception.

### Frontières de validation

- CI verte, PR fusionnée, modèle intégré, page disponible et validation mathématique sont des preuves techniques distinctes ; aucune ne vaut approbation éditoriale.
- Les contrôles navigateur déjà réussis ne sont pas à répéter sans régression ou changement de rendu.
- Aucun test novice externe ni campagne de lecteurs n'est planifié.
- Ne pas créer de nouveaux registres, checklists ou modèles par symétrie. Les issues propriétaires restent responsables des preuves détaillées.

---

## Mode de pilotage — règle de priorité

Ce document est le **point d'entrée opérationnel unique**. Il indique l'ordre du travail et les dépendances ; il ne remplace ni le manifeste, ni les issues propriétaires, ni les modèles individuels.

### Track principal

Le track principal est la livraison éditoriale des 24 portes, sans supposer que les portes forment une chaîne de prérequis. Une porte avance dès que ses propres conditions sont réunies ; elle n'attend pas la résolution d'un audit transversal sans dépendance directe.

Ordre de traitement pour chaque porte :

1. **Décider le périmètre** : question, apport distinct, relation aux ressources existantes et destination Deepen effective. Une réutilisation n'est validée que si elle respecte le contrat de collection et l'unicité des destinations.
2. **Établir le modèle Content / Meta** : uniquement pour une histoire acceptée ou une création explicitement décidée. Ne pas produire de modèle par symétrie.
3. **Constituer / compléter les preuves** : sources, calculs, hypothèses, limites, comparaison avec l'existant et provenance.
4. **Rédiger ou adapter FR/EN**, puis vérifier la parité conceptuelle.
5. **Valider le contenu** : raisonnement scientifique, exemples, calculs, citations, frontières avec Understand / Build / Practice.
6. **Valider l'intégration** : identifiants de pages, métadonnées, manifeste, liens, rendu FR/EN, navigation et accessibilité pertinente.
7. **Faire la lecture éditoriale propriétaire** et consigner une décision explicite : accepté, à corriger ou différé.
8. **Publier / fermer** uniquement après satisfaction des critères concernés et mise à jour des preuves dans l'issue.

Les portes déjà prêtes à avancer peuvent suivre ces étapes sans attendre les portes en arbitrage. Le calendrier est une collection indépendante, pas un pipeline global qui impose de bloquer tout le lot sur la porte la plus difficile.

### Audits latéraux : utiles, bornés, non bloquants

Les audits transversaux sont une **voie latérale de qualité**, pas un second track ni une condition préalable générale. Ils peuvent être déclenchés pendant le travail lorsqu'un contrôle ciblé révèle un risque concret : incohérence de destination, erreur scientifique, lien cassé, statut trompeur, défaut de rendu, divergence FR/EN, problème d'accessibilité, provenance incertaine ou contradiction entre issue et manifeste.

Chaque constat est trié immédiatement :

- **Bloquant pour la porte concernée** : défaut qui invalide son raisonnement, son contenu, sa destination ou son intégration. Corriger avant de déclarer cette porte terminée.
- **Correction marginale et locale** : amélioration précise qui peut être faite sans déplacer le périmètre ni réécrire une page saine. La traiter dans une petite PR si le coût est faible ; sinon la consigner dans l'issue et poursuivre.
- **Hors périmètre / transversal** : sujet utile mais sans dépendance sur la porte en cours. Ouvrir ou enrichir une issue existante, préciser le déclencheur et l'impact, puis reprendre le track principal.
- **Audit non concluant** : noter ce qui manque et le niveau d'incertitude ; ne pas transformer une absence de preuve en défaut ni lancer une refonte exploratoire.

Un audit ne suspend le track principal que si son résultat remet directement en cause une condition nécessaire de la porte en cours ou une règle de collection. Toute correction doit rester proportionnée : préserver le contenu validé, éviter les réécritures de confort et déplacer les éléments utiles plutôt que les supprimer.

### Règle de non-répétition et de clôture

Avant tout nouvel audit, lire l'issue propriétaire et les preuves des PR déjà fusionnées. Réutiliser les résultats existants ; ne refaire un contrôle que si le périmètre a changé, si le rendu final n'a pas été vérifié, ou si un défaut reproductible est signalé.

Une porte est techniquement intégrée lorsque ses fichiers, métadonnées, liens et rendus requis sont cohérents. Elle n'est éditorialement acceptée qu'après décision explicite du propriétaire. La collection n'est close que lorsque les 24 portes ont une décision documentée, que le contrat des 24 destinations effectives est satisfait ou explicitement révisé, et que les statuts du manifeste, des pages, de la navigation et des issues concordent.

### Séquence de travail à date

1. **Consolider le pilotage** : ce document prime sur les anciens comptes rendus ci-dessous ; les sections historiques restent utiles pour la provenance mais ne constituent pas une liste de tâches actuelle.
2. **Traiter les portes selon leurs dépendances réelles** : arbitrages de destination d'abord ; modèles et rédaction seulement après décision ; conserver les contenus déjà validés.
3. **Faire les audits latéraux au fil de l'eau** : corriger les défauts bloquants ou marginaux à faible coût ; isoler le reste dans les issues sans immobiliser les portes indépendantes.
4. **Réconcilier la collection à intervalles utiles** : contrôler le manifeste, les destinations Deepen distinctes, les modèles acceptés, les statuts de publication et les liens de navigation ; ne pas lancer de grand audit répétitif sans signal.
5. **Clôturer par preuves** : chaque issue indique ce qui a été fait, ce qui reste, les validations réellement exécutées et la décision propriétaire.


## État détaillé de la collection — 2026-12-09

### Collection invariant requiring reconciliation

The collection model promises `one door → one autonomous story → one permanent Deepen page`. The manifest's `lesson_page` is currently used for both Understand and Deepen destinations, while `story_page` identifies a separate calendar narrative. This is a field-semantics issue, not a reason to weaken the 24-story promise.

The effective door destination must always be Deepen and must be unique across the 24 doors:
- If `story_page` exists, it is the Deepen story; `lesson_page` remains the canonical explanatory reference (which may be Understand).
- If `story_page` is absent, `lesson_page` itself must be Deepen.
- No two doors may count the same effective Deepen page as two independent stories. A shared canonical reference is allowed only when each door still has its own distinct Deepen story.
- A door must never terminate at an Understand page alone or at Practice alone.

| Door | Current exception | Required reconciliation |
|---:|---|---|
| 07 | `queries-keys-values` is Understand; no `story_page` is declared. `queries-keys-values-advanced` is a published Deepen page, but the latest re-audit in #1672 confirms that the issue's explicit editorial decision was to keep it optional and reuse the core Q/K/V lesson. | **Not resolved by automatic remapping.** Promoting the advanced page to `story_page` would change the intended level and the existing decision. The owner must either explicitly revise the door's scope to make the advanced treatment its autonomous story, or arbitrate an exception/revision to the collection promise. Until then, the current Understand-only destination does not satisfy the 24-Deepen invariant. |
| 13 | The manifest still declares absent `fr/en/perplexity` targets (`page_status: create`). The canonical PPL definition and comparison caveats already live in `vraisemblance/likelihood` (Understand); no PPL-specific Deepen page exists. #1678's latest audit finds no demonstrated distinct narrative. | **No page creation authorized.** A controlled comparison protocol is methodologically sound, but a worked comparison alone belongs in Practice unless it yields a new generalizable argument. The owner must identify such an argument or arbitrate a change to the slate/collection promise. The Day 03 tokenizer-count experiment is not reusable. |
| 17 | `cross-entropy` is Understand. Its coding interpretation, KL identity and support conditions were integrated into that canonical lesson; the worked numerical exercise is in Practice. #1682's latest re-audit rejects `language-modeling-math` as an automatic destination: the coding example is only one section of a broader Deepen page. | **No automatic remapping.** The original no-duplicate decision remains sound, but the current Understand destination does not satisfy the Deepen invariant. The owner must either define a genuinely autonomous coding-regret story without duplicating the integrated lesson, or arbitrate a collection/slate revision. |
| 18 | `vraisemblance/likelihood` is Understand; the chain-rule identity and generic product-to-log-sum derivation already exist in Deepen context, while the finite-precision underflow experiment is in Practice. #1683 explicitly says that `language-modeling-math` is not demonstrated to be an autonomous numerical-stability story. | **No automatic remapping.** Retain a distinct story only if finite-precision failure and log-domain accumulation can be developed as a substantive Deepen argument without copying Practice. Otherwise the owner must arbitrate a collection/slate revision; do not count the broad `language-modeling-math` page as this door's story by default. |

**Collection-level arbitration required — Days 07 and 13, 17–18:** the latest owner-issue audits show a real structural conflict, not merely missing technical work. The existing no-duplicate decisions are valid for the lesson content, but the current Understand-only destinations do not meet the separate 24-distinct-Deepen-story promise. Existing Deepen pages must not be assigned to these doors just to make the count pass: the candidate pages have been checked and rejected as automatic mappings because their scope or intended level does not match the door's autonomous question. The owner must decide whether to create a genuinely distinct story, revise the affected door's question/scope, or explicitly revise the collection contract/slate. Until that decision, keep the current content and manifest unchanged; record these doors as unresolved rather than pretending that reuse has closed them. This arbitration is independent of the doors that can progress in parallel.

**Collection-level arbitration required — Days 14–16:** the manifest still declares `temperature-sampling`, `top-k-top-p-truncation` and `greedy-and-beam-search` as `page_status: create`, but these proposed QMD destinations are absent. The latest source-level audits in #1679–#1681 establish that the current Deepen page `decoding-strategies` already contains the core conceptual outcomes for all three doors, and the linked Practice exercises cover the obvious worked examples. Therefore, neither three aliases to one page nor three new pages repeating those explanations are justified.

- **14 — Temperature:** fixed-logit probability calculations and a theoretical explorer already exist in the lesson; GE-F covers a worked distribution. Repeated sampling would mainly demonstrate empirical convergence to the known categorical distribution, with finite-sample variation. That is useful Practice material, but no additional inferential result has yet been demonstrated for a separate Deepen story.
- **15 — Top-k / top-p:** the lesson and GE-G already compare retained sets, cumulative mass and renormalized probabilities. The proposed alternate distribution reproduces the same pedagogical result. Another distribution or parameter sweep would be Practice, not a distinct story.
- **16 — Greedy / beam search:** the lesson already contains the exact finite probability-tree counterexample showing that the locally preferred first token need not lead to the highest-probability complete sequence, then explains beam search, pruning and length bias. A probability-versus-task-utility story would change the question and needs an explicit utility definition and defensible evaluation protocol; merely repeating that likelihood is not answer quality is insufficient.

**Disposition:** do not create the three proposed pages and do not mark the doors complete by shared-page reuse. The owner must decide whether any door can be reframed around a genuinely new, evidence-backed question, or whether the approved slate / 24-distinct-story promise needs explicit revision. Until then, retain the current content and manifest state; these are editorial collection decisions, not technical blockers for independent doors.

### Doors that can progress without further technical audit

The following doors have a concrete next action. These actions are independent: none requires waiting for the unresolved destination choices in 07 or 13–18.

| Doors | Verified state | Next action | What must not happen by default |
|---|---|---|---|
| 01 ([#1653](https://github.com/JM-Brun/llm-lab/issues/1653)) | Zipf story and optional Heaps/lexical-richness branches are integrated. The owner has explicitly accepted preserving the current content and its density; remaining work is final editorial reading, targeted published FR/EN inspection and media-rights routing through #156. | Owner completes the final read and targeted rendered inspection; route any media-rights question to #156. Keep Heaps and lexical-richness as optional branches. | Do not shorten or redistribute the accepted story, duplicate Practice work, or infer final approval from technical checks. |
| 02 ([#1666](https://github.com/JM-Brun/llm-lab/issues/1666)) | Story is editorially frozen; content revisions and visual opening are integrated. The remaining gate is the owner's inspection of the deployed FR/EN pages and explicit final decision. The Skeleton View interaction gate is separately owned by #2072. | Owner performs the bounded published-page review (render, zoom/reflow, keyboard and visible scroll behavior) and records the decision. | Do not rewrite the story or bundle the separate Skeleton View extension into this door's acceptance. |
| 03–05 ([#1667](https://github.com/JM-Brun/llm-lab/issues/1667), [#1668](https://github.com/JM-Brun/llm-lab/issues/1668), [#1669](https://github.com/JM-Brun/llm-lab/issues/1669)) | Technical content and rendered checks are integrated. The remaining issue is editorial: whether each existing canonical Deepen lesson is a suitable autonomous destination. Day 05's advanced page is broader than the controlled `bank` contrast, so suitability must be decided rather than assumed. | Owner makes three explicit reuse decisions independently, then reconciles the corresponding manifest states. | Do not create duplicate lessons, infer acceptance from page availability, or treat a broad advanced page as an autonomous story without checking its fit. |
| 08 ([#1673](https://github.com/JM-Brun/llm-lab/issues/1673)) | `attention-score-scaling` is the canonical Deepen destination. The derivation and hypotheses are checked; a new figure is not justified by current evidence. Remaining work: targeted inspection of the published FR/EN rendering, then explicit owner reuse/acceptance decision. | Inspect equations, table, code, links and mobile layout in the published pages; owner records the reuse decision. | Do not repeat the mathematical audit, add the redundant histogram, or change `reuse-audit` before the owner decision. |
| 09 | The Gibbs/Boltzmann formulation is distinct from the existing temperature lesson only if the partition function `Z` and `H(p)=ln Z+β E_p[E]` are the learning outcomes. One verified witness is already consolidated in #1674: `z=(ln 6, ln 2, 0, 0)`, `E=-z`, three temperatures. | Owner decides whether to reframe the door question around the partition function and entropy–energy identity, then authorize a distinct Deepen page. | Do not reuse the current temperature-concentration question unchanged, add another numerical witness, or draft before the scope decision. |
| 10 | The single-edge mask intervention is reproducible, but the canonical lesson and Practice already establish the same prefix-dependence invariant. #1675 recommends no second Deepen page. | Owner decides whether the compact intervention is worth adding to the existing `causal-masking` Practice page; if accepted, use the consolidated minimal witness and make a separate bounded Practice change. | Do not create a second causal-masking explanation or treat graph dependence as statistical causality / train-test leakage. |
| 11 | Owner approved the FR/EN Deepen creation on 2026-12-09. The first bilingual draft derives the local residual Jacobian, composes state-dependent Jacobians, distinguishes the forward derivative from the transposed operator on column gradients, and retains all three scalar counterexamples. | Review the draft against `day-11-model.md`; check equations, language parity and internal links. Its page-map status is `planned`, while the manifest page_status is `in-progress`. Keep it outside `project.render` and public navigation until rendered checks and owner acceptance are complete. | Do not repeat the completed math audit, redraw the block anatomy, or claim residual connections guarantee gradient preservation or convergence. |
| 12 | Owner approved the FR/EN Deepen creation and corrected title on 2026-12-09. The first bilingual draft reconstructs both operators on the same vector, fixes the feature axis and population variance, proves the translation/scale invariances, and states the exact effect of positive ε. | Review the draft against `day-12-model.md`; check equations, language parity, internal links and rendered output before adding it to `project.render` or public navigation. | Do not restore the old “changing coordinates / better learning” framing, conflate operator choice with placement, or infer universal optimization benefits from algebraic invariances. |
| 19–20 ([#1684](https://github.com/JM-Brun/llm-lab/issues/1684), [#1685](https://github.com/JM-Brun/llm-lab/issues/1685)) | FR/EN stories, distinct Deepen destinations and individual Content / Meta models are integrated. The technical/render checks are documented in #1684–#1685. | Owner's final editorial read. In that same decision, resolve the visible “preview in progress” label, which conflicts with status: published in both languages. | Do not rerun the full technical audit or silently remove the preview label. |
| 21 ([#1686](https://github.com/JM-Brun/llm-lab/issues/1686)) | double-descent is the effective Deepen destination; its Content / Meta model is integrated. The page metadata says published; the visible FR/EN subtitle still says “preview in progress”. | Owner's editorial read and explicit decision on that label; reconcile the manifest's in-progress state only as part of the publication decision. | Do not create a second story page or infer editorial acceptance from the page metadata. |
| 22 ([#1687](https://github.com/JM-Brun/llm-lab/issues/1687)) | Distinct FR/EN story_page, canonical scaling-laws reference and Content / Meta model are integrated. The page metadata says published; the visible FR/EN subtitle still says “preview in progress”. | Owner's final editorial read and explicit decision on the label. | Do not duplicate the scaling-laws lesson or remove the label without approval. |
| 06 ([#1671](https://github.com/JM-Brun/llm-lab/issues/1671)) | Story FR/EN and model are integrated; scientific, Practice-link and preview/browser checks are documented. Pages remain planned; manifest in-progress. | Owner's editorial read, then decide whether to admit the pages to the published render/navigation set. | Do not repeat the scientific or destination audit; do not publish implicitly. |
| 24 ([#1689](https://github.com/JM-Brun/llm-lab/issues/1689)) | FR/EN quantization draft and Content / Meta model are integrated. Numerical review is documented; pages remain planned, outside the published render set; manifest create. | Owner's read of the draft. If accepted, prepare a separate publication PR covering status, render set, navigation and generated projections, followed by rendered checks. | Do not add a figure by default, publish, or change the manifest before approval. |
| 23 ([#1688](https://github.com/JM-Brun/llm-lab/issues/1688)) | Existing FR/EN rag-memory-boundaries page and controlled experiment already cover the proposed contribution. | Owner's explicit acceptance of direct reuse; then reconcile the manifest/issue status. | Do not create another story, model or Practice catalogue unless a distinct learning result is identified. |

**Shared editorial discrepancy (19–22):** the phrase “preview in progress” is present in the visible bilingual page content while the page metadata is published. It may be an intentional marker of pending owner review, but its meaning is not documented. Treat this as one grouped owner decision, not four technical defects. A single decision can authorize consistent, bounded corrections across the affected FR/EN pages; until then, preserve the current text and metadata.

Doors 19–22 can therefore proceed directly to owner review. The calendar's unresolved destination decisions for 07 and 13–18 do not block these reviews, nor do these reviews block work on the unresolved doors.


### Individual Content / Meta model coverage

A repository-tree inventory finds individual model files for 12 of the 24 doors:

- Present: 01, 02, 03, 04, 06, 11, 12, 19, 20, 21, 22, 24.
- Absent under the conventional `docs/advent-calendar-pilots/day-NN-model.md` path: 05, 07, 08, 09, 10, 13, 14, 15, 16, 17, 18, 23.

The collection contract requires a separate Content / Meta model for each accepted story. Do not create the twelve missing files mechanically: first resolve whether each door has a distinct Deepen story and destination. For an accepted reuse, the model can remain concise but must record the story's own question/contribution, its canonical reference, destination, concepts and provenance without copying the reused lesson.

## Journal de consolidation — 2026-12-09 (historique)

The calendar remains a collection of 24 independent stories, not a second prerequisite sequence. Separate canonical lesson reuse, optional calendar story, Practice destination, technical availability and owner editorial approval.

### Immediate decisions — Days 09–16

| Day | Owner | Current evidence and next action |
|---|---|---|
| 09 — Softmax / statistical physics | [#1674](https://github.com/JM-Brun/llm-lab/issues/1674) | A fixed-logit numerical witness now calculates the Gibbs weights, partition function, probabilities and entropy at three temperatures. A distinct lesson is justified only if the partition function and entropy–energy identity are explicit learning outcomes; otherwise reuse `decoding-strategies`. Owner decision remains open. |
| 10 — Causal information barrier | [#1675](https://github.com/JM-Brun/llm-lab/issues/1675) | The controlled one-entry mask intervention is reproducible, but extends the existing `causal-masking` lesson. Default destination: a compact Practice extension, not a second Deepen lesson. Owner decision remains open. |
| 11 — Residual Jacobians | [#1676](https://github.com/JM-Brun/llm-lab/issues/1676) | The Content / Meta model is integrated on main via #2168. A distinct Deepen outcome is defensible: derive (J_l=I+J_{F_l}(x_l)), compose state-dependent Jacobians and examine scalar counterexamples. Owner must decide whether to create the FR/EN lesson. |
| 12 — LayerNorm / RMSNorm | [#1677](https://github.com/JM-Brun/llm-lab/issues/1677) | The Content / Meta model is integrated on main via #2168. A distinct Deepen outcome is defensible: reconstruct both operators and prove their invariances, including the exact role of epsilon. Owner must decide whether to create the FR/EN lesson. |
| 13 — Perplexity | [#1678](https://github.com/JM-Brun/llm-lab/issues/1678) | The Understand lesson already covers PPL, geometric-mean interpretation, tokenizer/normalization caveats and limits of interpretation. No existing PPL-specific Deepen page or distinct generalizable comparison result has been demonstrated. A paired numerical comparison by itself is Practice, not a Deepen story. | Owner must either define a genuinely new question about cross-tokenizer comparability with a substantive result, or arbitrate a slate/collection-contract revision. Do not reuse the Day 03 token-count experiment or create a second PPL definition. |
| 14 — Temperature | [#1679](https://github.com/JM-Brun/llm-lab/issues/1679) | `decoding-strategies` already covers fixed-logit probability changes, temperature regimes, entropy and sampling interpretation; GE-F covers the worked distribution. Empirical frequencies mainly illustrate finite-sample convergence to that known categorical distribution and do not yet establish a distinct Deepen result. | Owner decides whether a genuinely new inferential question exists; otherwise revise the door/slate rather than create a duplicate page. Do not treat repeated sampling or a parameter sweep as a separate story. |
| 15 — Top-k / top-p | [#1680](https://github.com/JM-Brun/llm-lab/issues/1680) | `decoding-strategies` and GE-G already compare retained sets, cumulative mass, renormalization and edge cases. Alternate distributions or parameter sweeps reproduce the same pedagogical result. | Owner must either identify a distinct generalizable question or arbitrate a slate/collection-contract revision. Do not create a second explanation or count shared reuse as a distinct story. |
| 16 — Greedy / beam search | [#1681](https://github.com/JM-Brun/llm-lab/issues/1681) | The lesson already contains the finite probability-tree counterexample, beam width, pruning and length bias; Practice covers worked extensions. A probability-versus-task-utility story would change the question and needs an explicit utility definition and defensible evaluation protocol. | Owner must decide whether to approve that genuinely new question or revise the slate/collection contract. Do not repeat the existing counterexample or use “likelihood is not answer quality” as a story without an operational utility measure. |

### Later doors — preserve completed work

- **17 — Cross-entropy as code length (#1682):** the canonical Understand lesson and Practice already integrate the coding interpretation, KL identity, support conditions and worked calculation. The published `language-modeling-math` page is a broad Deepen resource whose coding example is only one section; the latest re-audit does not justify assigning it automatically as Day 17's autonomous story. Owner must either define a distinct coding-regret argument beyond the integrated material or arbitrate a slate/collection-contract revision.
- **18 — Log-likelihood and sequence products (#1683):** the canonical likelihood lesson and Practice already cover chain-rule factorization, product-to-sum conversion and finite-precision underflow. `language-modeling-math` supplies chain-rule context but is not an autonomous numerical-stability story. Retain a separate story only if it develops finite-precision failure and log-domain accumulation as a substantive Deepen argument without copying Practice; otherwise owner arbitration of the slate/collection contract is required. Do not remap either door automatically or count the same Deepen page twice.
- **19–22:** bilingual stories and technical integration are reported complete in the owning issues; remaining work is owner editorial reading, not repeated technical audits.
- **23:** FR/EN audit finds the existing `rag-memory-boundaries` lesson already covers the proposed outcome and controlled experiment. Reuse it; no second lesson or separate story by default. Owner acceptance remains open in #1688.
- **24:** quantization lesson sources are integrated but remain planned and outside the published render/navigation. Publication requires a separate owner-approved change.

### Operating constraints

1. Read the owning issue before changing a door; this handoff is a router, not a parallel checklist.
2. Do not modify manifest status, render membership or navigation based solely on a merged model/PR or green CI.
3. Do not create a page for a `create` status until the owner has explicitly approved the distinct learning outcome.
4. Keep Practice experiments separate from Deepen explanations.
5. Preserve the independence of the 24 doors; calendar order is editorial, not a prerequisite chain.
6. Reconcile collection crosswalks only from explicit canonical registry references; never infer concepts or relations from titles or prose mentions.

## Canonical documents and ownership

- [Editorial specification](advent-calendar-editorial-redesign.md): independent-story promise, audience, slate and production principles.
- [Collection Content/Meta model](advent-calendar-model.md): shared model and 24-door index; it references, but does not replace, the canonical manifest and concept registry.
- [Canonical manifest](../data/calendars/advent-2026.yml): day order, questions, destinations, statuses and explicit crosswalk references.
- [Novice-review protocol](advent-calendar-novice-review.md): historical methodology only. No independent reader sessions, external pilot or campaign are planned.
- [Pilot content drafts](advent-calendar-pilot-content.md): editorial source material, not canonical lessons or a substitute for published pages.
- [Thematic landscape](advent-calendar-thematic-landscape.md): candidate reservoir only; it does not extend or modify the approved 2026 slate.

The superseded curriculum-summary design and earlier execution notes remain in the documentation archive.

## Journal de consolidation — 2026-12-08 (historique)

The immediate objective is **not to produce as many doors as possible**. It is to finish the first ten with defensible intellectual value, clear ownership, no duplicate lessons, and explicit separation between source correctness, technical availability, rendered review and editorial approval.

**Current validation baseline:** the tokenizer/compression clarification #2093 and operational handoff refresh #2110 were merged on 2026-12-07. The Day 03–04 clarification PR #2086 was merged on 2026-12-08 after its exact-head test suite, Python quality/domain checks, Quarto full render/browser audit and Secret Scanning passed. The handoff reconciliation PR #2112 and calendar gate reconciliation PR #2160 were also merged after their CI, Quarto site and Secret Scanning checks passed. PR #2160 records that the Day 02 Skeleton View technical pilot is complete while its rollout decision remains with the owner. These technical checks do not constitute editorial approval.

**Day 24 integration note:** PR #2111 merged the bilingual quantization lesson sources on 2026-12-08 (merge commit `f2dc408f928542a49d2608a503049b4b41e63918`). The FR/EN files deliberately remain `status:planned`, outside `project.render`, Deepen navigation and the published sidebar. Exact-head CI, Quarto site and Secret Scanning passed. This is source integration only; the remaining gate is the owner's editorial review. If approved, publish in a separate change that updates page status/navigation and regenerates canonical bilingual map projections. Do not treat the merge as publication or repeat completed technical checks without a specific defect.

### Priority 0 — close existing gates before expanding

1. **Day 02 Skeleton View pilot — #2072 / merged PRs #2073 and #2135.** The bilingual implementation and targeted browser/print validation are complete. On the exact final head of #2135, CI, Quarto site/browser audit and Secret Scanning passed. The inspected artifact [#48099784459](https://github.com/JM-Brun/llm-lab/actions/runs/48099784459) confirms FR/EN desktop/mobile rendering, 174/174 MathJax expressions, no page/console errors or horizontal document overflow, keyboard and emulated-touch scrolling of both table regions to their final columns, readable content with JavaScript disabled, and A4 PDF output in both languages. The pilot's technical gate is satisfied. The isolated unpublished Day 06 preview is also now covered without changing `project.render`: PR #2152 added the targeted render/browser path; PR #2155 corrected the mobile frequency-vector overflow and removed the internal draft label. PR #2155 merged at `3a80aa184423f52909cf8542b4b441e6ebe74872` after CI, Quarto and Secret Scanning passed. Its browser artifact reports 180 cases and zero failures; Day 06 FR/EN desktop/mobile has 51/51 MathJax expressions rendered per page and no display-math or document overflow. The two Skeleton regions on the Surprisal page reach their final columns by keyboard and touch (`scrollLeft = maxScrollLeft = 300`). Day 06 remains unpublished (`status: planned`; manifest `page_status: in-progress`) pending editorial approval. #2072 is open again only for the owner's explicit decision on whether to extend the component; do not start batch 1 before that decision. These automated checks do not establish complete accessibility or editorial approval.
2. **Day 03–04 tokenizer/geometry sequence — #1667, #1668, PRs #2093 and #2086.** Both clarification PRs are merged; there is no remaining technical PR blocker in this sequence.

   - **#2093 / Day 03 tokenizer-density and compression distinction:** merged 2026-12-07 at head `da7e5112d215d19cbea3d14977d12b614b204576`. It retains the distinction between segmentation density, UTF-8 byte length, token count, fixed-width token-ID storage and predictive binary code length, with bilingual compression-revision updates and tokenizer/Unicode cross-links. Its exact-head test suite passed (**877 passed, 1 skipped**) on [#47933985567](https://github.com/JM-Brun/llm-lab/actions/runs/47933985567); Python quality/domain checks passed, Secret Scanning [#47933985502](https://github.com/JM-Brun/llm-lab/actions/runs/47933985502) passed, and the Quarto full render/browser audit [#47933985621](https://github.com/JM-Brun/llm-lab/actions/runs/47933985621) passed.
   - **#2110 / operational handoff:** merged 2026-12-07. Its handoff update is superseded by this current snapshot where necessary; do not rely on its pre-merge status descriptions.
   - **#2086 / Day 03–04 clarifications:** merged on 2026-12-08 at 07:07 UTC. Day 03 adds a concise tokenizer pipeline (normalization, pre-tokenization, segmentation model/vocabulary, token IDs); Day 04 defines the activation vector and its token position, layer and hidden dimension, distinguishes it from a single neuron's activation, and explains why extraction point matters for probe interpretation. Bilingual generated-map projections were updated. The exact-head test suite [#47935855466](https://github.com/JM-Brun/llm-lab/actions/runs/47935855466) passed (**877 passed, 1 skipped**); Python quality/domain checks passed; Secret Scanning [#47935855467](https://github.com/JM-Brun/llm-lab/actions/runs/47935855467) passed; Quarto full render/browser audit [#47935855708](https://github.com/JM-Brun/llm-lab/actions/runs/47935855708) passed. This closes the technical integration sequence, not the editorial reuse decisions.
   
   **Do not modify Day 02.** Preserve Day 03's six multilingual studies, comparison protocol, metrics and conclusions. Preserve Day 04's XOR example and limitations, and the distinctions representation / decodability / functional use. The technical PR sequence is complete. Remaining: targeted published FR/EN inspection where needed and the owner's explicit reuse decisions in #1667 and #1668. Do not infer editorial approval from either merge.
3. **First-five collection review — #1664.** Reuse the page-specific evidence; do not repeat the audits. Remaining collection work is targeted rendered FR/EN inspection and explicit owner decisions on Day 03 and Day 04 reuse. Day 01 remains intact; Day 02 remains editorially frozen.

### Priority 1 — finish the first ten in coherent order

| Day | Owner | Current decision / next useful action |
|---|---|---|
| 01 — Zipf | [#1653](https://github.com/JM-Brun/llm-lab/issues/1653) | Preserve the complete story and its accepted 20-minute indicative duration. PR #1896 is merged. Remaining: targeted published FR/EN desktop/mobile inspection, route media rights to #156, and record the owner's explicit status decision. Do not shorten or redistribute content. |
| 02 — Surprisal | [#1666](https://github.com/JM-Brun/llm-lab/issues/1666) | Narrative is frozen. PRs #1932 and #2010 are integrated; Skeleton View #2073 is merged. Only fix reproducible scientific, calculation, rendering, navigation or accessibility defects. Complete the #2072 pilot gate first. |
| 03 — Tokenizer | [#1667](https://github.com/JM-Brun/llm-lab/issues/1667) | Reuse the existing tokenizer-design-evaluation lesson; no duplicate lesson. PRs #2093 and #2086 are merged, integrating the tokenizer-density/compression distinction, bilingual cross-links and concise tokenizer pipeline. Remaining: targeted rendered inspection if needed and the owner's explicit decision on standalone reuse. Preserve all six multilingual studies and methodological caveats. |
| 04 — Geometry of representations | [#1668](https://github.com/JM-Brun/llm-lab/issues/1668) | Preserve the mathematics and the distinctions representation / decodability / functional use. XOR responsive correction #2049 and the activation-vector clarification in merged PR #2086 are integrated. Remaining: targeted rendered inspection if needed and the owner's explicit decision on reuse of the existing lesson. Do not rewrite for symmetry. |
| 05 — Contextual representations | [#1669](https://github.com/JM-Brun/llm-lab/issues/1669) | Preserve the fixed-continuation controlled contrast and explicitly conceptual figure. PRs #1817 and #1831 are integrated; the FR/EN desktop/mobile browser artifact is inspected. Remaining: owner decision on autonomous reuse. Do not imply measured activations or create novice-review work; any owner-led manual accessibility observations belong to #1901. |
| 06 — Positional encoding as signal | [#1671](https://github.com/JM-Brun/llm-lab/issues/1671) | Owner approved the frequency-scale framing on 2026-12-08. Manifest question is aligned in FR/EN; story hook/title remains unchanged. Story remains unpublished: QMD front matter `status: planned`, manifest `page_status: in-progress`, outside `project.render`. Bilingual two-frequency example, phase/value table, cycles-vs-radians conversion and SVG are retained. PR #1826 moved the transfer exercise to existing Practice pages. PR #2131 fixed audit selection. The earlier 65/76 DOM-vs-Tab count was a selector/visibility discrepancy, not evidence of inaccessible controls. PR #2148 was correctly closed: planned pages must not enter the canonical render list. PR #2152 added an isolated preview path; PR #2155 fixed the mobile vector-equation overflow and removed internal draft wording, then merged after full validation. Final browser artifact: 180 cases, zero failures; FR/EN desktop/mobile each render 51/51 MathJax expressions with no display-math or document overflow, no console/page errors. The isolated preview preserves publication invariants. Remaining: owner editorial review and explicit publication decision; do not change status or render membership before approval. |
| 07 — Q/K/V | [#1672](https://github.com/JM-Brun/llm-lab/issues/1672) | The latest issue re-audit confirms the original decision: reuse the core Q/K/V Understand lesson and keep `queries-keys-values-advanced` optional. The advanced page is a valid Deepen resource but is not an automatic story destination because that would change the intended level and explicit reuse decision. This leaves a collection-contract conflict: the current door has no effective Deepen story. | Owner must explicitly choose between revising Day 07's scope to make the advanced treatment its story, or revising the slate/24-story contract. Preserve the current lesson and Practice links until that decision; do not remap silently or create a duplicate. Q/K/V interventions and q-vector lab change are integrated (#1887); browser evidence is centralized in #1901. |
| 08 — Attention scaling | [#1673](https://github.com/JM-Brun/llm-lab/issues/1673) | Keep reuse-audit. Source-level mathematical audit is complete: under zero means, unit variances, within-dimension independence and independence across dimensions, the dot-product variance is `d_k`; Gaussianity is used only for the reproducible simulation. Do not rewrite the derivation. The existing table and deterministic micro-workshop already communicate the variance scaling; the proposed histogram would only replot the same sample and is not justified by default. Remaining: inspect published FR/EN rendering and record the owner's reuse/acceptance decision. |
| 09 — Softmax and statistical physics | [#1674](https://github.com/JM-Brun/llm-lab/issues/1674) | The comparison with `probabilites` / `probabilities`, `entropy` and `decoding-strategies` confirms one distinct contribution: the Gibbs/Boltzmann rewriting (`E_i=-z_i`, `β=1/τ`, partition function `Z`) and the identity `H=log Z+β E_p[E]`, with the physical-analogy limits explicit. A fixed-logit witness and three-temperature table are now documented in #1674: `z=(ln 6, ln 2, 0, 0)`, with `Z`, `p` and `H` calculated in nats and the Gibbs identity checked numerically. Do not add a competing example or duplicate temperature sweep. If the owner retains the statistical-mechanics objective, the remaining work is to approve that exact scope before drafting. Do not repeat the softmax/temperature lesson. The mathematical identity is sound, but a standalone page is justified only if the partition function and entropy–energy identity are an explicit learning objective. If the goal is only temperature/softmax behaviour, reuse `decoding-strategies`. Owner approval is the remaining gate; manifest stays `create`. |
| 10 — Causal information barrier | [#1675](https://github.com/JM-Brun/llm-lab/issues/1675) | Existing bilingual `causal-masking` remains canonical for `j ≤ i`, additive masking, shifted targets and autoregressive factorization. The one-entry mask-removal witness is mathematically correct and isolates computational information flow, but its result substantially overlaps the existing prefix-invariance lesson and Practice exercise. Current recommendation: do not create a second Deepen page; if retained, add the witness as a compact extension to the existing Practice page. This is a recommendation, not an owner decision. Use one verified witness only, hold Q/K/V fixed and change only `(i=2,j=3)`. Describe computational information-flow dependence, not statistical causality or train/test leakage (see #2088). No page or manifest change before owner arbitration. |

### Priority 2 — collection reconciliation after day-level decisions

- **#1513 owns collection coherence:** reconcile the 24-door manifest, page destinations, publication state and explicit concept/computational associations from the day owners. Do not infer a relation from a title or prose mention.
- Resolve observed manifest/handoff status drift (notably Days 01–02) from the actual published destinations and owner decisions; do not change statuses merely because a file exists or a PR merged.
- Keep the 24 stories independent. Calendar order is editorial/seasonal, not a prerequisite chain.
- Reconcile old crosswalk snapshots from the current manifest and canonical registries; preserve intentional empty relations and planned doors.
- Consume, but do not copy, the results of #1729 (Understand route), #1901 (Q/K/V), #1928 (menu/resource map) and #156 (asset provenance).

### Skeleton View rollout — one owner, one gate

[#2072](https://github.com/JM-Brun/llm-lab/issues/2072) is the sole owner of the shared Skeleton View contract and rollout. Day 02 is the pilot. Only after its rendered/accessibility gate passes should batch 1 (Days 01, 03, 04 and 05) be considered. Each skeleton must be derived from its actual story, preserve every narrative paragraph/result/source/qualification, and adapt its visual form to the subject. Later days 06–24 should be grouped by genuinely similar reasoning structures, not processed mechanically. No generator, flashcard system, new registry or per-day issue is authorized.

## Operating rules

1. Read the latest owning issue and relevant PR before acting; this page is a routing aid, not a live mirror.
2. Preserve useful content. Move or specialize material only when there is a clear destination and no information loss.
3. Reuse canonical lessons and dedicated Practice pages. Do not create duplicate concept pages, exercise hubs, registries, crosswalks or per-concept workflows.
4. Keep scientific correctness, technical checks, rendered/accessibility review and owner-led editorial approval as separate evidence.
5. No independent novice review, external reader pilot or collection-wide human-validation campaign is planned. The owner performs editorial reading and approval progressively.
6. A manifest create status is not authorization to draft; a successful CI or merged PR is not editorial approval.
7. Update the manifest and collection model only when an owning issue provides a verified decision. Never fill crosswalks by title matching.

## Revue visuelle transversale — 2026-12-08

Cette revue couvre les portes 01–24 à partir des sources du dépôt et des issues propriétaires. Elle ne constitue ni une autorisation de création de page, ni une approbation éditoriale, ni une demande d'ajouter systématiquement une figure.

### Critère de décision

Un visuel est retenu uniquement s'il accomplit au moins une fonction pédagogique identifiable que le texte, une équation ou un tableau ne remplissent pas aussi bien : rendre visible une transformation, comparer des interventions contrôlées, exposer une structure, ou faire apparaître une conséquence quantitative. Un visuel qui répète une table, une formule ou un schéma déjà présent est écarté.

Pour toute figure retenue : données/construction traçables ; distinction explicite entre schéma conceptuel, calcul synthétique et observation empirique ; légende et texte alternatif informatifs ; équivalence FR/EN ; rendu responsive. Une figure ne doit jamais suggérer une mesure réelle si elle représente un exemple construit.

### Bilan par lots

| Portes | Constat visuel | Décision |
|---|---|---|
| 01–02 | Zipf dispose de deux graphiques complémentaires ; surprisal dispose d'un diagramme de flux et de deux graphiques sur probabilité, surprisal et entropie. | Couverture suffisante ; préserver le Jour 02. |
| 03 | Le SVG des chemins de coût relie longueur de séquence, taille du vocabulaire et coûts système. Le tableau de segmentation apporte déjà la comparaison détaillée. | Garder le SVG ; pas de second schéma de segmentation. |
| 04–05 | XOR dispose de deux schémas complémentaires ; contextualisation dispose du contraste contrôlé « bank » et d'un schéma Attention/MLP, plus un diagramme Mermaid. | Visuels déjà ciblés ; aucune figure générique supplémentaire. |
| 06 | Le SVG des échelles fréquentielles et le récit FR/EN ont été rendus dans un aperçu isolé. PR #2155 corrige le débordement mobile de la formule ; l'audit final ne relève aucun débordement. | Rendu FR/EN desktop/mobile vérifié (51/51 MathJax par page, 180 cas d'audit sans échec). La page reste planifiée/hors rendu publié ; attendre la décision éditoriale avant publication. |
| 07 | Les figures Q/K/V et matrices d'attention montrent les transformations et les dimensions. | Couverture suffisante ; pas de doublon. |
| 08 | Pas de figure dans la leçon ; tableau théorique et simulation NumPy existent. | Pas de figure par défaut : l'histogramme proposé replotterait le même échantillon sans montrer softmax, gradients ou saturation. |
| 09–10 | Pages non créées ; décisions de périmètre en attente. | Jour 09 : visuel conditionnel centré sur `E → exp(−βE) → Z → p`, uniquement si la fonction de partition et l'identité entropie–énergie sont retenues comme objectif distinct (#1674). Jour 10 : pas de nouvelle page ni figure par défaut ; le témoin contrôlé relève plutôt d'une extension Practice (#1675). |
| 11–12 | Pages Deepen non créées ; spécifications scientifiques disponibles. | Pistes conditionnelles : facteur de gradient selon la profondeur avec cas favorable et contre-exemple (#1676) ; invariances comparées de LayerNorm/RMSNorm sur un même vecteur (#1677). Réutiliser le schéma Pre-LN existant. |
| 13–16 | Les leçons canoniques couvrent déjà PPL et le décodage ; les destinations proposées pour 14–16 sont absentes du dépôt. | Aucune nouvelle figure par défaut. Mais une même page `decoding-strategies` ne peut pas compter comme trois histoires indépendantes. Les portes restent à réconcilier sur leur valeur narrative distincte. |
| 17–18 | `language-modeling-math` couvre déjà le codage probabiliste et la somme des log-probabilités ; Practice porte l'expérience de sous-flux float64. | Jour 17 : candidat de réutilisation Deepen existant. Jour 18 : visuel éventuel uniquement dans une histoire nouvelle sur la stabilité numérique, si son apport dépasse l'expérience Practice. Les deux portes ne peuvent pas partager la même destination effective. |
| 19–20 | Le récit 19 a un graphe ramifié où les contributions de gradient s'additionnent ; le récit 20 compare convergence monotone, oscillation et divergence sur une quadratique. | Un visuel par récit, directement lié à son résultat ; pas d'ajout. |
| 21–22 | Double descente a un schéma conceptuel explicitement non expérimental ; scaling laws a une figure des exposants avec intervalles de confiance. | Couverture pertinente ; préserver les qualifications et l'incertitude. |
| 23 | RAG/mémoire contient un diagramme Mermaid de la chaîne de transmission de l'information. | Visuel de processus utile ; vérifier son rendu dans l'inspection publiée, pas besoin d'un second diagramme générique. |
| 24 | Le tableau reconstruit précisément les cinq poids quantifiés ; aucune figure n'est présente dans la source. | Piste conditionnelle : droite graduée des niveaux INT4, valeurs d'origine, reconstructions et clipping. Issue #1689 ; ne pas implémenter avant lecture éditoriale. |

### Décisions et frontières

- Les issues #1673–#1677 et #1689 portent les propositions visuelles détaillées ; elles ne valent pas approbation de création. La revue du Jour 08 écarte désormais l'histogramme redondant par défaut ; le Jour 10 est réorienté vers une éventuelle extension de Practice plutôt qu'une seconde page.
- Les portes 13–17 réutilisent les leçons canoniques ou restent en arbitrage de collection ; ne pas recréer une page ou une figure calendrier pour satisfaire une symétrie visuelle. J18 est une exception candidate : un visuel sur le seuil de sous-flux et le calcul log-softmax ne se justifie que dans une histoire Deepen distincte approuvée, et ne doit pas recopier l'exercice Practice.
- Les portes 19–23 disposent déjà de visuels spécifiques ; ne pas ajouter d'illustrations décoratives.
- Les pages 06, 09–12 et 24 ne doivent pas être considérées comme publiées parce qu'un fichier ou une proposition de figure existe.
- Le prochain travail utile est de traiter les décisions éditoriales et, lorsqu'une page est admise, de vérifier le visuel dans le rendu FR/EN. La revue de sources seule ne valide ni le rendu final ni l'accessibilité effective.
- Les issues propriétaires restent la source de détail ; cette section est une synthèse de collection, pas un second backlog.

### Correction de cohérence — porte 20

L'inspection des SVG FR/EN du jour 20 a révélé deux défauts de représentation : plusieurs marqueurs ne coïncidaient pas avec les sommets des polylignes ; de plus, le panneau divergent utilisait une échelle verticale de 60 px par unité, contre 120 px par unité dans les deux autres panneaux, sans l'indiquer. [PR #2140](https://github.com/JM-Brun/llm-lab/pull/2140) regroupe les corrections : alignement des marqueurs, mention explicite de l'échelle ×0,5 dans les SVG et les textes alternatifs FR/EN. La récurrence et le récit restent inchangés. Les contrôles CI, Quarto site/browser et Secret Scanning de la PR sont maintenant tous en succès. La PR #2139, qui ne portait que l'alignement des marqueurs, a été fermée car son contenu est inclus dans #2140.


## Portes 11–12 — contrôle du rendu des brouillons Deepen — 2026-12-09

Les quatre pages FR/EN ont été créées et intégrées à main par la PR #2207. Elles restent volontairement hors de project.render et de la navigation publique : leur création ne vaut pas autorisation de publication.

L'audit navigateur de la PR #2207 a couvert les quatre pages en desktop et mobile. Il n'a relevé ni erreur console ni débordement horizontal du viewport. L'inspection manuelle des captures a néanmoins détecté un défaut que les contrôles automatiques ne couvraient pas : les délimiteurs \\( ... \\) et \\[ ... \\] n'étaient pas interprétés par le pipeline Quarto du site ; les formules étaient absentes du rendu. Les tableaux à plusieurs colonnes de la page sur les connexions résiduelles étaient en outre trop comprimés sur mobile.

La PR #2208 corrige les quatre pages : les délimiteurs inline et display sont alignés sur les syntaxes `$...$` et `$$...$$` utilisées par les leçons existantes, et les tableaux étroits sont remplacés par des listes structurées. Les contrôles Quarto, CI et Secret Scanning sur la tête corrigée sont réussis. La précision mathématique supplémentaire de J12 est intégrée par #2245. Le rendu est donc techniquement validé ; la revue scientifique et pédagogique par le propriétaire reste distincte et n'est pas encore consignée comme acceptée.
