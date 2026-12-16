# Audit pédagogique comparatif — parcours Understand : prédiction et incertitude

**Date :** 2026-12-16  
**Périmètre :** parcours principal *Understand / Théorie*, étape `prediction` de `data/guided-route.yml`.  
**Hors périmètre :** parcours Build, exercices, ateliers d'entraînement, implémentation et benchmark de performance.  
**Nature :** audit comparatif documentaire et éditorial ; ce n'est ni une évaluation des acquis d'apprenants ni un audit du rendu actuel dans tous les navigateurs.

## 1. Objet et méthode

Après l'étape `computation` (Transformer, Q/K/V, attention à produit scalaire, masque causal), l'étape `prediction` répond à une autre question : comment les états finaux deviennent-ils une distribution sur le vocabulaire, et comment caractériser cette distribution ?

L'audit porte sur trois pages qui doivent former une séquence cohérente :

| Ordre | Page Understand | Responsabilité pédagogique |
|---:|---|---|
| 1 | [Logits](../../site/fr/logits.qmd) | Comprendre les scores non normalisés produits par la tête de sortie |
| 2 | [Probabilités de sortie](../../site/fr/probabilites.qmd) | Construire la distribution conditionnelle par softmax |
| 3 | [Entropie](../../site/fr/entropy.qmd) | Mesurer la dispersion prédictive et la distinguer de la surprise observée |

Les critères sont ceux de l'audit de l'étape précédente : motivation, intuition, progression, visualisation, formalisation, limites d'interprétation, articulation entre pages et valeur ajoutée des ressources externes. Le but n'est pas d'ajouter toutes les ressources au parcours, mais d'identifier les apports qui améliorent réellement l'explication.

## 2. Ressources externes comparées

### 2.1 3Blue1Brown — Transformers, the tech behind LLMs (Deep Learning Chapter 5)

