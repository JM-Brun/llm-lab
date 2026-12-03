# EXP-05 — Frontières de circulation de l'information dans un RAG

## Question et hypothèse

À quelles étapes un fait externe devient-il récupérable, entre-t-il dans l'entrée du modèle, puis est-il effectivement utilisé par un consommateur ?

**Hypothèse :** chaque étape constitue une condition distincte. La disponibilité, le stockage, l'indexation et la récupération n'impliquent pas à eux seuls la transmission ; la transmission rend le contenu accessible au consommateur, sans garantir son utilisation.

## Référence et système contrôlé

La référence est le même document synthétique, sans activation des étapes en aval. Six scénarios déterministes isolent les frontières successives :

1. disponible seulement ;
2. stocké mais non indexé ;
3. indexé mais aucun document n'est retrouvé par la requête ;
4. récupéré mais non transmis ;
5. transmis mais volontairement non utilisé par le consommateur ;
6. transmis et utilisé par le consommateur.

La source contient un fait artificiel : `Project ORBIT retention period is 17 days.` La requête est fixe : `What is the ORBIT retention period?`

## Méthode et données

L'expérience est entièrement locale et déterministe. Elle utilise :

- un document synthétique, sans corpus externe ni donnée personnelle ;
- un index inversé lexical avec normalisation de casse ;
- une récupération classée par recouvrement de tokens, avec l'identifiant du document comme départage déterministe ;
- une étape explicite d'assemblage du contexte ;
- un petit lecteur à règles qui extrait le nombre de jours indiqué.

Ce lecteur **n'est volontairement pas un modèle de langage**. C'est une sonde transparente qui rend observable l'état final « exploité » sans laisser entendre qu'un LLM a été exécuté. Chaque scénario enregistre une trace des étapes disponible, stocké, indexé, récupéré, transmis et exploité.

## Résultats

Le parcours complet renvoie `17 days`. Les contrôles montrent :

| Scénario | Récupéré ? | Contexte transmis ? | Contexte utilisé ? | Réponse |
|---|---:|---:|---:|---|
| Disponible seulement | Non | Non | Non | unknown |
| Stocké, non indexé | Non | Non | Non | unknown |
| Indexé, requête sans résultat | Non | Non | Non | unknown |
| Récupéré, non transmis | Oui | Non | Non | unknown |
| Transmis, non utilisé | Oui | Oui | Non | unknown |
| Transmis et utilisé | Oui | Oui | Oui | 17 days |

Le rapport JSON contient la trace détaillée de chaque étape et de chaque condition. L'expérience est déterministe ; des répétitions stochastiques et des intervalles d'incertitude ne sont pas pertinents pour cette démonstration fixe de transitions d'état.

## Analyse des erreurs et interprétation

Les contrôles négatifs interrompent volontairement une transition à la fois. En particulier :

- une récupération sans transmission laisse le consommateur avec un contexte vide ;
- une transmission sans utilisation rend le fait disponible, mais il n'est pas exploité ;
- l'échec d'une requête lexicale est un échec de récupération, pas une preuve d'absence de la source ;
- une extraction réussie prouve uniquement que ce lecteur à règles sait analyser ce fait synthétique.

L'expérience rend opérationnelle la frontière système entre information externe et entrée du modèle. Elle **ne mesure pas** si un LLM prête attention à un passage récupéré, le comprend ou l'utilise fidèlement.

## Reproduction

Depuis la racine du dépôt, après `uv sync --locked --dev` :

```bash
uv run --locked python experiments/rag-information-flow/run.py
uv run --locked pytest tests/unit/test_rag_information_flow.py
```

Le script affiche le rapport et actualise [la trace machine-readable](../../reports/rag-information-flow.json).

## Limites

- Un seul document synthétique et un seul fait sont utilisés.
- Le recouvrement lexical n'est pas une récupération sémantique ; embeddings, découpage, reranking, filtres de métadonnées, budgets de contexte et mises à jour des sources ne sont pas modélisés.
- Le consommateur est un extracteur à règles, pas un LLM ni une évaluation du comportement d'un LLM.
- Aucune conclusion sur la factualité, la qualité des réponses, la calibration, la robustesse ou la généralisation n'est évaluée.
- Aucun paramètre de modèle n'est entraîné ou mis à jour.
- Il s'agit d'une démonstration des frontières du pipeline, pas d'une implémentation RAG de production ni d'un benchmark.
