# Audit pédagogique comparatif — parcours Understand : inférence et usage du contexte

**Date :** 2026-12-16  
**Périmètre :** parcours principal *Understand / Théorie*, étapes `inference` et `context-use` de `data/guided-route.yml`.  
**Hors périmètre :** parcours Build, exercices, ateliers d'entraînement, implémentation et benchmark de performance.  
**Nature :** audit comparatif documentaire et éditorial ; ce n'est ni une évaluation des acquis d'apprenants ni un audit du rendu actuel dans tous les navigateurs.

## 1. Objet et méthode

Après avoir compris le calcul du Transformer et la distribution prédictive, l'apprenant doit comprendre ce que le système fait de cette distribution et comment le contexte fourni influence les appels successifs.

Le parcours distingue deux niveaux :

| Étape | Page | Question pédagogique |
|---|---|---|
| Inference | [Générer du texte](../../site/fr/generation.qmd) | Comment une distribution devient-elle une séquence de tokens ? |
| Context use | [Apprentissage en contexte](../../site/fr/in-context-learning.qmd) | Comment des exemples dans le prompt modifient-ils le comportement à paramètres fixes ? |
| Context use | [Ingénierie du contexte](../../site/fr/context-engineering.qmd) | Comment une application sélectionne-t-elle et organise-t-elle les informations fournies au modèle ? |

Cette séquence est importante : génération, adaptation conditionnée par le prompt et conception du contexte sont reliées, mais ne sont pas la même opération.

## 2. Ressources externes comparées

### 2.1 3Blue1Brown — Transformers, the tech behind LLMs

