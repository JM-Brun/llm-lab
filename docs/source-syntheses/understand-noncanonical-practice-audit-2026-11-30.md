# Understand hors parcours canonique — réconciliation Understand → Practice

**Date :** 2026-11-30  
**Périmètre :** trois pages publiées classées Understand hors des 20 leçons requises du parcours canonique (`transformer-architectures`, `llm-limits`, `post-training`), plus le pont `language-representation`, qui appartient à l'étape `text-input` sans être compté parmi les 20 leçons canoniques.  
**Méthode :** inspection des sources Quarto FR/EN, des métadonnées PAGE-MAP, des liens vers les compagnons, des questions, des corrigés et des tâches de transfert.  
**Limite de preuve :** audit source uniquement. Il ne certifie ni le rendu Quarto, ni l'accessibilité clavier/lecteur d'écran, ni l'efficacité auprès d'apprenants.

## Résultat synthétique

| Leçon | Destination Practice | Contenu learner-directed relevé dans la leçon | Décision |
|---|---|---|---|
| `transformer-architectures` | `exercises/transformer-architectures.qmd` ; activité exécutable distincte `transformer-explainer.qmd` | Une question rapide de synthèse dans le rappel ; quatre questions et corrigés déjà présents dans le compagnon | Déplacer la question de synthèse dans le compagnon comme cinquième question. Garder l'activité BERT/GPT-2/T5 séparée : elle constitue une expérimentation, pas un substitut au compagnon de vérification. |
| `llm-limits` | `exercises/llm-limits.qmd` | Une question rapide sur la distinction entre amélioration mesurée et transition qualitative ; le compagnon contient déjà une question sur l'émergence à métrique à seuil | Supprimer la question de la leçon et élargir la question 2 du compagnon pour conserver explicitement la distinction et le critère d'observation. Ne pas créer une cinquième question redondante. |
| `post-training` | `exercises/post-training.qmd` | Aucun auto-test ou exercice learner-directed supplémentaire identifié dans le corps de la leçon ; lien explicite vers le compagnon | Aucun déplacement nécessaire. Le compagnon contient quatre questions de compréhension et un scénario de choix d'intervention. |
| `language-representation` (pont de parcours) | Compagnon partagé `exercises/text-data.qmd`, également utilisé par `text-data` | Questions de cadrage et titres explicatifs dans la leçon ; pas de tâche d'auto-évaluation autonome supplémentaire | Conserver le partage : le compagnon vérifie les distinctions communes ID / vecteur initial / contextualisation. Ne pas créer un doublon ni modifier le dénominateur des 20 leçons canoniques. |

## Détail par page

### 1. Architectures Transformer

- Les leçons FR et EN présentent une question de synthèse dans le rappel : comparer le contexte accessible aux trois familles et expliquer pourquoi l'objectif de prédiction ne définit pas l'architecture.
- Le compagnon contenait quatre questions avec corrigés : attention bidirectionnelle de BERT, attention croisée, distinction objectif/architecture, et Transformer versus LLM.
- La question de synthèse n'était pas entièrement couverte par ces quatre questions. Elle a donc été ajoutée comme cinquième question, sans fusionner des tâches seulement voisines.
- La question a été retirée du rappel de la leçon dans les deux langues.
- `transformer-explainer.qmd` reste une destination pratique séparée pour exécuter et comparer BERT, GPT-2 et T5. Elle ne remplace pas le compagnon conceptuel.
- Identité PAGE-MAP : le compagnon utilise `fr/transformer-architectures-exercises` / `en/transformer-architectures-exercises` et référence la leçon correspondante. Le lien retour est présent.

### 2. Limites des LLM

- Les leçons FR/EN contenaient une question rapide sur l'observation permettant de distinguer amélioration mesurée et transition qualitative.
- La question 2 des compagnons traitait déjà le cas d'une capacité passant de 0 % à 60 % sous une métrique à seuil, avec examen de la métrique, du seuil, du protocole et de l'effet d'une métrique continue ou lissée.
- La formulation de la question 2 a été élargie pour demander explicitement l'observation permettant de distinguer amélioration graduelle et transition qualitative.
- La question rapide a été retirée de la leçon : le contenu d'évaluation est désormais regroupé dans Practice, sans perte de l'objectif pédagogique.
- Les quatre questions restent alignées FR/EN, notamment le cas de calibration avec 50 prédictions par groupe, 80 % de confiance, 40 réponses correctes dans A et 25 dans B.
- Le protocole d'évaluation expérimental demeure une ressource méthodologique transversale distincte ; il ne remplace pas ce compagnon.

