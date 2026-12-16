# Audit pédagogique comparatif — parcours Understand : scoring et apprentissage

**Date :** 2026-12-16  
**Périmètre :** parcours principal *Understand / Théorie*, étapes `scoring` et `training` de `data/guided-route.yml`.  
**Hors périmètre :** parcours Build, exercices, ateliers d'entraînement, implémentation et benchmark de performance.  
**Nature :** audit comparatif documentaire et éditorial ; ce n'est ni une évaluation des acquis d'apprenants ni un audit du rendu actuel dans tous les navigateurs.

## 1. Objet et méthode

Cette partie du parcours doit faire comprendre la différence entre trois opérations qui réutilisent le même calcul prédictif, mais n'ont pas la même finalité :

- **Génération :** sélectionner un token et le réinjecter.
- **Scoring :** évaluer la probabilité d'un token ou d'une séquence déjà observée, à paramètres fixes.
- **Apprentissage :** agréger les pénalités sur les cibles, calculer les gradients et mettre à jour les paramètres.

Le parcours formalise cette séparation dans `data/guided-route.yml`. L'audit vérifie si les pages la font comprendre, puis si la chaîne mathématique allant de la prédiction à l'optimisation est racontée de façon suffisamment cohérente.

| Étape | Page | Responsabilité pédagogique |
|---|---|---|
| Scoring | [Vraisemblance](../../site/fr/vraisemblance.qmd) | Évaluer une séquence observée par produit de probabilités conditionnelles |
| Scoring | [Entropie croisée](../../site/fr/cross-entropy.qmd) | Calculer la pénalité d'une cible à une position et relier le cas one-hot à la NLL |
| Training | [Loss](../../site/fr/loss.qmd) | Agréger les pénalités des positions cibles valides |
| Training | [Gradients](../../site/fr/gradients.qmd) | Propager la dérivée de la loss jusqu'aux paramètres |
| Training | [Boucle d'entraînement](../../site/fr/training-loop.qmd) | Répéter les mises à jour et mesurer séparément la validation |

## 2. Ressources externes comparées

### 2.1 3Blue1Brown — But what is Cross-Entropy? / Compression is Intelligence, Part 2

- [Leçon officielle](https://www.3blue1brown.com/lessons/cross-entropy/)
- [Présentation de Grant Sanderson](https://3blue1brown.substack.com/p/but-what-is-cross-entropy)
- Publiée le 2026-07-16.
- Périmètre consulté : page officielle, description et chapitrage de la vidéo. Les animations n'ont pas été inspectées image par image dans cet audit.

**Apports pédagogiques annoncés :**

- Faire émerger l'entropie croisée depuis un problème de compression avec un modèle de probabilités qui ne correspond pas à la source.
- Relier le coût moyen du code à la distribution réelle et à la distribution utilisée par le modèle.
- Appliquer le raisonnement au pré-entraînement des LLM et à la loss du prochain token.
- Examiner pourquoi cette fonction de perte est un choix probabiliste cohérent.
- Relier les cibles souples, la distillation et la divergence KL à la même formule.

**Intérêt pour LLM Lab :** cette ressource ne se contente pas de présenter la formule $H(q,p)$. Elle donne une motivation unifiée reliant information, codage, prédiction et apprentissage. C'est l'apport externe le plus important identifié dans cette passe.

**Limites à préserver :**

- La démonstration par compression suppose un cadre de codage probabiliste ; il faut distinguer longueur informationnelle idéale et longueur entière d'un code concret.
- Une cible empirique one-hot et une distribution cible souple n'ont pas le même rôle ; le contexte doit être explicite.
- La cross-entropy est un score propre strict dans le cadre probabiliste approprié, mais il serait faux de conclure qu'elle est l'unique fonction de perte possible dans toute tâche ou tout système.

**Disposition :** revue formelle et comparaison détaillée à réaliser avant toute intégration profonde. Candidat prioritaire pour améliorer la transition Entropie → Entropie croisée → Loss.

**Suivi :** la revue de source formelle et la décision d'intégration sont suivies dans [l'issue #2376](https://github.com/JM-Brun/llm-lab/issues/2376).

### 2.2 Goodfellow, Bengio et Courville — Deep Learning, chapitre 5

- [Livre en ligne, chapitre 5](https://www.deeplearningbook.org/contents/ml.html)
- Périmètre consulté : estimation par maximum de vraisemblance et relation entre vraisemblance, divergence KL et entropie croisée.

**Apport :** formaliser pourquoi minimiser la cross-entropy empirique correspond à maximiser la vraisemblance des données sous le modèle, et pourquoi la partie indépendante des paramètres n'affecte pas l'optimum.

**Disposition :** référence mathématique pour vérifier la rigueur. Le livre ne remplace pas une progression visuelle spécifique aux tokens et aux préfixes autorégressifs.

### 2.3 Hugging Face — Perplexity of Fixed-Length Models

- [Documentation versionnée Transformers 4.55.4](https://huggingface.co/docs/transformers/v4.55.4/en/perplexity)
- Périmètre consulté : explication des fenêtres disjointes et glissantes, des cibles ignorées et du comptage des tokens évalués.

**Apport :** montrer que le scoring d'une séquence plus longue que la fenêtre de contexte dépend d'une convention de fenêtrage et de stride. Les cibles comptées, les tokens servant seulement de contexte et le dénominateur de la perplexité doivent être explicités.

**Disposition :** complément de précision pour la page Vraisemblance, qui décrit déjà le fenêtrage et les conventions de comparaison. Ne pas importer le code versionné dans le noyau conceptuel.

### 2.4 Karpathy — A Recipe for Training Neural Networks

- [Article](https://karpathy.github.io/2019/04/25/recipe/)
- Périmètre : référence pratique sur les diagnostics d'entraînement et les courbes.

**Apport :** insister sur le fait qu'il faut d'abord vérifier un comportement simple et lire les courbes d'entraînement et de validation avant d'interpréter un entraînement plus ambitieux.

**Disposition :** référence facultative. Le parcours LLM Lab distingue déjà loss d'entraînement, validation et test ; aucune nouvelle page n'est justifiée.

## 3. Comparaison page par page

### 3.1 Vraisemblance — scorer une continuation observée

**État constaté :** la page distingue génération et scoring, utilise la règle de chaîne pour factoriser la probabilité d'une séquence, passe au log pour transformer le produit en somme, puis définit NLL et perplexité. Elle traite aussi les conventions de réduction, le tokenizer, les fenêtres de contexte et la contamination des jeux d'évaluation.

**Forces pédagogiques :**

- Le préfixe de référence est clairement distingué du préfixe issu d'une génération.
- Les paramètres restent fixes et aucune prédiction n'est réinjectée pendant le scoring.
- L'exemple à trois tokens montre que les probabilités sont conditionnelles à des préfixes successifs, et non indépendantes.
- La somme des log-probabilités et la moyenne par token sont distinguées.
- Les conditions de comparabilité de la perplexité sont explicites.

**Comparaison :** Goodfellow fournit le cadre de maximum de vraisemblance ; Hugging Face apporte le cas concret des fenêtres de longueur fixe. LLM Lab relie les deux à une continuation autorégressive et à des préfixes observés.

**Décision :** conserver la structure. Aucun apport externe ne justifie une nouvelle leçon. Maintenir les conventions de tokenizer, de cibles et de réduction au niveau de la preuve et du protocole, sans surcharger l'intuition de base.

### 3.2 Entropie croisée — la pénalité locale et son sens

**État constaté :** la page commence par une cible $q$ et une distribution prédite $p$, donne la formule générale, montre le cas one-hot, relie la pénalité à la NLL et au gradient, distingue l'entropie prédictive, puis présente les cibles souples, KL et une interprétation en longueur moyenne de code.

**Forces :**

- Le cas one-hot donne une formule simple : $-\log p(y)$.
- L'exemple numérique reprend la distribution commune des pages précédentes.
- La page distingue clairement entropie, surprise observée et entropie croisée.
- Les détails de masquage, de décalage et d'implémentation sont identifiés comme des questions distinctes.
- L'interprétation en longueur de code est déjà présente, avec ses hypothèses et ses limites.

**Comparaison :** 3Blue1Brown (Part 2) apporte surtout une meilleure motivation narrative : pourquoi une mauvaise distribution de codage entraîne un coût moyen supplémentaire et pourquoi cette quantité convient au pré-entraînement d'un modèle de langage. Goodfellow fournit la justification formelle par maximum de vraisemblance et divergence KL.

**Écart pédagogique potentiel :** la page expose correctement les formules et contient l'interprétation informationnelle, mais cette dernière arrive tard et comme « une autre lecture ». L'apprenant peut comprendre comment calculer la pénalité sans comprendre pleinement pourquoi la log-loss est un objectif probabiliste naturel pour apprendre à prédire.

**Décision P1 :** envisager une réorganisation légère ou un encadré central très court qui relie explicitement :
1. le coût d'un événement observé sous la distribution prédite ;
2. la moyenne de ce coût sur les données observées ;
3. la cross-entropy empirique ;
4. la NLL / maximum de vraisemblance ;
5. le rôle de cette quantité comme objectif différentiable.

Ne pas prétendre que la cross-entropy est l'unique objectif possible. Ne pas dupliquer toute la théorie du codage : l'approfondissement existant et la ressource 3Blue1Brown peuvent porter la démonstration plus longue.

### 3.3 Loss — agréger les pénalités locales

**État constaté :** la page transforme les pertes par token en un scalaire de batch, explicite le masque des cibles valides, le décalage causal, teacher forcing, les conventions de réduction et le lien avec la perplexité.

**Forces pédagogiques :**

- La responsabilité est distincte de celle de la page Cross-Entropy : une pénalité locale devient un objectif agrégé.
- Le dénominateur de la moyenne et les positions ignorées sont explicités.
- Le masque de loss est distingué du masque d'attention.
- Le teacher forcing est distingué du prefill et du scoring.
- Les conventions de somme, moyenne par token et moyenne pondérée sont séparées.

**Point de vigilance :** la page est techniquement dense. Les détails d'API et de masquage ne doivent pas faire perdre le fil central : la loss est un scalaire construit à partir des pénalités des cibles valides.

**Décision :** conserver la séparation avec Cross-Entropy. Ne pas fusionner les deux pages : elles répondent à deux questions différentes (pénalité d'une position / agrégation d'un batch). Vérifier que le résumé et les transitions rendent cette différence immédiatement visible.

### 3.4 Gradients — transporter la sensibilité jusqu'aux paramètres

**État constaté :** la page part du gradient de la cross-entropy par rapport aux logits, donne $p-y$ pour une cible one-hot, puis applique la règle de chaîne, explique la rétropropagation et sépare le calcul du gradient de la mise à jour par l'optimiseur.

**Forces :**

- La progression loss → logits → paramètres → optimiseur est explicite.
- L'exemple numérique réutilise la même distribution et la même cible que les pages précédentes.
- La somme nulle du gradient par rapport aux logits est reliée à l'invariance de la softmax.
- Le jacobien est expliqué sans prétendre qu'il est construit explicitement.
- La page distingue correctement gradient, rétropropagation et règle de mise à jour.

**Comparaison :** la ressource 3Blue1Brown Part 2 offre une motivation de la fonction de perte et de son rôle dans l'apprentissage, mais ne remplace pas cette explication de la règle de chaîne. Goodfellow reste une référence formelle pour l'optimisation.

**Décision :** conserver la page. Aucun ajout externe n'est nécessaire au noyau de compréhension du gradient. La priorité est de préserver le lien explicite avec la loss et la page Training loop.

### 3.5 Boucle d'entraînement — répéter les mises à jour et contrôler la généralisation

**État constaté :** la page réunit batch, passe avant, loss, gradient, mise à jour, répétition, optimiseur et mesure indépendante de la validation. Elle distingue aussi entraînement, validation et test, puis situe le pré-entraînement et le post-entraînement.

**Forces :**

- L'itération est présentée comme une séquence d'opérations distinctes.
- Le seul moment où les paramètres changent est explicitement identifié.
- Le contraste avec génération et scoring est direct.
- L'exemple numérique reprend le calcul des pages précédentes.
- La validation est mesurée à paramètres fixes et ne produit pas de mise à jour.
- Le surapprentissage est expliqué à partir de l'écart entre les courbes.

**Point de vigilance :** la page contient beaucoup de détails sur les optimiseurs, les courbures, les taux d'apprentissage et les workflows. Les sections repliées et ressources doivent rester clairement facultatives afin que l'apprenant retienne d'abord la boucle conceptuelle.

**Décision :** conserver le cycle central. Ne pas transformer la page en cours exhaustif sur les optimiseurs ou en tutoriel d'implémentation ; ces approfondissements ont leurs destinations propres.

## 4. Synthèse transversale

| Priorité | Observation | Décision |
|---|---|---|
| P0 | Aucune erreur mathématique ou incohérence de fil rouge majeure identifiée dans les pages françaises consultées de cette étape | Pas de correction immédiate requise |
| P1 | La motivation de la cross-entropy comme objectif d'apprentissage est moins narrative que dans 3Blue1Brown Part 2 | Revoir la progression explicative de la page Cross-Entropy |
| P1 | Scoring et Training réutilisent la même pénalité locale mais ont des finalités différentes | Préserver explicitement « évaluer sans mise à jour » versus « calculer les gradients et mettre à jour » |
| P1 | Les pages Cross-Entropy et Loss ont des responsabilités différentes malgré une formule commune | Ne pas les fusionner ; clarifier la transition pénalité locale → agrégation |
| P1 | La boucle d'entraînement contient beaucoup d'approfondissements | Garder le noyau visible et les détails avancés facultatifs |
| P2 | 3Blue1Brown Part 2 relie compression, cross-entropy, pré-entraînement, distillation et KL | Réaliser une revue de source formelle avant intégration |
| P2 | Goodfellow et Hugging Face étayent respectivement la formalisation et les conventions de perplexité | Les conserver comme références de rigueur, sans multiplier les leçons |

## 5. Chaîne conceptuelle à préserver

```text
Token observé x_t sous un préfixe x_<t
              ↓
Probabilité pθ(x_t | x_<t)
              ↓
Surprise / NLL : -log pθ(x_t | x_<t)
              ↓
Agrégation sur les cibles valides
              ↓
Loss du batch L(θ)
              ↓
Gradient ∇θ L(θ)
              ↓
Optimiseur : mise à jour θ → θ'
              ↓
Nouvelle passe avant avec les paramètres mis à jour
              ↓
Évaluation séparée sur validation / test
```

Deux usages de la même pénalité doivent rester distincts :

- **Scoring :** la NLL est une mesure de la probabilité attribuée à des observations ; les paramètres restent fixes.
- **Training :** les NLL/cross-entropies locales sont agrégées en objectif ; les gradients servent à ajuster les paramètres.

La cross-entropy est le pont conceptuel entre ces deux étapes. La loss est l'agrégation retenue pour l'objectif. Le gradient est une dérivée de cet objectif. L'optimiseur applique une règle de mise à jour distincte.

## 6. Principes éditoriaux à généraliser

- Une même formule peut apparaître dans plusieurs pages si sa fonction pédagogique change explicitement.
- Les pages doivent distinguer l'évaluation d'une observation, la construction d'un objectif et la mise à jour des paramètres.
- La motivation d'un objectif mathématique doit précéder ou accompagner sa formalisation, pas être reléguée systématiquement à un appendice.
- Les ressources de compression peuvent rendre l'entropie croisée intuitive, mais doivent distinguer source réelle, modèle de codage, longueur idéale et échantillon observé.
- Les sections techniques sur les masques, la réduction et les API doivent préserver le fil central au lieu de le remplacer.
- Le parcours principal ne doit pas devenir un tutoriel Build ni un catalogue d'optimiseurs.

## 7. Limites de preuve

- Les pages canoniques françaises ont été lues dans le dépôt ; le rendu web complet et les versions anglaises n'ont pas été audités dans cette passe.
- La page officielle 3Blue1Brown Part 2, sa présentation et son chapitrage ont été consultés ; les animations n'ont pas été inspectées image par image.
- Les ressources de Goodfellow, Hugging Face et Karpathy ont été consultées dans le périmètre indiqué ; aucune expérience n'a été reproduite.
- Aucun test avec des apprenants n'a été conduit.
- Build, exercices, implémentation et benchmarks sont hors périmètre.

## 8. Références et artefacts propriétaires

### Ressources externes

- [3Blue1Brown — But what is Cross-Entropy?](https://www.3blue1brown.com/lessons/cross-entropy/)
- [Grant Sanderson — présentation de Compression is Intelligence Part 2](https://3blue1brown.substack.com/p/but-what-is-cross-entropy)
- [Goodfellow, Bengio & Courville — Deep Learning, chapitre 5](https://www.deeplearningbook.org/contents/ml.html)
- [Hugging Face — Perplexity of Fixed-Length Models](https://huggingface.co/docs/transformers/v4.55.4/en/perplexity)
- [Andrej Karpathy — A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/)

### Sources et décisions LLM Lab

- [Learning path](../learning-path.md)
- [Guided route](../../data/guided-route.yml)
- [Audit de l'étape computation](understand-attention-pedagogical-synthesis-2026-12-16.md)
- [Audit de l'étape prédiction](understand-prediction-pedagogical-synthesis-2026-12-16.md)
- [Audit de l'inférence et de l'usage du contexte](understand-inference-context-pedagogical-synthesis-2026-12-16.md)

**Conclusion :** les pages Scoring et Training sont conceptuellement bien séparées et mathématiquement solides. Le principal apport externe nouveau est la progression de 3Blue1Brown Part 2, qui fait émerger la cross-entropy depuis la compression et relie ce raisonnement à l'objectif de pré-entraînement. La page LLM Lab possède déjà les équations et l'interprétation en longueur de code ; la marge de progression est dans la motivation et l'articulation, pas dans l'ajout de nouvelles notions. La prochaine étape est un audit de cohérence transversal de toute la route Understand, puis seulement la sélection des modifications éditoriales à implémenter.
