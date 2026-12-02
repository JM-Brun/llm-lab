# Modélisation conceptuelle — Porte 02 : surprisal

**Rôle :** modèle individuel de l’histoire du jour 02.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1666 — surprisal](https://github.com/JM-Brun/llm-lab/issues/1666).  
**Dossier de sources :** synthèse de la porte 02 dans [first-three-days-pedagogical-models.md](first-three-days-pedagogical-models.md).

## 1. Content — représentation de l’histoire

### 1.1 Question directrice

Comment quantifier la surprise d’un token observé, et pourquoi cette quantité diffère-t-elle de l’incertitude d’une distribution avant observation ?

La question oppose deux objets qu’il faut distinguer :
- la quantité d’information associée à une issue particulière, une fois observée ;
- l’incertitude moyenne portée par la distribution avant de savoir quelle issue se réalisera.

### 1.2 Intention pédagogique

Faire calculer le surprisal à partir d’une distribution prédictive explicite, puis montrer que l’entropie est l’espérance de cette quantité sur les issues possibles. Le lecteur doit comprendre les unités (bits ou nats), le rôle du logarithme, la dépendance au contexte et le passage aux séquences.

### 1.3 Progression argumentative

| Étape | Objets et notions | Question à laquelle l’étape répond | Résultat cognitif attendu |
|---|---|---|---|
| 1. Situation prédictive | Contexte c, candidats, distribution p(· given c) | Quelles issues sont possibles avant observation ? | Lire une distribution conditionnelle |
| 2. Issue observée | Cible x, probabilité p(x given c) | Quelle issue s’est effectivement produite ? | Distinguer distribution et réalisation |
| 3. Information propre | I(x given c) = -log_b p(x given c) | Comment quantifier l’information de cette issue ? | Calculer le surprisal et distinguer bits/nats |
| 4. Propriétés | Monotonie, non-négativité, additivité | Pourquoi utiliser un logarithme ? | Comprendre les propriétés qui motivent la définition |
| 5. Conditionnement et fréquence marginale | Préfixe c, pθ(y given c), fréquence empirique marginale P_data(w) | Pourquoi une fréquence globale ne détermine-t-elle pas le surprisal local ? | Distinguer agrégation sur un corpus et prédiction après un préfixe précis |
| 6. Incertitude | Entropie comme espérance du surprisal | Quelle est l’incertitude avant observation ? | Distinguer une valeur observée de sa moyenne prédictive |
| 7. Dépendance | Probabilité conditionnelle, règle de chaîne | Comment traiter des événements dépendants ? | Décomposer une continuation en conservant son contexte initial |
| 8. Scoring d’une séquence | Teacher forcing en évaluation, entrées/cibles décalées, masque causal, somme des log-probabilités conditionnelles, log-vraisemblance, NLL | Comment évaluer une continuation observée après un contexte ? | Relier le scoring conditionnel à une passe avant causale, sans mise à jour des paramètres |
| 9. Limites | Dépendance au modèle, zéro-probabilité, interprétation sémantique | Que ne mesure pas le surprisal ? | Ne pas le confondre avec émotion, vérité ou importance |

### 1.4 Noyau conceptuel et relations

**Concepts centraux mobilisés dans l’histoire :**
- `conditional-distribution` — distribution prédictive conditionnée par le contexte ;
- `observed-target` — token effectivement observé dont le modèle évalue la probabilité ;
- `surprisal` — information associée à cette cible, égale à l’opposé du logarithme de sa probabilité ;
- `entropy` — espérance du surprisal sous la distribution considérée ;
- `sequence-likelihood` et `log-likelihood` — probabilité d’une continuation observée et somme de ses log-probabilités conditionnelles ;
- `negative-log-likelihood` — opposé de la log-vraisemblance, utilisé comme score/coût ;
- `teacher-forcing` — politique de contexte qui fournit les préfixes observés pour scorer les cibles successives.

**État des associations dans `data/concepts.yml` (vérifié le 2 décembre 2026) :**
- Les ressources FR/EN de cette page sont déjà déclarées pour `conditional-distribution`, `surprisal` et `teacher-forcing`.
- Les cinq associations bilingues `observed-target`, `entropy`, `sequence-likelihood`, `log-likelihood` et `negative-log-likelihood` sont désormais ajoutées dans `data/concepts.yml`. Les projections FR/EN et JSON-LD sont mises à jour dans la même proposition.
- `cross-entropy` est une notion de soutien explicitement mobilisée pour l’agrégation empirique ; son entrée canonique ne référence pas non plus cette page. Elle reste secondaire par rapport à la distinction centrale surprisal / entropie.
- L’absence d’association directe pour `cross-entropy` est intentionnelle : la page l’évoque comme métrique empirique dérivée et renvoie vers sa leçon dédiée, sans en faire un objet central. Plus généralement, une association de ressource doit refléter un traitement pédagogique substantiel, pas une simple occurrence terminologique ; toute modification du registre impose de régénérer et vérifier ses projections.

Ces notions ne sont pas synonymes. La page maintient la séparation entre surprisal d’une cible, entropie d’une distribution, entropie croisée, divergence KL et loss d’entraînement. L’entropie croisée empirique et la perplexité sont mobilisées comme métriques dérivées et renvoient à leurs pages canoniques ; elles ne remplacent ni le surprisal local ni l’entropie prédictive.

**Position dans le modèle computationnel canonique :**

Cette histoire approfondit principalement la branche **observed-target scoring** de `docs/canonical-computational-spine.md`. Elle réutilise le mécanisme prédictif partagé — contexte observé → forward pass → logits → softmax → distribution conditionnelle — puis examine la probabilité attribuée à une cible observée et les scores qui en dérivent. Le teacher forcing fournit les préfixes observés successifs ; il ne constitue ni une nouvelle boucle de génération, ni une mise à jour des paramètres pendant l’évaluation.

La génération, le scoring/évaluation et l’apprentissage restent trois usages opérationnels distincts de la même distribution prédictive. Le jour 2 traite le scoring et l’évaluation ; il évoque la génération et l’apprentissage uniquement pour clarifier leurs frontières.

**Relations explicatives à préserver :**
- la fréquence marginale empirique agrège les contextes d’un corpus, tandis que le modèle attribue une probabilité conditionnelle à une cible après un préfixe précis ; cette distinction prolonge la porte 01 sans assimiler $P_{\text{data}}(w)$ à $p_\theta(y\mid c)$ ;
- le contexte conditionne la distribution prédictive ; l’observation sélectionne une cible et sa probabilité ;
- le surprisal est une fonction de la probabilité de cette cible ;
- l’entropie est l’espérance du surprisal sur les issues possibles, et non le score d’une cible particulière ;
- la règle de chaîne décompose la probabilité d’une séquence en probabilités conditionnelles ; la somme des surprisals conditionnels donne l’information propre de la séquence ;
- à l’échelle d’un corpus, chaque cible évaluée est associée à son propre contexte $c_i$ ; les frontières entre exemples indépendants doivent être respectées, et non effacées par une concaténation implicite ;
- le scoring teacher-forced peut traiter les positions en parallèle dans une seule passe avant causale : les entrées sont décalées par rapport aux cibles et le masque causal empêche toute fuite d’information depuis les tokens futurs ;
- l’évaluation agrège les scores sans différentiation ni mise à jour des paramètres ; l’agrégation de NLL comme objectif différentiable appartient à la branche apprentissage, développée dans les pages dédiées.

### 1.5 Résultat attendu pour le lecteur

Le lecteur doit pouvoir calculer le surprisal d’une cible à partir de sa probabilité, interpréter l’unité, distinguer cette valeur de l’entropie de la distribution, expliquer le rôle du contexte et comprendre pourquoi le score d’une séquence s’exprime comme une somme de log-probabilités conditionnelles.

### 1.6 Frontières éditoriales

| Destination | Contenu |
|---|---|
| Cette histoire Deepen | Surprisal observé, distribution conditionnelle jouet, bits/nats, propriétés du logarithme, règle de chaîne, entropie et score de séquence |
| Pages canoniques complémentaires | Entropie, vraisemblance, entropie croisée, KL et mathématiques du language modeling, selon les renvois existants |
| Practice | Expériences de variation de probabilité, de contexte et de distribution dans experience-information-theory |
| Référentiels canoniques | Concepts et relations dans data/concepts.yml, métadonnées des pages dans leurs fichiers Quarto |

Les expériences guidées et les calculs à réaliser restent dans Practice ; la page principale peut conserver un exemple démonstratif entièrement travaillé.

### 1.7 Sources et traçabilité

Les reconstructions de ressources et la comparaison page–sources restent dans la section porte 02 de [first-three-days-pedagogical-models.md](first-three-days-pedagogical-models.md). Les extractions détaillées restent dans data/extractions/<source-id>.yml.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-02-surprisal
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 2
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1666
    lesson_pages:
      - fr/surprisal-information-content
      - en/surprisal-information-content
    practice_pages:
      - fr/experience-information-theory
      - en/experience-information-theory
  candidate_concepts:
    - conditional-distribution
    - observed-target
    - surprisal
    - entropy
    - sequence-likelihood
    - log-likelihood
    - negative-log-likelihood
    - teacher-forcing
    - cross-entropy
  related_models:
    source_synthesis: docs/advent-calendar-pilots/first-three-days-pedagogical-models.md
  tags:
    - type:page-model
    - topic:surprisal
    - calendar:advent-2026
    - day:02
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- Distinguer les concepts centraux effectivement enseignés, les notions dérivées mobilisées et les simples renvois ; ne pas transformer chaque terme mentionné en concept central.
- Vérifier les associations dans data/concepts.yml et maintenir les projections dérivées synchronisées ; les contrôles de fraîcheur doivent confirmer leur équivalence au générateur canonique.
- Maintenir la distinction surprisal / entropie / entropie croisée / KL / loss.
- Toute modification de la progression ou des frontières relève de #1666 ; la cohérence entre portes relève de #1513.