- [Leçon officielle](https://www.3blue1brown.com/lessons/gpt/)
- Périmètre consulté : adaptation textuelle indexée, notamment les sections « Unembedding », « Unembedding Matrix », softmax et température. Le rendu vidéo et les animations n'ont pas été inspectés image par image dans cet audit.

**Apports pédagogiques :**

- Partir de la question fonctionnelle : le modèle doit produire une distribution sur les tokens qui pourraient suivre.
- Montrer que l'état final est projeté vers un vecteur dont chaque composante correspond à un token du vocabulaire.
- Séparer la projection de sortie (unembedding) et la normalisation softmax.
- Motiver l'usage de la softmax par le passage de scores à une distribution qui répartit la masse sur les candidats.
- Introduire la température comme modification de la concentration de cette distribution.

**Disposition :** référence utile pour l'intuition de bout en bout et la séparation projection / normalisation. La page LLM Lab va plus loin sur les dimensions, la nature non probabiliste des logits, l'invariance par décalage commun et la distinction entre distribution, calibration et vérité.

### 2.2 Jay Alammar — The Illustrated GPT-2

- [Article original](https://jalammar.github.io/illustrated-gpt2/)
- Périmètre consulté : article textuel complet accessible, en particulier le parcours du dernier état vers le vocabulaire et la génération. Les médias n'ont pas fait l'objet d'une vérification de droits.

**Apports pédagogiques :**

- Situer l'état final dans le chemin d'un GPT décodeur seul.
- Montrer la projection vers les scores du vocabulaire et le retour à une suite de tokens.
- Maintenir une continuité narrative entre une prédiction et le tour suivant.
- Donner un aperçu concret de l'autorégression.

**Limite importante :** certaines phrases parlent des scores bruts comme s'ils étaient directement des probabilités de sélection. Cette simplification n'est pas une formulation mathématique sûre : les logits doivent d'abord être transformés en distribution, généralement par softmax, avant un échantillonnage probabiliste.

**Disposition :** conserver comme référence visuelle de l'architecture GPT-2 et du cycle de génération, mais ne pas reprendre cette simplification. La distinction logits → probabilités → sélection est déjà mieux établie dans LLM Lab.

### 2.3 3Blue1Brown — Reinventing Entropy / Compression & Intelligence, Part 1

- [Leçon officielle](https://www.3blue1brown.com/lessons/entropy/)
- [Vidéo](https://www.youtube.com/watch?v=l6DKRf-fAAM)
- Publiée le 2026-06-07.
- Périmètre consulté : page officielle, description et chapitrage. Le contenu vidéo complet et les animations n'ont pas été inspectés image par image dans cet audit.

**Apport pédagogique annoncé et visible dans le chapitrage :**

- Partir d'un problème de compression plutôt que de présenter immédiatement la formule.
- Construire le lien entre probabilité d'un événement, information associée et longueur de code.
- Introduire l'entropie comme quantité moyenne d'information / limite de compressibilité.
- Relier la prédiction du langage à la compression.

**Disposition :** ressource de premier plan pour une motivation information-théorique de l'entropie. Elle est déjà référencée dans la page Entropie de LLM Lab. Il n'est pas nécessaire de déplacer toute la dérivation de compression dans le parcours central : le périmètre de la page actuelle est l'incertitude de la distribution du prochain token, tandis que les liens vers les fiches de compression et les expériences permettent d'aller plus loin.

### 2.4 Sebastian Raschka — LLMs from Scratch, chapitre 4

Le chapitre 4 est principalement une progression d'implémentation et de génération. Il n'est pas retenu comme référence principale pour cet audit, car le périmètre demandé est la compréhension conceptuelle et non Build. Ses ressources peuvent rester utiles dans leur destination propre, sans être utilisées pour évaluer la qualité de la route Understand.

## 3. Comparaison page par page

### 3.1 Logits — de l'état final aux scores du vocabulaire

**État constaté :** la page explique la projection de sortie, les dimensions du vecteur de logits, le classement des candidats, la différence entre score et probabilité, l'invariance par décalage commun et l'identité reliant les écarts de logits aux log-rapports de probabilités.

**Forces pédagogiques :**

- Elle part du dernier état du réseau et de la question « quel token peut suivre ? ».
- Un exemple jouet à quatre tokens relie la projection linéaire à des scores concrets.
- Le même exemple est repris par la page Probabilités : c'est une bonne continuité inter-pages.
- L'invariance par translation commune des logits évite de leur attribuer une signification absolue.
- La page distingue explicitement classement, probabilité et vérité.

**Comparaison :** 3Blue1Brown fournit une bonne intuition de l'unembedding et du passage à la distribution. Jay Alammar rend visible le chemin de GPT-2 vers le vocabulaire, mais sa formulation sur l'utilisation des scores comme probabilités doit être corrigée par la distinction formelle de LLM Lab.

**Décision :** conserver la page actuelle. Elle est plus rigoureuse que les présentations introductives comparées. Aucune nouvelle page ou analogie n'est justifiée. Préserver le lien direct avec le même exemple numérique de la page suivante.

### 3.2 Probabilités — normalisation, conditionnement et calibration

**État constaté :** la page reprend les quatre logits de la page précédente, calcule les exponentielles et la distribution softmax, puis distingue probabilité conditionnelle, normalisation, calibration, vérité, température et sélection.

**Forces pédagogiques :**

- Le chapitre commence par une question concrète (« pourquoi ce token reçoit-il 60 % ? »).
- Le tableau rend le calcul de softmax transparent.
- La page rappelle que la distribution est conditionnée par le préfixe.
- Elle distingue correctement normalisation, calibration et vérité factuelle.
- Elle situe la température et les filtres de décodage comme transformations facultatives en aval de la distribution de base.
- Elle relie explicitement la distribution à trois usages ultérieurs : génération, scoring et apprentissage.

**Comparaison :** 3Blue1Brown donne une intuition visuelle de la softmax et de la température. Jay Alammar fournit un récit de génération token après token. LLM Lab a une séparation conceptuelle plus fiable entre logits, probabilités et politique de sélection.

**Point de vigilance :** la page doit rester une leçon sur la distribution conditionnelle, et non devenir une leçon de décodage. La température et les filtres sont des transitions utiles vers l'étape Inference ; leurs détails doivent rester dans les pages facultatives dédiées.

**Décision :** conserver l'organisation générale. Ne pas ajouter de deuxième explication de softmax. Préserver le même exemple chiffré sur les trois pages.

### 3.3 Entropie — dispersion prédictive et surprise observée

**État constaté :** la page définit l'entropie de la distribution du prochain token, donne ses bornes, calcule un exemple numérique, distingue entropie et surprise d'un token observé, puis situe température, calibration, perplexité et entropie croisée.

**Forces pédagogiques :**

- La distinction « avant observation / après observation » est explicitement représentée.
- La formule comme espérance de la surprise relie les deux notions.
- L'exemple à quatre tokens réutilise la distribution des pages Logits et Probabilités.
- La figure compare distribution concentrée, distribution illustrative et distribution uniforme.
- Les limites d'interprétation sont bien posées : faible entropie ne signifie ni vérité ni calibration.
- La page renvoie vers les ressources de compression et d'information théorique sans faire dériver la leçon centrale vers un cours complet de théorie de l'information.

**Comparaison :** le nouveau contenu 3Blue1Brown sur l'entropie apporte une motivation par la compressibilité et la construction de la quantité d'information. Il peut enrichir l'intuition, mais la page LLM Lab a une autre fonction : caractériser la dispersion de la distribution prédictive d'un LLM et la distinguer de la surprise observée.

**Incohérence éditoriale vérifiable :** le chapitre introductif de la page dit « Vous reçoit 60 % », alors que l'exemple commun des pages Logits et Probabilités attribue 60 % à « Le ». Le tableau et le calcul de la page Entropie reprennent également « Le » à 0,6. Le libellé introductif doit donc être aligné sur l'exemple partagé.

**Décision :** conserver le périmètre et la structure. Corriger le libellé incohérent dans une modification éditoriale séparée. Ne pas intégrer toute la démonstration de compression au corps principal ; garder 3Blue1Brown comme ressource complémentaire et maintenir le lien avec les ressources information-théoriques existantes.

**Suivi :** l'incohérence « Vous » / « Le » est consignée dans [l'issue #2373](https://github.com/JM-Brun/llm-lab/issues/2373), qui demande également de vérifier la page anglaise.

## 4. Synthèse transversale

| Priorité | Observation | Décision |
|---|---|---|
| P0 | Le chapitre introductif de la page Entropie cite « Vous » à 60 %, alors que l'exemple commun donne 60 % à « Le » | Corriger le libellé |
| P1 | Les trois pages réutilisent déjà un exemple numérique commun | Préserver ce fil rouge et ses valeurs lors des évolutions |
| P1 | Le parcours doit maintenir la distinction score → distribution → sélection | Ne pas assimiler les logits à des probabilités ; garder la sélection dans Inference |
| P1 | L'entropie est motivée par la distribution prédictive, mais possède une fondation information-théorique plus large | Garder la démonstration complète de compression dans les ressources complémentaires et fiches dédiées |
| P2 | 3Blue1Brown apporte une motivation visuelle et narrative pour l'unembedding, la softmax et l'entropie | Conserver les liens et envisager une revue de source formelle si une intégration plus profonde est décidée |
| P2 | Jay Alammar donne une vue de bout en bout du GPT-2, mais simplifie le statut probabiliste des scores | Réutiliser la continuité visuelle, pas les formulations imprécises |

## 5. Principes de continuité à préserver

La chaîne pédagogique actuelle est cohérente :

```text
état final h
    ↓ projection de sortie
logits z (un score par token du vocabulaire)
    ↓ softmax
distribution p(token | préfixe)
    ↓ caractérisation
entropie H(p) — dispersion de toute la distribution
```

Trois niveaux doivent rester distincts :

1. **Logit :** score non normalisé d'un candidat.
2. **Probabilité :** masse normalisée, conditionnée par le préfixe.
3. **Entropie :** résumé de la dispersion de toute la distribution, avant observation d'une cible.

La surprise $-\log p(x_t\mid x_{<t})$ est la quantité associée à un token effectivement observé. L'entropie est l'espérance de cette surprise sous la distribution prédictive. L'entropie croisée compare une distribution cible à une distribution prédite et doit garder sa page propriétaire.

## 6. Principes éditoriaux à généraliser

- Un exemple numérique commun peut traverser plusieurs pages si chaque page lui fait jouer un rôle différent.
- Les transitions de route doivent préserver les objets, noms et valeurs déjà introduits.
- La page principale explique le concept dans son périmètre ; les ressources facultatives développent les fondations ou applications plus larges.
- Une analogie visuelle n'autorise pas une simplification mathématique fausse.
- Une ressource déjà référencée n'a pas besoin d'être ajoutée une deuxième fois ; il faut déterminer si son apport est réellement intégré à l'explication.
- Les liens vers Inference, Scoring et Training doivent montrer la convergence autour de la distribution prédictive sans fusionner leurs procédures.

## 7. Limites de preuve

- Les pages canoniques ont été lues dans le dépôt ; le rendu web complet et les versions anglaises n'ont pas été audités dans cette passe.
- Les textes indexés de 3Blue1Brown et Jay Alammar ont été consultés selon les limites indiquées ; les animations originales n'ont pas été inspectées image par image.
- Le contenu de la vidéo 3Blue1Brown sur l'entropie a été évalué à partir de la page officielle, de sa description et de son chapitrage, pas d'une transcription intégrale.
- Aucun test avec des apprenants n'a été conduit.
- Build, exercices, entraînement effectif et benchmarks sont hors périmètre.

## 8. Références et artefacts propriétaires

### Ressources externes

- [3Blue1Brown — Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt/)
- [Jay Alammar — The Illustrated GPT-2](https://jalammar.github.io/illustrated-gpt2/)
- [3Blue1Brown — Reinventing Entropy / Compression & Intelligence, Part 1](https://www.3blue1brown.com/lessons/entropy/)
- [3Blue1Brown — vidéo Reinventing Entropy](https://www.youtube.com/watch?v=l6DKRf-fAAM)
- [Shannon — A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)

### Sources et décisions LLM Lab

- [Learning path](../learning-path.md)
- [Guided route](../../data/guided-route.yml)
- [Canonical computational spine](../canonical-computational-spine.md)
- [Q/K/V and attention pedagogical synthesis](understand-attention-pedagogical-synthesis-2026-12-16.md)

**Conclusion :** la séquence Logits → Probabilités → Entropie est déjà bien articulée et présente un exemple commun qui soutient la progression. La principale correction identifiée est une incohérence de libellé dans l'introduction de la page Entropie. Le principal apport externe est une motivation plus profonde de l'entropie par la compression, à conserver en complément plutôt qu'à imposer à la leçon centrale. La prochaine étape de l'audit doit poursuivre sur les branches Inference, Scoring et Training en respectant leur distinction conceptuelle.