- [Leçon officielle](https://www.3blue1brown.com/lessons/gpt/)
- Périmètre consulté : adaptation textuelle indexée, notamment l'unembedding, la softmax, la température et le récit de génération. Les animations n'ont pas été inspectées image par image.

**Apport :** une histoire visuelle continue depuis le dernier état du Transformer jusqu'aux candidats du vocabulaire et au choix du token suivant. La page LLM Lab est plus précise sur la différence entre logits, probabilités et sélection.

**Limite :** les formulations pédagogiques autour des scores et de l'échantillonnage doivent être confrontées à la définition mathématique : un logit brut n'est pas directement une probabilité.

**Disposition :** référence visuelle complémentaire ; ne pas remplacer les distinctions formelles de LLM Lab.

### 2.2 Jay Alammar — The Illustrated GPT-2

- [Article original](https://jalammar.github.io/illustrated-gpt2/)
- Périmètre consulté : texte de l'article, notamment le traitement du préfixe, la production du prochain token et le cycle autorégressif. Les images n'ont pas fait l'objet d'une vérification de droits.

**Apports :**

- Montrer le chemin d'un préfixe à travers les blocs puis vers le vocabulaire.
- Raconter la génération comme une succession de prédictions.
- Montrer comment le token produit est ajouté au contexte du tour suivant.
- Donner une vue concrète de l'architecture GPT-2.

**Limites :**

- L'article historique utilise parfois « score » et « probabilité » de manière relâchée ; LLM Lab doit garder la séparation logits → softmax → sélection.
- Certains détails de GPT-2 et du traitement token par token décrivent un mode d'exécution ou une architecture particulière, pas une règle universelle de tous les modèles et serveurs.

**Disposition :** garder comme référence de visualisation de la boucle, sans importer ses raccourcis probabilistes.

### 2.3 ICLR Blogposts — Understanding In-Context Learning in Transformers

- [Article interactif](https://iclr-blogposts.github.io/2024/blog/understanding-icl/)
- Publié le 2024-05-07.
- Périmètre consulté : texte, description des figures et mécanisme étudié.

**Apport pédagogique :**

- Construire un problème de régression linéaire contrôlé, avec des exemples et une nouvelle requête dans le contexte.
- Montrer visuellement qu'un Transformer gelé peut exploiter les exemples pour prédire une nouvelle sortie.
- Relier, dans ce cadre simplifié, l'opération en contexte à une étape de descente de gradient.
- Expliquer explicitement que le modèle étudié est volontairement restreint et que le résultat ne constitue pas une explication générale de l'ICL des LLM sur le langage naturel.

**Disposition :** ressource facultative de mécanisme, déjà référencée par la page ICL. Ne pas l'utiliser comme explication universelle de l'ICL.

### 2.4 Anthropic — Effective context engineering for AI agents

- [Article officiel](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- Publié le 2025-09-29.
- Périmètre consulté : texte de l'article.

**Apports :**

- Définir le contexte comme l'ensemble des tokens disponibles au modèle pour un appel, pas seulement le texte du prompt utilisateur.
- Faire évoluer le cadrage du prompt engineering vers la sélection et la maintenance d'un état de contexte plus large.
- Présenter la sélection des informations, les outils, la récupération à la demande, la compaction, les notes structurées et les sous-agents comme des stratégies de gestion du contexte.
- Insister sur le fait qu'un contexte plus long n'est pas automatiquement meilleur : le signal, le bruit et la pertinence comptent.

**Limites :** article de pratique d'ingénierie des agents, pas une théorie universelle du fonctionnement interne des Transformers. Les recommandations reflètent une expérience de conception de systèmes et doivent être présentées comme telles.

**Disposition :** référence directement pertinente pour la page Ingénierie du contexte. La page LLM Lab reprend déjà le cadrage général et le complète par une séparation conceptuelle entre contexte système, séquence transmise et positions accessibles.

## 3. Comparaison page par page

### 3.1 Génération — de la distribution à la boucle autorégressive

**État constaté :** la page suit trois tours d'un exemple, puis formalise le contexte courant, la passe avant, la distribution, la sélection, la réinjection et l'arrêt. Elle distingue sélection gloutonne et échantillonnage, situe la température, top-k/top-p, prefill, decode, KV cache et teacher forcing.

**Forces pédagogiques :**

- L'ouverture part d'une question simple : une distribution n'est pas encore une réponse.
- Les quatre gestes « prédire, sélectionner, réinjecter, continuer ou s'arrêter » fournissent un modèle mental réutilisable.
- Les paramètres fixes sont explicitement distingués du contexte qui s'allonge.
- La page sépare passe avant, décodage (règle de sélection) et génération (boucle complète).
- Prefill et decode sont distingués de la politique de sélection.
- Le teacher forcing est comparé au prefill sans être assimilé à celui-ci.

**Comparaison :** 3Blue1Brown et Jay Alammar apportent un récit visuel du chemin GPT vers le prochain token et de la réinjection. LLM Lab apporte des distinctions plus précises entre distribution, règle de sélection, paramètres fixes et phases d'exécution.

**Incohérence éditoriale vérifiable :** le chapitre introductif annonce 0,6 pour « Le » et 0,2 pour « Un », tandis que la trace qui suit attribue 0,2 à « Il ». La page Probabilités et la trace de génération utilisent également « Il ». Le libellé introductif doit être aligné sur l'exemple commun.

**Décision :** conserver l'architecture pédagogique. Corriger le libellé incohérent dans une modification éditoriale dédiée. Garder les détails avancés de latence et d'ordonnancement dans les sections facultatives, sans les transformer en prérequis du parcours.

**Suivi :** l'incohérence « Un » / « Il » est consignée dans [l'issue #2374](https://github.com/JM-Brun/llm-lab/issues/2374), qui demande également de vérifier la page anglaise.

### 3.2 Apprentissage en contexte — adaptation du comportement à paramètres fixes

**État constaté :** la page distingue zero-shot, one-shot et few-shot, montre deux types d'exemples, compare ICL, fine-tuning et RAG, explique ce que les démonstrations peuvent transmettre et présente plusieurs hypothèses mécanistes dans des encadrés facultatifs.

**Forces pédagogiques :**

- La première distinction est fondamentale et claire : le comportement peut changer sans mise à jour des poids.
- L'exemple de classification rend le few-shot immédiatement compréhensible.
- Le contre-exemple de coréférence montre qu'un format de réponse peut être appris sans que le contexte fournisse l'information nécessaire pour trancher.
- La page distingue les dimensions des démonstrations (distribution des entrées, espace d'étiquettes, correspondance et format).
- Elle confronte les résultats de Min et al. et Yoo et al. sans fabriquer une règle universelle.
- Les hypothèses sur les induction heads et l'inférence bayésienne sont séparées du noyau de la leçon et accompagnées de leurs limites.

**Comparaison :** l'article ICLR fournit une excellente expérience conceptuelle et visuelle, mais dans un cadre de régression linéaire simplifié. La page LLM Lab est plus adaptée à une compréhension générale de l'ICL et plus prudente sur la généralisation des résultats mécanistes.

**Point de vigilance :** la page est dense. La distinction entre noyau conceptuel et approfondissements repliés doit rester visible : l'apprenant doit pouvoir retenir ICL ≠ fine-tuning avant d'être exposé aux explications mécanistes concurrentes.

**Décision :** conserver la structure et les limites épistémiques. L'article ICLR reste une ressource facultative pour comprendre un mécanisme particulier, pas une explication de tous les LLM.

### 3.3 Ingénierie du contexte — passer du modèle au système

**État constaté :** la page définit le contexte comme les informations effectivement transmises lors d'un appel, puis distingue trois niveaux : contexte disponible dans le système, séquence transmise dans la fenêtre, positions accessibles à une requête. Elle présente les opérations de sélection, récupération, structuration, priorisation, compression, actualisation, sécurisation et évaluation.

**Forces pédagogiques :**

- La page évite de réduire le contexte au dernier message utilisateur.
- La distinction entre informations stockées, informations transmises et informations accessibles à une position est particulièrement importante.
- Elle différencie context engineering, prompt engineering, ICL, RAG, mémoire, tool use et fine-tuning.
- Elle explique pourquoi une fenêtre plus grande n'assure pas une meilleure réponse.
- Elle introduit provenance, sécurité, fraîcheur et évaluation, sans prétendre garantir la vérité.

**Comparaison :** Anthropic apporte une formulation pratique forte : sélectionner un ensemble de tokens à forte valeur, gérer les outils, récupérer à la demande et maintenir la cohérence sur des tâches longues. La page LLM Lab fournit une taxonomie plus pédagogique des niveaux de contexte et de leurs frontières avec le calcul interne.

**Point de vigilance :** cette page n'explique plus le calcul interne du LLM ; elle décrit la conception du système qui prépare les appels. Sa présence dans le parcours est pertinente à condition de signaler clairement ce changement de niveau, ce que le contenu actuel fait déjà.

**Décision :** conserver la page et sa place après ICL. Ne pas transformer le parcours en tutoriel de framework agentique. L'article Anthropic est un complément pratique, pas un modèle à recopier intégralement.

## 4. Synthèse transversale

| Priorité | Observation | Décision |
|---|---|---|
| P0 | « Un » dans l'introduction de Génération ne correspond pas au « Il » de la trace et de la distribution partagée | Corriger le libellé |
| P1 | La séquence génération → ICL → context engineering change progressivement d'échelle, du calcul du modèle vers le comportement puis vers le système | Préserver et expliciter cette transition |
| P1 | Les paramètres fixes pendant l'inférence sont un invariant central reliant génération et ICL | Conserver cette distinction comme fil rouge |
| P1 | ICL est un phénomène, context engineering une pratique de conception du système | Ne pas les fusionner |
| P2 | 3Blue1Brown et Jay Alammar donnent un récit visuel de la boucle autorégressive | Garder comme références complémentaires, sans reprendre les raccourcis probabilistes |
| P2 | ICLR illustre un mécanisme d'ICL dans un cadre contrôlé | Garder facultatif et limiter explicitement sa portée |
| P2 | Anthropic apporte des pratiques de gestion du contexte agentique | Conserver comme référence pratique, sans étendre la leçon à un cours d'architecture d'agents |

## 5. Modèle mental transversal à préserver

```text
Distribution prédictive pθ(· | contexte)
              ↓
      règle de sélection
              ↓
       token sélectionné
              ↓
       contexte augmenté
              ↺
       nouvelle inférence

Paramètres θ : fixes pendant cette boucle

Le système prépare le contexte :
instructions + messages + exemples + documents + résultats d'outils + état utile
              ↓
       séquence effectivement transmise
              ↓
 positions accessibles selon architecture et masque
```

Trois niveaux doivent rester distincts :

1. **Inférence / génération :** le réseau calcule une distribution, une politique choisit un token et la boucle se poursuit.
2. **ICL :** le modèle exploite des informations et démonstrations présentes dans le contexte, sans mise à jour de ses paramètres.
3. **Context engineering :** le système sélectionne et organise les informations fournies au modèle.

Le fine-tuning appartient à un autre mécanisme : il modifie les paramètres. RAG et mémoire peuvent alimenter le contexte, mais ne se confondent ni avec ICL ni avec le calcul du Transformer.

## 6. Principes éditoriaux à généraliser

- Les changements d'échelle (modèle → comportement conditionné → système applicatif) doivent être explicités.
- Les mêmes notions — contexte, paramètres, distribution, token — doivent garder un sens stable à travers les pages.
- Une ressource visuelle ne justifie pas une simplification qui confond score et probabilité.
- Les résultats mécanistes doivent être présentés avec leur cadre expérimental et leurs limites.
- Les pratiques d'ingénierie contemporaines doivent compléter, non remplacer, les distinctions conceptuelles.
- Les sections avancées doivent rester facultatives si elles ne sont pas nécessaires pour atteindre l'objectif central de la page.

## 7. Limites de preuve

- Les pages canoniques françaises ont été lues dans le dépôt ; le rendu web complet et les versions anglaises n'ont pas été audités dans cette passe.
- Les textes indexés de 3Blue1Brown et Jay Alammar ont été consultés selon les limites indiquées ; les animations originales n'ont pas été inspectées image par image.
- Le texte Anthropic et l'article ICLR ont été consultés ; les expériences ICLR n'ont pas été reproduites.
- Aucun test avec des apprenants n'a été conduit.
- Build, exercices, implémentation et benchmarks sont hors périmètre.

## 8. Références et artefacts propriétaires

### Ressources externes

- [3Blue1Brown — Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt/)
- [Jay Alammar — The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- [ICLR Blogposts — Understanding in-context learning in transformers](https://iclr-blogposts.github.io/2024/blog/understanding-icl/)
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

### Sources et décisions LLM Lab

- [Learning path](../learning-path.md)
- [Guided route](../../data/guided-route.yml)
- [Audit de l'étape computation](understand-attention-pedagogical-synthesis-2026-12-16.md)
- [Audit de l'étape prédiction](understand-prediction-pedagogical-synthesis-2026-12-16.md)

**Conclusion :** la séquence Inference → ICL → Context engineering est cohérente et pédagogiquement utile parce qu'elle fait passer l'apprenant du calcul d'une réponse à l'exploitation d'exemples, puis à la conception de l'entrée par un système. Les ressources externes confirment l'intérêt de ces étapes mais n'imposent pas de nouvelles pages. La seule correction immédiate identifiée est une incohérence de libellé dans l'exemple d'ouverture de Génération. La prochaine étape de l'audit doit examiner Scoring et Training, sans confondre l'évaluation d'une cible observée avec la sélection d'un token ou la mise à jour des paramètres.
