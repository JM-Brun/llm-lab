# Audits et preuves datées

Ce répertoire conserve les rapports d'audit, les constats vérifiables et les mesures ponctuelles qui éclairent les décisions du projet. Il ne constitue ni un backlog ni une source de statut courant.

## Classement

- **Parcours, pages et expérience lecteur** : audits de cohérence des routes, transitions, destinations, contenus et navigation rendue.
- **Architecture et outillage** : revues de contrats, registres, validateurs, générateurs, intégrité et capacité technique.
- **Couverture pédagogique et validation** : audits de contenu, exercices, preuves d'accessibilité et retours apprenants, avec leurs limites explicites.
- **Comparaisons pédagogiques** : analyses datées des progressions, modèles conceptuels et articulations entre routes ; elles réutilisent les audits de sources et ne constituent pas un backlog parallèle.
- **Benchmarks et mesures** : résultats reproductibles associés à un commit, une machine ou un runner, une configuration et un jeu de données précis.

Le classement décrit la nature de la preuve, pas son degré d'actualité. Un audit daté peut rester utile comme référence historique sans justifier de nouvelles actions.

## Comparaisons pédagogiques

- [Parcours Understand — synthèse pédagogique comparative sur l'entrée et les représentations](understand-input-representations-pedagogical-synthesis-2026-12-16.md) — audit des pages Panorama, Représenter le langage, Texte aux tokens, Embeddings, Encodage positionnel et Représentations contextualisées ; compare 3Blue1Brown, Jay Alammar, Hugging Face et le cours DeepLearning.AI de 2025.
- [Parcours Understand — synthèse pédagogique comparative sur l'attention](understand-attention-pedagogical-synthesis-2026-12-16.md) — audit des pages Transformer, Q/K/V, attention à produit scalaire et masque causal ; compare notamment 3Blue1Brown, Jay Alammar, Harvard NLP, Hugging Face et Stanford. Distingue les apports déjà couverts des améliorations éditoriales justifiées.
- [Parcours Understand — synthèse pédagogique comparative sur la prédiction](understand-prediction-pedagogical-synthesis-2026-12-16.md) — audit des pages Logits, Probabilités et Entropie ; compare notamment 3Blue1Brown et Jay Alammar, vérifie la continuité de l'exemple commun et consigne une incohérence éditoriale à corriger.
- [Parcours Understand — synthèse pédagogique comparative sur l'inférence et l'usage du contexte](understand-inference-context-pedagogical-synthesis-2026-12-16.md) — audit des pages Génération, Apprentissage en contexte et Ingénierie du contexte ; compare 3Blue1Brown, Jay Alammar, ICLR et Anthropic, et distingue modèle, comportement et système.
- [Parcours Understand — synthèse pédagogique comparative sur le scoring et l'apprentissage](understand-scoring-training-pedagogical-synthesis-2026-12-16.md) — audit des pages Vraisemblance, Entropie croisée, Loss, Gradients et Boucle d'entraînement ; identifie 3Blue1Brown Part 2 comme nouvel apport prioritaire pour relier compression, cross-entropy et objectif d'apprentissage.
- [Raschka et LLM Lab : comparaison des parcours sur l'information positionnelle et l'attention](raschka-vs-llm-lab-positional-attention-learning-crosswalk-2026-12-10.md) — complément ciblé à l'audit projet #757 ; réutilise #97/#98 et les modèles comparatifs Q/K/V existants. Compare les choix d'explication et les dépendances sans imposer un mapping chapitre-page ni justifier de nouvelles leçons.

## Cycle de vie documentaire

1. Garder à la racine de `docs/` les contrats, méthodes, architectures et documents de référence encore actifs.
2. Classer dans `audits/` les rapports datés dont les observations, mesures ou limites restent utiles pour comprendre une décision ou vérifier une évolution.
3. Déplacer dans `archive/` les propositions remplacées, les handoffs consommés et les snapshots dont le rôle est principalement historique.
4. Ne jamais déduire qu'un défaut est encore présent à partir d'un ancien audit. Revalider sur `main` avant toute correction.
5. Ne pas conserver les checklists et statuts comme suivi actif : GitHub Issues/PRs sont l'unique backlog. Les références dans les rapports sont des pointeurs, pas une copie de leur état.
6. Préserver la provenance, les limites de preuve, les résultats bruts utiles et les liens vers les décisions ou PRs. Archiver ne signifie pas supprimer les preuves.

## Règle de maintenance

Ne pas créer un rapport pour chaque page ou chaque issue. Regrouper les observations cohérentes, réutiliser les audits existants et ne mettre à jour un rapport que si sa méthode, son périmètre ou une conclusion durable change. Les nouvelles observations de statut appartiennent à l'issue propriétaire.