### 3. Post-entraînement

- La leçon renvoie explicitement à son compagnon sans intégrer de question autonome à déplacer.
- Les compagnons FR/EN contiennent quatre questions de compréhension (masque de loss et visibilité du prompt, RLHF versus DPO, LoRA/QLoRA, chat templates) et un scénario de transfert portant sur les prix changeants et la régularité d'un schéma de sortie.
- Les réponses distinguent notamment contexte transmis, positions supervisées, paramètres mis à jour et provenance du template.
- Aucun déplacement de contenu n'a été effectué sur cette paire.

### 4. Pont langage–représentation\n\n- La page est déclarée `type:concept-bridge`, `destination:understand`, `level:overview` et publiée dans les deux langues.\n- Elle appartient à l'étape `text-input` du parcours, mais n'est pas l'une des 20 leçons canoniques contrôlées par #1739. Ce dénominateur reste inchangé.\n- Les questions de ses sections (« pourquoi rendre le langage calculable ? », « pourquoi un numéro ne suffit-il pas ? ») servent à structurer l'explication ; elles ne constituent pas des exercices à déplacer.\n- Les deux versions renvoient à `exercises/text-data.qmd`, compagnon partagé avec la leçon `text-data`. Les vérifications portent sur les identifiants, les vecteurs initiaux et la contextualisation ; les tâches étendues de tokenization, lookup et fenêtres restent dans leurs collections propres.\n- Le partage est justifié par les distinctions conceptuelles communes et a été intégré dans #1827, fusionnée le 30 novembre : liens visibles FR/EN, références PAGE-MAP réciproques et liens de retour. Aucun nouveau compagnon n'est nécessaire.\n\n## Parité et conservation

- Les deux langues ont reçu les mêmes changements de structure et de portée.
- La paire Architectures Transformer passe de quatre à cinq questions ; le nouveau corrigé compare explicitement les trois flux d'information.
- La paire Limites des LLM conserve quatre questions ; la deuxième absorbe la question rapide de la leçon.
- La paire Post-entraînement reste inchangée.
- Les définitions, tableaux comparatifs, explications, exemples et références des leçons n'ont pas été déplacés.
- Les identifiants PAGE-MAP, les ancres de section, les relations de navigation et le parcours canonique n'ont pas été modifiés.
- La matrice éditoriale `docs/content-section-mapping.md` précise désormais que le compagnon conceptuel d'Architectures Transformer et l'activité exécutable `transformer-explainer` sont deux destinations Practice différentes.

## Vérifications restantes

1. Contrôler le rendu FR/EN des quatre paires leçon–Practice du lot : Architectures Transformer, Limites des LLM, Post-entraînement et le pont langage–représentation avec son compagnon partagé Texte et données. Deux paires ont été modifiées ; les deux autres ont été contrôlées en lecture seule. Inclure l'activité exécutable `transformer-explainer` dans le contrôle des liens et du rendu.
2. Vérifier au clavier l'accès aux liens et l'ouverture des corrigés ; compléter l'audit lecteur d'écran.
3. Vérifier les ancres et liens locaux après rendu Quarto.
4. Faire relire la progression et la difficulté des cinq questions Architectures Transformer et des quatre questions Limites des LLM par des apprenants.
5. Conserver les limites d'inférence : une parité de source FR/EN et un rendu sans erreur ne démontrent pas l'efficacité pédagogique.

## Portée

Ce lot complète la couverture des pages Understand hors des 20 leçons canoniques ciblées par l'issue #1739. Il ne clôt pas l'inventaire général de l'issue #1512, qui couvre également les pages Understand, Build et Deepen publiées, ni la revue manuelle d'accessibilité et les tests par apprenants. Aucun registre global d'activités ni moteur de quiz n'est introduit.
