# EXP-06 — Surfaces de mise à jour des connaissances et persistance

## Question

Quand un fait passe de « 17 jours » à « 23 jours », où la mise à jour est-elle enregistrée, que reste-t-il après la fin de la requête et comment retirer cette modification ?

**Hypothèse structurelle :** ICL, RAG, adaptateur paramétrique, édition de poids et apprentissage continu n'agissent pas sur le même état. Leur persistance et leur procédure de retrait diffèrent.

## Référence et méthode

Un état initial contient un fait entièrement synthétique : la durée de conservation du projet ORBIT vaut 17 jours. Six scénarios isolés représentent une mise à jour vers 23 jours :

1. démonstration ICL injectée dans le contexte ;
2. document externe mis à jour pour RAG ;
3. adaptateur SFT/LoRA attaché puis détaché ;
4. édition paramétrique puis restauration du checkpoint initial ;
5. nouveau checkpoint après pré-entraînement continu ;
6. mise à jour successive dans un processus d'apprentissage continu.

Le programme enregistre les états avant/après, les versions et les opérations de retrait. Il n'exécute aucun modèle. Le code et les tests ont été ajoutés au dépôt, mais ils **n'ont pas été exécutés pendant cette intégration**.

## Ce que l'expérience permet d'observer

| Méthode | État modifié dans le modèle | Persistance représentée | Retrait représenté |
|---|---|---|---|
| ICL | Contexte de requête | Temporaire | Effacer le contexte |
| RAG | Stockage externe | Persistant hors modèle, si récupéré | Retirer/superséder la source et réindexer |
| SFT avec LoRA | Artefact adaptateur | Tant que l'adaptateur est attaché | Détacher ou restaurer sa version |
| Édition de modèle | Checkpoint paramétrique | Dans le checkpoint édité | Restaurer un checkpoint antérieur |
| Pré-entraînement continu | Checkpoint issu d'un corpus mis à jour | Dans le nouveau checkpoint | Restaurer un checkpoint antérieur |
| Apprentissage continu | État maintenu au fil de mises à jour successives | Dépend de la stratégie et de l'architecture | Revenir à une version antérieure ; vérifier la rétention |

## Limites d'interprétation

Ce simulateur représente des **surfaces d'état**, pas l'efficacité des méthodes. L'adaptateur est un objet abstrait : aucune matrice LoRA, aucun gradient ni aucune loss SFT n'est calculé. De même, un corpus plus récent ne garantit pas que le modèle ait appris un fait précis. L'apprentissage continu ne garantit pas non plus la conservation des capacités antérieures.

L'expérience ne mesure ni qualité des réponses, ni généralisation, ni oubli catastrophique, ni localité des éditions, ni fidélité au contexte. Elle complète [EXP-05 — circulation de l'information dans un RAG](../rag-information-flow/README.fr.md), sans le remplacer.

## Reproduction

Depuis la racine du dépôt :

```bash
uv run python experiments/knowledge-update-surfaces/run.py
uv run pytest tests/unit/test_knowledge_update_surfaces.py
```

Le script génère [le rapport JSON](../../reports/knowledge-update-surfaces.json).

## Étape empirique ultérieure

Le [protocole de benchmark comportemental](../../../docs/experiments/knowledge-update-behavioural-benchmark-protocol.md) définit une comparaison sur un véritable modèle. Il sépare les mises à jour factuelles ciblées (baseline fermée, ICL, RAG, SFT/LoRA et édition compatible) de l'adaptation séquentielle/rétention et du pré-entraînement continu de domaine. Il précise les découpages de données, familles de requêtes, métriques, tests de retrait et exigences de restitution. Aucun benchmark de ce type n'a encore été exécuté.
