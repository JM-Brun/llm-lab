# Pilote holon — composition autonome du module Attention

**Date :** 30 novembre 2026  
**Issue de coordination :** [#512](https://github.com/JM-Brun/llm-lab/issues/512)  
**Périmètre :** composition read-only des structures pédagogiques, conceptuelles, documentaires, computationnelles et logicielles déjà présentes.  
**Décision :** le module Attention peut être recomposé à partir des propriétaires canoniques existants, mais la composition n'est pas encore une vue de premier ordre, vérifiée automatiquement. Ne pas créer de registre ou de schéma de module pour combler ce manque avant d'avoir défini un consommateur concret.

## 1. Question et contrat pédagogique du holon

**Question directrice :** comment une position construit-elle une représentation contextualisée en combinant l'information des positions accessibles ?

**Résultat observable :** un lecteur doit pouvoir suivre le flux depuis l'état d'entrée du bloc jusqu'à la sortie de l'attention : projections Q/K/V, scores, mise à l'échelle, contrainte de masque, softmax sur l'axe des clés, agrégation pondérée des valeurs, puis situer cette sortie dans le bloc Transformer. Il doit distinguer calcul, interprétation et limites.

**Frontière :**
- Le noyau du module porte sur l'auto-attention et sa variante causale dans un Transformer décodeur.
- La sortie d'attention est distincte de la mise à jour complète du bloc (projection de sortie, résidu, normalisation et MLP).
- L'attention croisée est une variante connexe, pas un composant obligatoire du noyau.
- Le calcul mathématique, la route pédagogique, le graphe conceptuel, le graphe computationnel, le code et les preuves restent dans leurs propriétaires respectifs.

Ce contrat est un artefact de test éditorial, pas un nouveau curriculum ni un enregistrement canonique.

## 2. Composition à partir des propriétaires existants

### Noyau pédagogique — Understand

| Rôle dans le holon | ID canonique | Contribution / frontière |
|---|---|---|
| Contexte architectural | `fr/transformer`, `en/transformer` | Situe l'attention comme sous-couche du bloc ; n'est pas une page dédiée uniquement à l'attention |
| Projections | `fr/queries-keys-values`, `en/queries-keys-values` | Rôles de Q/K/V, projections apprises, distinction compatibilité/contenu |
| Opérateur central | `fr/scaled-dot-product-attention`, `en/scaled-dot-product-attention` | Scores, échelle, softmax par requête et agrégation des valeurs |
| Contrainte causale | `fr/causal-masking`, `en/causal-masking` | Positions accessibles, masque causal et invariance de préfixe |
| Intégration dans le code | `fr/transformer-block-walkthrough`, `en/transformer-block-walkthrough` | Projection multi-têtes, sortie d'attention et interaction avec le reste du bloc ; la portée dépasse l'opérateur isolé |

Les quatre pages du noyau computationnel correspondent déjà à la scène `computation` de `data/guided-route.yml`. Cette scène possède un objectif et des résultats pédagogiques explicites. Elle reste une étape de la route Understand, pas l'identité du holon : la composition du module ne doit ni modifier l'ordre global ni transformer ses pages en prérequis supplémentaires.

### Concepts canoniques mobilisés

`query`, `key`, `value`, `self-attention`, `attention-score`, `attention-weight`, `scaled-dot-product-attention`, `multi-head-attention`, `causal-mask`, `attention-mask`, `softmax`.

Les définitions et relations restent dans `data/concepts.yml`. Les IDs source-locaux `src-*` des extractions restent dans leurs fichiers d'extraction et ne sont pas promus dans cette liste.

### Extensions optionnelles — Deepen / variantes

- `fr/attention-score-scaling`, `en/attention-score-scaling` : dérivation de la variance des scores et hypothèses du modèle simplifié.
- `fr/cross-attention`, `en/cross-attention` : variante où Q et K/V proviennent de flux distincts.
- `fr/transformer-block-walkthrough`, `en/transformer-block-walkthrough` : intégration logicielle et multi-têtes.
- FlashAttention : approfondissement d'implémentation/complexité IO, non une nouvelle définition de l'opérateur.

Ces extensions sont accessibles depuis le module mais ne doivent pas être imposées comme étapes de la route commune.

### Practice

- `fr/exercises-attention`, `en/exercises-attention` : collection de transfert Q/K/V, attention, mise à l'échelle et multi-têtes.
- `fr/exercises/scaled-dot-product-attention`, `en/exercises/scaled-dot-product-attention` : pratique attachée à la leçon centrale.
- `fr/exercises/causal-masking`, `en/exercises/causal-masking` : pratique attachée à l'invariant causal.

La séparation leçon / compagnon Practice est conservée. Le hub général d'exercices n'est pas copié dans le holon.

### Sources et preuves

| Source | Extraction utile | Localisateur / portée | Usage dans le module |
|---|---|---|---|
| `vaswani-et-al-attention-is-all-you-need-2017` | `...:scaled-dot-product-attention`, `...:learned-qkv-projections` | §§3.2.1–3.2.2, équation (1) et définition multi-têtes | Ancrage primaire de l'opérateur et des projections |
| `dao-et-al-flashattention-2022` | `...:exact-io-aware-attention`, `...:online-softmax-tiling`, `...:io-complexity`, `...:block-sparse-extension` | Abstract, §§3.1–3.3, Algorithm 1, Theorem 2 et Proposition 4 | Optimisation IO, exactitude de l'algorithme dense et frontière avec l'extension block-sparse approximative |
| `nishanthan-k-qkv-transformers-devto`, `neha-kk-understanding-qkv-medium`, `mbrenndoerfer-qkv-attention-mechanism` | extractions source-locales Q/K/V | inspection et limites propres à chaque source dans `data/sources.yml` et `data/extractions/` | Perspectives pédagogiques secondaires ; ne remplacent pas la source primaire |

Les statuts d'inspection restent attachés aux sources : une source partiellement scannée n'est pas transformée en preuve exhaustive par son inclusion dans le module. La convergence de plusieurs tutoriels n'est pas une corroboration indépendante du résultat mathématique.

### Implémentation, tests et expériences

| Type | Référence existante | Ce qu'elle vérifie / ne vérifie pas |
|---|---|---|
| Opérateur de référence | `src/llm_lab/foundations/attention.py` | Masque causal, softmax avec température et attention à produit scalaire simple ; convention explicite pour les lignes entièrement masquées |
| Intégration bloc | `src/llm_lab/foundations/transformer_block.py` | Attention causale multi-têtes dans un bloc pre-LN avec résidus et MLP |
| Tests opérateur | `tests/unit/test_attention.py` | Formes, masque, normalisation, cas extrêmes, somme pondérée et entrées invalides |
| Tests bloc | `tests/unit/test_transformer_block.py` | Comportement du bloc et invariants d'intégration |
| Expérience d'interprétation | `experiments/information-theory/attention_kl_vs_mutual_information.py` | Contre-exemple montrant que KL vers l'uniforme n'est pas l'information mutuelle ; pas une expérience sur un LLM entraîné |
| Graphe computationnel | `data/computational-graph.yml`, branche `transformer-block` | Flux opérationnel Q/K/V → scores → masque → softmax → agrégation → sortie ; ne définit pas la route de lecture |

Le registre `data/resources.yml` référence le module `transformer-block-module` vers `transformer_block.py`, mais ne référence pas directement `attention.py` ni les tests. Les tests et l'expérience sont récupérables par leurs chemins, mais ne sont pas des ressources canoniques du registre. C'est une lacune de découvrabilité, pas une absence de code ou de validation.

## 3. Test de composition autonome

La composition a été reconstruite par références aux propriétaires existants, sans copier leurs contenus. Elle permet de répondre aux questions suivantes :

1. **Que doit apprendre le lecteur ?** L'objectif est présent dans la scène `computation` de la route et les résultats sont déclinés par page.
2. **Quels concepts sont mobilisés ?** Les IDs sont présents dans `data/concepts.yml` et reliés aux ressources correspondantes.
3. **Quelle est la séquence de calcul ?** Le graphe computationnel possède une branche dédiée et des nœuds/relations typés.
4. **Quelles pages et activités l'expliquent ?** Les métadonnées des pages, la route et les compagnons Practice permettent de retrouver les ressources FR/EN.
5. **Quelles preuves fondent les affirmations ?** Les extractions source-locales fournissent des items, localisateurs, périmètres et limites.
6. **Comment le mécanisme est-il implémenté et testé ?** Les chemins de code et tests existent ; le registre de ressources n'en expose qu'une partie.

**Résultat : composition possible, mais pas entièrement autonome au sens d'une résolution générique par un seul identifiant.** Un lecteur ou adaptateur doit connaître les propriétaires et effectuer des jointures déterministes. Il n'existe pas aujourd'hui de contrat canonique qui rassemble automatiquement les objectifs, pages, concepts, sources, ressources logicielles, tests et expériences sous une identité de module.

## 4. Frontières à préserver pendant la composition

| Famille | Rôle | À ne pas inférer |
|---|---|---|
| Concept graph | Sens stable des concepts et relations sémantiques | Ordre de lecture, dépendance de code ou preuve scientifique |
| Guided route | Progression pédagogique commune | Composition exhaustive du module ou liste de toutes ses ressources |
| Page metadata / hierarchy | Rôle éditorial, liens et organisation locale | Prérequis global ou preuve |
| Computational graph | Flux de données et opérations | Curriculum ou relations conceptuelles |
| Source extraction | Assertions, définitions, localisateurs, portée et limites | Validation automatique de la vérité ou indépendance des sources |
| Resource registry | Ressources logicielles/documentaires sélectionnées | Inventaire exhaustif des tests et expériences |
| Tests / experiments | Contrôles techniques et résultats reproductibles | Preuve de compréhension pédagogique ou validité universelle |

Un holon Attention peut donc agréger ces familles par composition, mais ne doit pas les fusionner dans un graphe unique. Il doit exposer les dépendances externes (par exemple le contexte Transformer et les représentations d'entrée) comme prérequis contextuels, pas les absorber silencieusement.

## 5. Candidat d'assertion n-aire : expérience de décodage

Le commentaire initial sur #512 proposait une expérience de décodage qui lie modèle, configuration, stratégie, graine, métriques et résultats. Le dépôt contient `experiments/decoding-distribution/run.py`, mais **ce fichier n'est pas une expérience de modèle génératif** :

- entrée : un vecteur de logits synthétiques fixe `[2, 1, 0, -1]` ;
- facteurs : température et valeur facultative de top-k ;
- aléa : aucun (`randomness: none`) ; pas de graine ;
- sorties : probabilités, entropie en nats et masse retenue avant renormalisation ;
- contexte d'exécution : versions Python/NumPy et plateforme ;
- types structurés : `DecodingScenario`, `DecodingMeasurement`, `ExperimentReport`.

Cette expérience est déjà composée par des dataclasses imbriquées. Un objet n-aire externe répéterait les paramètres et mesures sans résoudre de perte démontrée. En outre, les rôles « modèle » et « graine » ne s'appliquent pas à cette expérience synthétique. Le test unitaire `tests/unit/test_decoding_experiment.py` vérifie les comparaisons d'entropie, la masse top-k et la reproduction du rapport enregistré.

**Décision pour ce candidat :** ne pas le convertir en Hyperedge/GraphAssertion. Si un futur cas implique réellement un modèle versionné, une configuration, une stratégie, une graine, un jeu de données et plusieurs mesures, vérifier d'abord si les objets d'expérience existants peuvent porter ces liens sans duplication.

## 6. Évaluation du pilote

| Critère | Résultat | État |
|---|---|---|
| Composer les pages Understand FR/EN et leurs objectifs | Route + métadonnées de pages | Présent |
| Retrouver les concepts et le flux de calcul | Registres conceptuel et computationnel | Présent |
| Retrouver sources, items et localisateurs | Catalogue + extractions | Présent, sous réserve des états de scan |
| Retrouver Practice et Deepen sans les rendre obligatoires | Pages et métadonnées existantes | Présent |
| Relier code et tests au module | Chemins connus ; seule l'implémentation du bloc est inscrite dans `resources.yml` | Partiel |
| Relier les expériences et leurs résultats | Fichiers identifiables, associations canoniques limitées | Partiel |
| Recomposer le tout à partir d'un seul identifiant de module | Aucun identifiant/manifest canonique de module | Non disponible |

### Conclusion

Le projet possède déjà les briques d'un holon pédagogique Attention, mais la composition est distribuée entre plusieurs propriétaires et nécessite un adaptateur ou une revue éditoriale qui connaît ces contrats. Le gain d'un holon est ici une **vue de composition et de dépendances**, pas une nouvelle représentation des connaissances.

Le pilote valide la faisabilité d'une composition read-only, pas encore son automatisation générique ni son autonomie sans conventions externes. La suite doit rester bornée : déterminer si un cas d'usage réel exige un point d'entrée de composition réutilisable ; sinon conserver cette cartographie documentaire et ne rien ajouter aux registres.

## 7. Suite proposée dans #512

1. Faire relire cette composition contre les propriétaires canoniques et les validateurs existants.
2. Si un besoin utilisateur récurrent est confirmé, proposer un adaptateur read-only dérivé, avec tests de non-fusion des familles et de résolution des références ; pas de nouveau registre ni de workflow.
3. Traiter séparément la découvrabilité de `attention.py`, des tests et de l'expérience : ne modifier `data/resources.yml` que si une ressource logicielle destinée aux lecteurs ou mainteneurs doit réellement être exposée.
4. Ne formaliser aucune convention interprojet avant la consolidation Wiki Knowledge #254 après les deux pilotes.

Aucune modification de `data/concepts.yml`, `data/guided-route.yml`, `data/computational-graph.yml`, `data/resources.yml` ou des schémas n'est effectuée par ce pilote.
