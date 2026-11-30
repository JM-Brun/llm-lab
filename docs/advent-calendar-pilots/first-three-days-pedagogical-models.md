# Modèles pédagogiques et dossiers de sources — portes 01 à 03

**Édition :** calendrier scientifique 2026  
**État :** modèle de travail pour les trois premières portes  
**Règle :** ce document conserve la synthèse historique des modèles de sources et des comparaisons page–sources des trois premières portes. Il ne constitue ni une nouvelle ontologie parallèle ni un nouveau parcours obligatoire. La modélisation de collection est désormais dans [advent-calendar-model.md](../advent-calendar-model.md). Le modèle individuel de la porte 01 est dans [day-01-model.md](day-01-model.md) ; les modèles des portes 02 et 03 seront extraits dans des fichiers dédiés sans perdre les reconstructions de sources ci-dessous.

## Contrat commun

**Durée cible : environ 15 minutes par histoire.** Une durée de 10 à 20 minutes est acceptable si elle est justifiée par la complexité du sujet, le nombre d'étapes du raisonnement ou le temps nécessaire pour lire les figures, tableaux, équations et exemples. Une histoire de plus de 20 minutes doit normalement être redistribuée. Une histoire de moins de 10 minutes déclenche un diagnostic structurel : vérifier si le sujet est trop étroit ou insuffisamment intéressant pour une porte autonome, ou si le récit omet des étapes de raisonnement, des exemples travaillés, des visuels explicatifs ou une conclusion utile. Restructurer et approfondir lorsque le sujet le mérite ; rapprocher des notions connexes si cela construit une enquête cohérente. Si le sujet ne peut pas soutenir une histoire substantielle, le remplacer ou l'intégrer à une autre porte plutôt que de le rallonger artificiellement. Toute exception sous les 10 minutes doit être explicitement justifiée.

Le temps de lecture ne se déduit pas du seul nombre de mots : il faut tenir compte des visuels, du code et des calculs à suivre. Lorsque cela est possible, compléter l'estimation éditoriale par une relecture novice chronométrée.

**Redistribution plutôt que suppression :** garder dans l'histoire la question, le raisonnement indispensable, un exemple travaillé cohérent et la conclusion. Déplacer les dérivations facultatives, revues de littérature, détails historiques et mécanismes techniques vers des pages canoniques existantes ou des approfondissements ciblés. Les questions, exercices et expériences guidées restent dans les pages de pratique dédiées.

Chaque porte possède quatre objets distincts :

1. **Modèle de la page** : question, intention, unités de connaissance, progression argumentative, résultat attendu et frontières.
2. **Modèles des sources** : reconstruction de l'argument de chaque ressource, avec son niveau de complétude et ses limites d'inspection.
3. **Comparaison page–sources** : apports repris, apports complémentaires, divergences, éléments volontairement écartés et lacunes.
4. **Suivi** : une issue ouverte portant les défauts observés, les tâches ordonnées et la route de validation.

Le modèle de la page est une représentation éditoriale dérivée de son contenu ; il ne doit pas être présenté comme un modèle formel écrit par l'auteur de la ressource. Les modèles sources restent ceux des extractions canoniques `data/extractions/<source-id>.yml`. Les résumés ci-dessous sont des vues de synthèse, pas des copies des extractions.

Les exercices, questions de compréhension, calculs à réaliser et expériences guidées restent dans **S'exercer et expérimenter**. Une page du calendrier peut contenir un exemple démonstratif travaillé et une seule invitation discrète vers la page de pratique ; elle ne doit pas héberger une banque d'exercices.

---

# Porte 01 — Pourquoi le mot « je » revient-il si souvent ?

- **Page FR :** `site/fr/advent-calendar-story-day-01.qmd`
- **Page EN :** `site/en/advent-calendar-story-day-01.qmd`
- **Issue :** [#1653](https://github.com/JM-Brun/llm-lab/issues/1653)
- **Pratique :** [exercices Zipf](https://jm-brun.github.io/llm-lab/fr/exercises/zipf-law.html)
- **Dossier source :** [day-01-source-dossier.md](day-01-source-dossier.md)

## 1. Modèle conceptuel et progression de la page

**Question directrice.** Pourquoi certaines formes lexicales apparaissent-elles beaucoup plus souvent que d'autres, et que permet réellement de conclure une distribution rang–fréquence ?

**Intention pédagogique.** Partir d'un texte concret pour construire une description statistique de l'inégalité des fréquences, puis confronter cette description à la littérature et en borner les interprétations. Le texte de démonstration sert d'accroche et de corpus jouet ; il n'est pas un échantillon représentatif.

| Étape | Idées / notions | Fonction dans le raisonnement |
|---|---|---|
| 1. Accroche empirique | texte, corpus, question sur « je » / « I » | Donner une raison d'observer avant de définir |
| 2. Opérationnalisation | normalisation, type lexical, occurrence lexicale, token de tokenizer | Définir précisément l'unité comptée |
| 3. Distribution | fréquence, rang, classement, longue traîne, hapax | Transformer un texte en distribution rang–fréquence |
| 4. Modèle | loi de Zipf, (f(r) \approx C/r^\alpha) | Décrire la décroissance sans la déclarer exacte |
| 5. Paramètres | échelle (C), exposant \(\alpha\), extension Zipf–Mandelbrot \(\beta\) | Lire l'effet de chaque paramètre sur la courbe |
| 6. Lecture statistique | axes log–log, pente, résidus, estimation, erreur de rang | Distinguer apparence graphique et preuve statistique |
| 7. Confrontation | corpus réels, variation interlinguistique, unités et genres | Montrer la portée et la dépendance au corpus |
| 8. Lien LLM | fréquence lexicale marginale, fréquence après tokenisation, exposition d'entraînement, probabilité conditionnelle | Relier prudemment les fréquences aux données d'apprentissage |
| 9. Limites et retour | explications proposées, diversité lexicale, causalité, représentativité | Répondre à la question initiale sans surinterpréter |

**Relations principales :**

- un corpus et une convention de segmentation déterminent les occurrences observées ;
- les occurrences déterminent les fréquences ; le tri des fréquences détermine les rangs ;
- le modèle de Zipf décrit approximativement la relation entre rang et fréquence ;
- Zipf–Mandelbrot ajoute un décalage des rangs, sans être automatiquement un meilleur modèle ;
- la fréquence marginale d'une unité dans un corpus n'est pas la probabilité conditionnelle du prochain token calculée par un LLM ;
- le tokenizer transforme les unités textuelles en unités de modèle : les deux distributions ne sont donc pas interchangeables.

**Résultat attendu.** Le lecteur sait lire une distribution rang–fréquence, expliquer ce que représentent ses paramètres, identifier les biais d'estimation et formuler une connexion LLM qui ne confond pas statistique de corpus et mécanisme prédictif.

**Frontières éditoriales.** Les comparaisons contrôlées de corpus, l'estimation, les rééchantillonnages et les analyses de discours sont de la pratique. Les développements Zipf–Mandelbrot, données multilingues détaillées, repères historiques et applications étendues sont désormais regroupés dans `zipf-law-deep-dive.qmd`. Ne pas insérer Zipf dans le graphe computationnel du Transformer.

## 2. Ressources ingérées et leur modèle

| Ressource | Modèle reconstruit / contribution propre | État d'inspection connu |
|---|---|---|
| Piantadosi (2014), [critical review](https://doi.org/10.3758/S13423-014-0585-6) — `piantadosi-zipf-word-frequency-2014` | Revue critique : relation rang–fréquence, distributions plus complexes que la loi simple, corrélation des erreurs lorsque rang et fréquence sont estimés sur le même échantillon, intérêt des découpages indépendants. | Texte inspecté de façon ciblée ; figures originales, code et données non inspectés. |
| Lestrade (2017), [Unzipping Zipf's law](https://doi.org/10.1371/journal.pone.0181987) — `lestrade-unzipping-zipfs-law-2017` | Proposition d'un mécanisme combinant classes syntaxiques et spécificité/réutilisabilité sémantique ; une hypothèse explicative parmi d'autres, non un consensus. | Texte ciblé ; figures et suppléments non inspectés intégralement, code non exécuté. |
| Pilgrim & Hills (2021), [Bias in Zipf's law estimators](https://doi.org/10.1038/s41598-021-96214-w) — `pilgrim-hills-bias-zipf-estimators-2021` | Problème d'estimation des rangs empiriques, biais des estimateurs et difficulté de la queue rare ; complète la critique méthodologique de Piantadosi. | Article et certaines figures inspectés ; code, données et supplément non audités/exécutés. |
| Linders & Louwerse (2023) — `linders-louwerse-zipf-spoken-dialog-2023` | Étend l'objet d'étude au dialogue oral et à plusieurs unités linguistiques ; évite de réduire toute régularité de fréquence au seul mot écrit. | Source recensée dans la collection ; couverture détaillée à reprendre dans le dossier avant toute affirmation plus fine. |
| Zipf (1949), [Human Behavior and the Principle of Least Effort](https://archive.org/details/humanbehaviorpri00zipf) | Source historique et cadre du principe de moindre effort ; ne fournit pas à lui seul une validation statistique contemporaine ni une explication causale universelle. | Référence historique ; inspection et droits des éventuels visuels à vérifier. |

## 3. Comparaison entre les ressources et la page

- **Socle repris :** Piantadosi fournit la formulation prudente et les pièges statistiques ; Pilgrim & Hills renforcent la critique des estimateurs ; Lestrade apporte une hypothèse explicative clairement étiquetée comme proposition.
- **Complémentarité :** Linders & Louwerse élargissent l'objet empirique au dialogue oral ; Zipf donne le contexte historique.
- **Choix éditorial de la page :** conserver une progression locale allant du texte de démonstration vers une loi statistique, plutôt qu'une revue de littérature. Le petit corpus motive le raisonnement mais ne valide pas Zipf.
- **Non-transfert :** ne pas importer dans la leçon les analyses d'estimation, bootstrap, corpus politiques ou linguistique quantitative avancée ; elles relèvent des exercices/labos.
- **Point de vigilance central :** une distribution de fréquences marginales n'est ni le softmax du modèle ni sa distribution conditionnelle du prochain token.

## 4. Route de progression

1. Terminer les corrections de fond et de visualisation déjà listées dans #1653.
2. Faire vérifier les comptes, les paramètres, les résidus et la distinction marginal/conditionnel dans les deux langues.
3. Faire une relecture non spécialiste réelle et consigner les incompréhensions, sans assimiler CI et acceptation pédagogique.
4. Créer les approfondissements seulement si une question autonome, des sources suffisantes et un contenu non redondant sont établis.
5. Garder les expériences quantitatives dans la page Practice dédiée et le laboratoire suivi séparément.

---

# Porte 02 — Combien de bits contient la surprise d'un événement ?

- **Page FR :** `site/fr/surprisal-information-content.qmd`
- **Page EN :** `site/en/surprisal-information-content.qmd`
- **Issue :** [#1666](https://github.com/JM-Brun/llm-lab/issues/1666)
- **Pratique :** [expérience de théorie de l'information](https://jm-brun.github.io/llm-lab/fr/experience-information-theory.html#surprisal-experiments) — les trois expériences de variation de probabilité, de contexte et de distribution y sont regroupées.

## 1. Modèle conceptuel et progression de la page

**Question directrice.** Comment quantifier la surprise d'un token observé, et pourquoi cette quantité diffère-t-elle de l'incertitude d'une distribution avant observation ?

**Intention pédagogique.** Faire calculer une quantité à partir d'une probabilité prédictive explicite, puis distinguer l'information d'une issue observée de l'espérance de cette information.

| Étape | Idées / notions | Fonction dans le raisonnement |
|---|---|---|
| 1. Situation prédictive | contexte (c), candidats, distribution (p(\cdot\mid c)) | Définir ce que le modèle croit possible avant l'observation |
| 2. Issue observée | cible (x), probabilité attribuée (p(x\mid c)) | Séparer la distribution de l'événement effectivement réalisé |
| 3. Information propre | (I(x\mid c)=-\log_b p(x\mid c)) | Quantifier le surprisal et introduire bits/nats |
| 4. Propriétés | monotonie, non-négativité, additivité | Justifier le logarithme à partir de ses propriétés |
| 5. Dépendance | probabilité conditionnelle, règle de chaîne | Passer d'événements indépendants à des séquences dépendantes |
| 6. Incertitude avant observation | entropie comme espérance du surprisal | Distinguer valeur observée et moyenne prédictive |
| 7. Séquences et LLM | somme des log-probabilités conditionnelles, score/NLL | Relier la théorie au score d'une séquence sans confondre les quantités |
| 8. Limites | dépendance au modèle/distribution, zéro-probabilité, sémantique | Éviter d'interpréter la surprise comme émotion, vérité ou importance |

**Relations principales :**

- le contexte détermine la distribution prédictive ;
- l'observation sélectionne une issue et sa probabilité ;
- le surprisal est une fonction de cette probabilité ;
- l'entropie est l'espérance du surprisal sur toutes les issues possibles ;
- la règle de chaîne décompose la probabilité d'une séquence en probabilités conditionnelles ;
- la somme des surprisals conditionnels donne l'information propre de la séquence ; sous un modèle de langage, elle correspond au score négatif associé aux tokens observés.

**Résultat attendu.** Le lecteur peut calculer le surprisal d'une cible, calculer/interpréter l'entropie de la distribution, expliquer leur différence et relier la règle de chaîne au score d'une séquence.

**Frontières éditoriales.** Ne pas confondre surprisal, entropie, entropie croisée, KL et loss d'entraînement. Ces notions sont liées mais ne sont pas synonymes. La page reste centrée sur le surprisal observé et l'incertitude prédictive ; les trois expériences guidées (variation de probabilité, de contexte et de distribution) sont dans `experience-information-theory.qmd`. Les dérivations avancées de codage, cross-entropy/KL ou compression ont leurs pages dédiées.

## 2. Ressources ingérées et leur modèle

| Ressource | Modèle reconstruit / contribution propre | État d'inspection connu |
|---|---|---|
| Shannon (1948), [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) — `shannon-mathematical-theory-communication-1948` | Source primaire : entropie d'une source discrète et entropie conditionnelle ; théorème de codage sans bruit et limite asymptotique de débit. Les hypothèses de source et de codage doivent rester explicites. | Extraction atomique de définitions et théorème enregistrée ; conserver les hypothèses et ne pas assimiler entropie, cross-entropy et longueur finie exacte. |
| 3Blue1Brown, *Reinventing entropy* (part 1) — `3blue1brown-reinventing-entropy-compression-intelligence-part-1-2026` | Progression visuelle reconstruite : source de messages → code préfixe/arbre binaire → longueur idéale → information et entropie → taux d'entropie. | Transcription horodatée complète inspectée ; pas d'inspection audiovisuelle image par image. |
| 3Blue1Brown, *Cross entropy and compression* (part 2) — `3blue1brown-cross-entropy-compression-intelligence-part-2-2026` | Distingue distribution du code et distribution des données ; construit la cross-entropy, le coût excédentaire/KL, la log-loss de pré-entraînement et la distillation teacher–student. | Captions et sections de scripts Manim inspectées ; pas de reproduction indépendante ni d'inspection audiovisuelle complète. |
| Wayland & Zhang (2026), *Information Theory for LLMs* — `wayland-zhang-information-theory-llm-2026` | Vue large : information propre, entropie, cross-entropy/KL, attention/information mutuelle, Landauer, compression et V-information. Utile pour cartographier les prolongements, pas comme source unique de la définition de base. | Corps d'article complet disponible dans la récupération indexée ; inspection DOM, médias intégrés, notebook et validation externe non établis. |

## 3. Comparaison entre les ressources et la page

- **Socle repris :** Shannon fonde les définitions et propriétés ; 3Blue1Brown part 1 donne une progression visuelle vers l'entropie ; la page resserre l'entrée sur le surprisal d'une issue.
- **Complémentarité :** la partie 2 de 3Blue1Brown éclaire la frontière vers cross-entropy, KL, log-loss et distillation ; Wayland & Zhang cartographient les extensions informationnelles propres aux LLM.
- **Choix éditorial de la page :** l'exemple Paris/Lyon rend visible la différence entre cible observée (3,32 bits) et entropie prédictive (environ 1,02 bit) avant d'introduire la règle de chaîne.
- **À ne pas importer dans le récit principal :** développement complet de la compression optimale, KL, V-information, information mutuelle, Landauer ou distillation. Ces sujets sont des branches facultatives.
- **Lacune à vérifier :** la page doit s'assurer que l'entropie est bien introduite comme espérance, avec le même support et la même distribution que le calcul du surprisal ; l'exemple ne doit pas laisser croire qu'une seule cible suffit à calculer l'entropie.

## 4. Route de progression

1. Valider les calculs et unités, notamment l'exemple numérique et l'entropie de la distribution.
2. Revoir le passage surprisal → entropie → règle de chaîne, en explicitant à chaque fois la variable aléatoire et la distribution.
3. Vérifier les liens vers entropie, vraisemblance et cross-entropy pour éviter les répétitions.
4. Contrôler le rendu de la figure, les équations, les liens et l'équivalence FR/EN.
5. Obtenir une relecture non spécialiste ; garder les calculs supplémentaires dans la page d'expérience.

---

# Porte 03 — Le tokenizer, ingénieur de compression

- **Page FR actuellement référencée :** `site/fr/tokenizer-design-evaluation.qmd`
- **Page EN :** `site/en/tokenizer-design-evaluation.qmd`
- **Issue :** [#1667](https://github.com/JM-Brun/llm-lab/issues/1667)
- **Pratique / expérience :** [exercices sur les données textuelles](https://jm-brun.github.io/llm-lab/fr/exercises-text-data.html#tokenizer-huggingface-probe) — la trace Python d'inspection d'un tokenizer réel y est déplacée ; le récit ne conserve que le protocole et l'interprétation.

## 1. Modèle conceptuel et progression de la page

**Question directrice.** Quel compromis existe entre taille du vocabulaire et longueur des séquences, et dans quelles conditions peut-on parler de compression ?

**Intention pédagogique.** Faire émerger un compromis à partir d'une décision concrète : deux tokenizers représentent les mêmes textes avec des longueurs différentes, mais la longueur seule ne suffit pas à choisir. La page doit conduire du problème à une comparaison reproductible, sans transformer le récit en catalogue d'algorithmes.

**Progression actuellement observée dans la page (avant révision).**

| Ordre actuel | Idées / notions | Fonction actuelle |
|---|---|---|
| 1. Mécanismes détaillés | WordPiece, score de paires, plus-long-match, Unigramme, Viterbi | Comparer les mécanismes de segmentation ; la page Stratégies de tokenisation porte déjà l'introduction générale |
| 2. Taille et budget | taille du vocabulaire, matrice d'embedding, projection de sortie, tokens vs époques | Montrer le compromis entre séquence et coût du modèle |
| 3. Protocole | corpus, versions, normalisation, tokens spéciaux, langues, qualité, latence et mémoire | Définir une comparaison reproductible |
| 4. Mesures | nombre de tokens, fertilité, caractères/octets par token, couverture, qualité aval | Éviter de réduire la décision à une métrique |
| 5. Évaluation empirique | études comparatives, équité multilingue, variation linguistique, limites des résultats | Contextualiser les preuves et leurs dénominateurs |
| 6. Ressources | travaux, figures, vidéo, documentation et code | Donner des pistes facultatives après l'argument principal |

**Progression narrative cible pour la porte.**

| Étape | Idées / notions | Fonction dans le raisonnement |
|---|---|---|
| 1. Décision concrète | même corpus, deux segmentations, budget de contexte | Faire apparaître la tentation « moins de tokens = meilleur » |
| 2. Mesure juste | texte identique, normalisation, versions, dénominateur | Définir ce qui peut être comparé |
| 3. Relier aux mécanismes | pipeline, vocabulaire, pré-tokenisation, BPE/WordPiece/Unigramme | Expliquer les différences sans interrompre le récit par une dérivation algorithmique ; renvoyer à la page canonique Stratégies de tokenisation |
| 4. Coûts couplés | longueur, taille du vocabulaire, embeddings, sortie, calcul | Montrer que le gain local peut déplacer le coût |
| 5. Évaluation | qualité aval, langues, scripts, tâches et budgets | Distinguer efficacité intrinsèque et utilité réelle |
| 6. Décision bornée | protocole, incertitude, reproductibilité, limites | Conclure selon un objectif explicite, pas par classement universel |

Les prérequis Unicode/UTF-8 et pipeline général restent des liens vers les pages canoniques lorsque leur rappel n'est pas nécessaire à l'argument ; ils ne sont pas enseignés en détail dans cette page Deepen. Les détails WordPiece/Unigramme sont propriétaires de `tokenization-strategies.qmd`, les résultats d'études de `tokenizer-multilingual-evaluation.qmd` et la trace Python de `exercises-text-data.qmd`.

**Relations principales :**

- normalisation et pré-tokenisation contraignent les unités candidates ;
- l'algorithme d'apprentissage construit un vocabulaire et des règles/paramètres de segmentation ;
- l'encodage transforme un texte en séquence d'IDs ;
- taille du vocabulaire et longueur de séquence ont des effets distincts sur les coûts ;
- compression, mémoire, calcul et qualité en aval sont des axes distincts ;
- les résultats dépendent du corpus, de la langue, du tokenizer, du modèle, du budget et de la tâche.

**Résultat attendu.** Le lecteur peut concevoir une comparaison contrôlée, expliquer pourquoi les longueurs diffèrent et interpréter le compromis sans assimiler compression et qualité.

**Décision éditoriale appliquée.** Conserver `tokenizer-design-evaluation` comme page canonique de la porte 03, avec une narration centrée sur le compromis de conception, les coûts et une décision sous contraintes. Les mécanismes détaillés WordPiece/Unigramme sont intégrés à la page existante `tokenization-strategies.qmd`. Les études, métriques multilingues et ressources de recherche sont déplacées vers `tokenizer-multilingual-evaluation.qmd`. La trace Python d'inspection d'un tokenizer réel rejoint la page de pratique `exercises-text-data.qmd`. Il n'y a pas de deuxième leçon calendrier.

**Relations principales :**

- les choix de normalisation et de pré-tokenisation contraignent les unités disponibles ;
- l'algorithme d'apprentissage construit un vocabulaire et des règles/paramètres de segmentation ;
- l'encodage transforme un texte en séquence d'IDs ;
- la taille du vocabulaire et la longueur de séquence ont des effets distincts sur les coûts ;
- compression, mémoire, calcul et qualité en aval sont des axes de mesure distincts ;
- les résultats dépendent du corpus, de la langue, du tokenizer, du modèle, du budget et de la tâche.

**Résultat attendu.** Le lecteur peut concevoir une comparaison contrôlée de tokenizers, expliquer les différences de pipeline, mesurer la longueur et interpréter les compromis sans assimiler compression et qualité.

**Décision de réutilisation résolue.** La page existante reste propriétaire de la porte et conserve son identité canonique. Son contenu est redistribué par fonction pédagogique, sans créer de copie calendrier : mécanismes dans `tokenization-strategies.qmd`, résultats empiriques dans `tokenizer-multilingual-evaluation.qmd`, pratique Python dans `exercises-text-data.qmd`.

## 2. Ressources ingérées et leur modèle

| Ressource | Modèle reconstruit / contribution propre | État d'inspection connu |
|---|---|---|
| Gage (1994), *A New Algorithm for Data Compression* — `philip-gage-byte-pair-compression-1994` | Algorithme historique de substitution par paires d'octets fréquentes, avec enregistrement des substitutions pour reconstruire la séquence. Source de l'idée historique BPE, mais pas une spécification de tokenizer subword moderne. | Extraction algorithmique ; distinguer compression byte-level et tokenisation moderne. |
| Karpathy, *Let's build the GPT Tokenizer* — `andrej-karpathy-gpt-tokenizer-video` | Progression pédagogique : Unicode → UTF-8 → octets → vocabulaire de base byte-level → comptage/fusions BPE → ordre des merges → encodage/décodage et conventions de tokenizer. | Transcription et chapitres partiellement inspectés ; visuels non examinés systématiquement, date/révision et liens incomplets. |
| Goldman et al. (2024), [Unpacking Tokenization](https://aclanthology.org/2024.findings-acl.134/) — `goldman-unpacking-tokenization-2024` | Évalue le lien entre support d'entraînement BPE, compression intrinsèque et performances aval ; observe des corrélations dans des conditions spécifiques, pas une loi universelle. | PDF et résultats principaux inspectés ; code, artefacts, données et reproduction non audités. |
| Schmidt et al. (2024), [Tokenization Is More Than Compression](https://aclanthology.org/2024.emnlp-main.40/) — `schmidt-tokenization-more-than-compression-2024` | Décompose l'analyse en pré-tokenisation, construction du vocabulaire et segmentation ; PathPiece traite la segmentation minimale pour vocabulaire fixe. Met en garde contre l'usage du seul nombre de tokens comme proxy de qualité. | PDF, figures principales et tableaux sélectionnés inspectés ; code, vocabulaires et données non audités/exécutés. |
| Ali et al. (2024), *The Impact of Tokenizer Choice on Language Model Training* — `ali-tokenizer-choice-llm-training-2024` | Compare critères intrinsèques/extrinsèques et coûts de calcul dans un protocole de choix de tokenizer ; apporte un cadre d'évaluation plus large que la compression seule. | PDF et tableaux/figure de calcul inspectés ; code, artefacts et données non audités ; variance multi-seed non établie. |
| Arnett et al. (2025), *Explaining and Mitigating Crosslingual Tokenizer Inequities* — `arnett-explaining-mitigating-crosslingual-tokenizer-inequities-2025` | Analyse les écarts d'efficacité de tokenisation entre langues et les effets de vocabulaire/pré-tokenisation ; apporte une dimension d'équité et de comparaison linguistique contrôlée. | PDF et certaines figures/annexes inspectés ; artefacts et données non exécutés, généralisation à ne pas extrapoler sans réserve. |
| Wegmann et al. (2025), *Tokenization and Language Variation* — `wegmann-tokenization-language-variation-2025` | Montre que l'effet de variation linguistique dépend de la tâche : certaines tâches doivent être robustes aux variations, d'autres doivent les préserver. Complément pour la définition des objectifs d'évaluation. | PDF et résultats principaux inspectés ; pas de reproduction ni audit complet du code/dataset. |
| Hugging Face Tokenizers, [pipeline](https://huggingface.co/docs/tokenizers/python/latest/pipeline.html), [BPE](https://huggingface.co/docs/tokenizers/python/latest/api/reference.html#models.BPE), [WordPiece](https://huggingface.co/docs/tokenizers/python/latest/api/reference.html#models.WordPiece), [Unigram](https://huggingface.co/docs/tokenizers/python/latest/api/reference.html#models.Unigram) | Modèle d'implémentation : normalisation → pré-tokenisation → modèle → post-traitement, avec comportements spécifiques aux implémentations. Sert à décrire les responsabilités du pipeline, pas une règle universelle. | Documentation inspectée dans l'audit ciblé ; les implémentations et versions doivent être fixées dans tout benchmark. |

## 3. Comparaison entre les ressources et la page

- **Socle mécanistique :** Gage documente l'origine byte-pair substitution ; Karpathy fournit une reconstruction pédagogique de BPE byte-level ; Hugging Face décrit un pipeline implémentable.
- **Socle expérimental :** Goldman teste une relation compression/performance dans des conditions déterminées ; Schmidt montre pourquoi le nombre de tokens seul ne suffit pas ; Ali élargit les critères aux coûts et résultats ; Arnett et Wegmann apportent des objectifs multilingues et dépendants des tâches.
- **Écart avec la page actuelle :** les sources soutiennent une histoire centrée sur un texte, des segmentations comparées et des critères de décision. La page existante présente aujourd'hui surtout une leçon avancée de conception/évaluation ; elle ne met pas encore assez en scène le problème concret et le même corpus passé dans plusieurs segmentations.
- **Risque de simplification :** « moins de tokens = meilleure compression = meilleur modèle » est faux comme conclusion générale. Les mesures et les résultats doivent garder leurs conditions expérimentales.
- **Lacune à traiter :** fixer une unité de référence, un corpus comparable, les versions et paramètres des tokenizers, les règles de normalisation, puis séparer longueur, taille de vocabulaire, coût système et qualité aval.

## 4. Route de progression

1. Vérifier que l'ouverture narrative, l'exemple de segmentation et le tableau des coûts conduisent sans rupture vers le protocole de comparaison.
2. Vérifier la cohérence entre le récit, la page Stratégies de tokenisation, l'approfondissement empirique et la page de pratique.
3. Contrôler les hypothèses du cas chiffré construit (positions d'attention, taille du vocabulaire, embeddings et partage des poids).
4. Vérifier FR/EN, liens, ancres, accessibilité, rendu responsive et relecture non spécialiste chronométrée.

---

## Relations entre les trois portes

Les portes sont indépendantes pour le lecteur et ne forment pas une chaîne de prérequis. Elles partagent néanmoins un thème de fond : la représentation statistique du langage.

- **Porte 01** observe la distribution des formes lexicales dans un corpus.
- **Porte 02** quantifie l'information associée à une issue selon une distribution probabiliste et distingue cette quantité de l'entropie.
- **Porte 03** étudie comment un système de tokenisation transforme le texte en unités discrètes et comment évaluer cette représentation.

Le lien conceptuel est donc une comparaison de niveaux, pas une dépendance directe : fréquence empirique des formes ≠ probabilité prédictive conditionnelle ; surprisal d'un token ≠ longueur en tokens ; compression d'une séquence tokenisée ≠ qualité du modèle.

Aucun de ces trois sujets ne doit être injecté artificiellement dans le forward pass du Transformer. Les relations sont conceptuelles et statistiques, non une succession d'opérations d'exécution.

## Contrôles transversaux avant clôture

- [ ] Les métamodèles restent synchronisés avec le contenu FR/EN et les pages canoniques réellement retenues.
- [ ] Chaque ressource citée existe dans le catalogue et son `source_id` correspond à une extraction vérifiable.
- [ ] La complétude d'une reconstruction et le niveau d'inspection de la source sont explicitement distingués.
- [ ] Chaque affirmation empirique reste dans le périmètre et les conditions de la source.
- [ ] Les pages du calendrier ne contiennent pas de banque d'exercices ; elles pointent vers Practice.
- [ ] Les branches d'approfondissement ne deviennent pas des prérequis cachés.
- [ ] Les validations techniques, visuelles et pédagogiques sont enregistrées séparément.


## Recentrage éditorial de la porte 01 — 30 novembre 2026

### Retour critique sur le cadrage initial

Le cadrage précédent (« Pourquoi le mot “je” revient-il si souvent ? »), puis sa tentative de généralisation (« Pourquoi les mots ne sont-ils pas utilisés uniformément ? »), ne convient pas. La formulation inverse (« Pourquoi trouve-t-on tant de mots rares ? ») ne corrige rien : elle déplace simplement l'attention de la tête vers la queue de la distribution.

Ces formulations fabriquent une énigme à partir d'une évidence linguistique. Le lecteur sait déjà que les articles, prépositions, pronoms et autres formes fonctionnelles sont fréquents, et que le vocabulaire spécialisé ou dépendant du sujet l'est moins. La question « pourquoi les fréquences sont-elles inégales ? » ne constitue donc pas, à elle seule, une promesse pédagogique intéressante. Elle risque en outre de faire croire que l'article va fournir une explication causale générale, alors que son contenu principal porte sur la description statistique.

**Décision : abandonner la question causale ou pseudo-naïve comme principe organisateur.** Ne pas chercher une nouvelle question simplement en reformulant l'inégalité, la rareté ou l'omniprésence. Le sujet est la structure quantitative des fréquences lexicales et l'évaluation d'un modèle descriptif.

### Objet scientifique réel

L'article doit faire comprendre une distinction essentielle :

- Le fait que les fréquences soient inégales est un constat intuitif et peu informatif en soi.
- Le fait que les fréquences décroissent lorsqu'on classe les formes par fréquence est en partie tautologique : c'est la définition même du rang.
- **Ce qui mérite l'enquête est la forme quantitative de cette décroissance** : à quelle vitesse la fréquence baisse-t-elle avec le rang ? La relation ressemble-t-elle à une loi de puissance ? Sur quelle plage de rangs et avec quelles déviations ? Est-ce stable entre corpus, genres, langues ou unités ?
- La loi de Zipf est une proposition de modélisation de cette forme, pas le nom savant de l'inégalité ordinaire et pas une explication de son origine.

La progression intellectuelle doit ainsi passer de données observées à une représentation, puis à l'évaluation de cette représentation :

1. **Construire une distribution mesurable.** Définir le corpus, l'unité comptée, la normalisation et les fréquences.
2. **Représenter les fréquences.** Classer les formes et construire la courbe rang–fréquence. Expliquer ce que le classement impose déjà et ce qu'il reste à découvrir.
3. **Formuler une régularité quantitative.** Introduire la loi de puissance de Zipf comme hypothèse descriptive : (f(r) \approx C/r^\alpha).
4. **Évaluer le modèle.** Lire l'échelle et l'exposant, comprendre l'intérêt du graphique log–log, mais aussi ses limites : une droite visuelle ne suffit pas à valider une loi de puissance ; l'ajustement, les résidus, les plages de rang et les biais d'estimation comptent.
5. **Comparer et interpréter avec prudence.** Examiner ce qui varie entre corpus et ce que cette régularité permet — ou ne permet pas — de conclure.
6. **Relier aux modèles de langage.** Expliquer les conséquences de distributions d'entraînement hétérogènes sans confondre fréquence marginale d'une forme et probabilité conditionnelle prédite par le modèle.

La longue traîne et les hapax restent des caractéristiques utiles à observer, mais ils ne doivent pas devenir une nouvelle énigme évidente (« pourquoi tant de mots rares ? »). Ils servent à caractériser la distribution et à montrer où les estimations deviennent fragiles.

### Proposition de titre et de promesse éditoriale

Privilégier un titre descriptif qui annonce l'objet d'étude plutôt qu'une question artificiellement intrigante.

**Proposition recommandée :**

- **Titre :** « Des fréquences lexicales à la loi de Zipf »
- **Sous-titre :** « Mesurer une distribution, évaluer un modèle et comprendre ses limites. »

Cette formulation annonce une démarche scientifique et une progression. Elle ne promet ni de révéler que les mots n'ont pas tous la même fréquence, ni d'expliquer universellement pourquoi.

Autres options recevables, à départager lors de la réécriture de la page :

- « La structure statistique des fréquences lexicales » — plus précis et plus neutre, mais plus académique.
- « La loi de Zipf à l'épreuve des textes » — plus dynamique, à condition que l'article confronte réellement le modèle à des données et ne se limite pas à présenter sa formule.
- « Rang, fréquence et loi de puissance » — très explicite, mais moins accessible comme titre de calendrier.

À éviter :

- toute question du type « Pourquoi les mots sont-ils inégalement fréquents ? », « Pourquoi certains mots sont-ils rares ? » ou « Pourquoi quelques mots dominent-ils ? » ;
- les titres qui présentent la loi de Zipf comme une loi universelle ou une explication causale ;
- les titres qui font de la seule présence de mots-outils fréquents le phénomène à découvrir.

**Promesse au lecteur :** partir d'un comptage réel, construire une distribution rang–fréquence, comprendre ce que la loi de Zipf approxime, examiner la qualité et les limites de cette approximation, puis établir ce que cette structure change pour l'analyse des textes et l'apprentissage des LLM.

### Accroche et question de travail

Éviter une ouverture qui demande au lecteur de s'étonner de la fréquence des articles ou de la rareté des noms spécialisés. Commencer par un objet visuel ou une opération : un tableau de fréquences, puis son classement et sa représentation graphique.

Exemple de logique d'ouverture (à adapter au texte et aux figures réels, pas à recopier mécaniquement) :

> Compter les mots d'un texte produit un tableau de fréquences. Les classer du plus fréquent au moins fréquent produit une suite de fréquences non croissante — ce que le classement garantit déjà. Mais quelle est la forme précise de cette décroissance ? Peut-elle être décrite par une relation mathématique simple, et cette relation résiste-t-elle lorsqu'on change de texte ou de corpus ?
>
> La loi de Zipf propose une réponse sous la forme d'une relation entre le rang d'une forme et sa fréquence. Il reste à voir ce que cette relation décrit réellement, comment l'évaluer et où elle cesse d'être une bonne approximation.

**Question scientifique de travail :** dans quelle mesure une loi de puissance décrit-elle la distribution rang–fréquence des unités lexicales observées dans un corpus, et quelles sont les limites de cette description ?

Cette question est non triviale : elle porte sur une forme fonctionnelle et sa validité empirique, non sur l'existence attendue d'écarts de fréquence. Elle invite à confronter un modèle à des observations sans préjuger du résultat.

### Inventaire de conservation et redistribution

La refonte est une redistribution éditoriale, pas une suppression. Chaque élément actuel doit avoir une destination explicite.

| Élément actuel | Décision | Destination / traitement |
|---|---|---|
| Question centrée sur « je » | Remplacer | Le texte à la première personne reste un exemple de corpus, pas le problème général |
| Texte d'exemple et définition du corpus | Conserver, resserrer | Matériau concret pour compter et construire la distribution ; préciser qu'il n'est pas représentatif du français |
| Normalisation et règles de comptage | Conserver en version compacte | Nécessaires à la reproductibilité et à la définition de la mesure |
| Type lexical / occurrence / token de tokenizer | Conserver | Distinction structurante entre statistique lexicale et unités du modèle |
| Tableau des fréquences, ex æquo et longue traîne | Conserver en version synthétique | Décrire la distribution locale ; ne pas en faire une révélation en soi |
| Limite du petit échantillon | Conserver | Le texte motive la méthode, mais ne valide pas une régularité générale |
| Rang et fréquence | Conserver en explicitant la tautologie du tri | Le classement produit une suite de fréquences non croissante ; l'objet intéressant est la forme quantitative de la décroissance |
| Formule de Zipf, rang, fréquence et intuition de α | Conserver | Cœur de la modélisation |
| Paramètres C et α, exemple numérique et lecture log–log | Conserver l'intuition, réduire les détails | Faire comprendre l'échelle et la pente ; déplacer estimation et diagnostics avancés vers le deep dive |
| Ajustement, résidus et limites de l'inférence | Synthétiser / approfondir | Un avertissement concret dans la porte ; méthodes et biais dans le deep dive |
| Zipf–Mandelbrot et rôle détaillé de β | Déplacer / résumer | Le deep dive couvre le décalage, les courbes et les paramètres |
| Tableau multilingue et valeurs Lavi-Rotbain & Arnon | Déplacer | Conserver données, contexte et précautions dans le deep dive ; une conclusion prudente peut rester dans la porte |
| Histoire Estoup–Zipf–Mandelbrot | Déplacer | Deep dive |
| Applications détaillées (audit, recherche, entraînement, textes générés) | Fusionner / déplacer | Deep dive ; la porte garde une synthèse des conséquences |
| TF-IDF, BM25 et compression d'index | Déplacer les détails, conserver la nuance | Méthodes exploitant des statistiques de fréquence, pas des calculs de Zipf |
| BPE et segmentation subword | Relier plutôt que dupliquer | Renvoi vers Tokenization strategies ; garder une conséquence concise sur la représentation des formes |
| Fréquence marginale vs probabilité conditionnelle (p_\theta(x_t \mid x_{<t})) | Conserver | Lien conceptuel essentiel avec les LLM |
| Limites statistiques et dépendance rang–fréquence | Synthétiser / approfondir | Expliquer que le fit dépend du corpus, de l'unité, de la plage de rangs et de l'estimateur |
| Retour au corpus et conclusion | Réécrire | Répondre à la question de travail : mesure, forme observée, modèle, qualité de description et limites |
| Exercices et comparaisons contrôlées | Ne pas intégrer | Page Practice et laboratoire #1605 |

Aucune formule, donnée, source, figure ou précaution ne doit disparaître sans destination documentée. Les éléments déplacés doivent être retrouvables dans le deep dive ou une page canonique existante ; ne pas créer une page par paramètre ou application.

### Architecture cible de l'article principal

1. **Du texte à une distribution.** Partir du comptage, définir les unités et construire les fréquences. Le texte « je » sert de support concret, sans constituer une question générale.
2. **Représenter les fréquences par leur rang.** Montrer le classement et la longue traîne ; préciser que le caractère décroissant est imposé par la définition du rang.
3. **Une forme mathématique possible : la loi de Zipf.** Introduire (f(r) \approx C/r^\alpha) et donner l'intuition des paramètres.
4. **Que vaut cette approximation ?** Montrer ce que permet la représentation log–log et signaler qu'une apparence linéaire ne suffit pas à établir une loi de puissance. Rester à un niveau accessible ; renvoyer les diagnostics à l'approfondissement.
5. **Ce que la distribution permet de comprendre.** Relier prudemment la structure des fréquences à l'analyse des textes, à la couverture lexicale et aux données d'entraînement des LLM. Distinguer fréquence marginale et prédiction conditionnelle.
6. **Bilan et approfondissements.** Conclure sur la portée descriptive du modèle et ses limites ; renvoyer au deep dive pour les variantes, les données multilingues, l'histoire, les applications détaillées et les méthodes d'estimation, et à Practice pour les exercices.

Durée visée : environ 15 minutes. Il s'agit d'une enquête sur un modèle statistique, pas d'une revue exhaustive de Zipf.

### Répartition des responsabilités entre pages

- **Porte 01 :** construire une distribution à partir d'un texte, lire une courbe rang–fréquence, comprendre la proposition de Zipf et ses paramètres, apprécier les limites de l'interprétation, relier les fréquences aux LLM.
- **Deep dive Zipf :** Zipf–Mandelbrot, paramètres et courbes comparatives, données multilingues détaillées, histoire, applications développées, précautions d'estimation, biais des estimateurs et critique des interprétations.
- **Text data :** corpus, représentations textuelles et unités du pipeline ; ne pas y recopier la loi de Zipf.
- **Tokenization strategies :** BPE, segmentation subword, vocabulaire et compromis de représentation ; ne pas prétendre que BPE dérive de Zipf.
- **Practice :** estimation, comparaison de corpus, contrôle des facteurs de confusion, rééchantillonnage et résidus.
- **Laboratoire #1605 :** ELTeC, extraction TEI, comptages, rangs, incertitude et rééchantillonnage.

Les approfondissements restent facultatifs et ne deviennent pas des prérequis.

### Ordre d'exécution

1. Cartographier chaque paragraphe, formule, figure, donnée et source FR/EN vers sa destination (main, deep dive, page canonique, Practice ou laboratoire).
2. Vérifier que le deep dive absorbe les développements déplacés sans devenir un dépôt désorganisé.
3. Réécrire l'ossature FR : titre, sous-titre, accroche, transitions, intertitres et conclusion ; réutiliser les explications scientifiques existantes autant que possible.
4. Redistribuer les développements, fusionner les répétitions et ajouter des renvois explicites.
5. Synchroniser EN avec la même intention, architecture et frontière de contenu, sans traduction mécanique.
6. Contrôler séparément les comptages validés (FR : 217 occurrences / 125 types ; EN : 196 / 127), équations, unités, valeurs, figures, références, ancres et liens. Ne pas forcer les comptages FR/EN à être identiques.
7. Vérifier page-map, métadonnées, hiérarchie, relations, cartes/graphe, liens vers Text data et Tokenization, navigation FR/EN. Garder les métadonnées invisibles.
8. Build Quarto et tests, inspection réelle desktop/mobile, puis relecture novice sans coaching et mesure de durée. Une CI verte ne vaut pas validation pédagogique.

### Critères d'acceptation

- Le titre et l'ouverture annoncent une enquête sur la forme quantitative de la distribution, pas une évidence sur l'inégalité des fréquences.
- Le lecteur comprend que la décroissance avec le rang est en partie induite par le classement ; le point non trivial est la forme de cette décroissance.
- Il distingue données observées, représentation rang–fréquence, modèle de puissance et explication causale.
- Il comprend rang, fréquence et α, ainsi que ce qu'un ajustement log–log ne prouve pas.
- « Je » reste un exemple illustratif, pas la motivation centrale ni une preuve de généralité.
- Il comprend que les fréquences observées dépendent du corpus, des unités et des conventions.
- Les conséquences pour les LLM sont concrètes sans confondre fréquence marginale et probabilité conditionnelle.
- Les détails déplacés ont une destination documentée ; aucune information utile n'est supprimée.
- Le deep dive développe les points qui exigent plus de données, de méthode ou de contexte sans répéter la leçon.
- FR et EN partagent le même contrat pédagogique tout en conservant leurs comptages propres.
- Exercices et laboratoire restent séparés de la leçon.

### Points de vigilance

- Ne pas présenter l'inégalité des fréquences comme une découverte suffisante pour justifier l'article.
- Ne pas présenter la décroissance rang–fréquence comme une découverte indépendante du tri qui définit le rang.
- Ne pas transformer « longue traîne » ou « hapax » en une nouvelle question pseudo-évidente.
- Ne pas présenter les fréquences comme des constantes universelles de la langue.
- Ne pas faire du petit texte de 217 occurrences une preuve de la distribution générale.
- Ne pas présenter Zipf comme une loi exacte, universelle ou une explication causale.
- Ne pas inférer une loi de puissance de la seule apparence linéaire d'un graphique log–log.
- Ne pas confondre fréquence d'un mot, fréquence d'un token après segmentation et probabilité du prochain token.
- Ne pas transformer les conséquences en catalogue d'applications.
- Ne pas ajouter Heaps, hapax ou mesures de diversité à la porte principale ; leur éventuelle intégration au deep dive reste une décision distincte, conditionnée par un apport sourcé et non redondant.


### Audit structurel des pages publiées avant refonte — 30 novembre 2026

Les quatre pages FR/EN ont été relues intégralement sur la branche publiée (main). Cette cartographie décrit le contenu réellement présent ; elle complète l'inventaire conceptuel précédent et sert de contrat pour les déplacements. Elle ne constitue pas encore une modification des pages publiées.

#### Diagnostic éditorial du contenu actuel

Le défaut ne se limite pas au titre. L'ouverture annonce une question dont la réponse est déjà donnée par la composition du récit ; la première partie passe ensuite beaucoup de temps à confirmer cette évidence. La loi de Zipf arrive après cette démonstration, alors que la vraie question scientifique — la forme quantitative de la distribution et l'adéquation du modèle — devrait structurer le récit dès le début.

Autre problème : le texte présente actuellement une courbe théorique synthétique, pas une estimation de Zipf sur son propre petit corpus. Il ne faut donc pas laisser croire que le récit a testé empiriquement la loi. Le petit texte sert à apprendre à définir les unités et construire un classement ; ses 217 occurrences (FR) et 196 occurrences (EN) sont beaucoup trop peu nombreuses pour une estimation fiable. L'article doit rendre cette séparation explicite : **exemple de comptage ≠ jeu de données permettant de valider Zipf**.

Enfin, plusieurs développements sont présents à la fois dans la leçon et dans le deep dive : variante de Zipf-Mandelbrot, résultats multilingues, applications, usages des statistiques de recherche et analyse des distributions de textes générés. Le deep dive possède déjà les sections capables de les accueillir ; la leçon doit conserver les intuitions nécessaires et renvoyer vers elles, pas les reproduire.

#### Cartographie de conservation par section — français et anglais

| Contenu actuel (FR / EN) | Décision pour la leçon principale | Destination ou traitement |
|---|---|---|
| Titre « Pourquoi le mot “je” revient-il si souvent ? » / “Why does the word ‘I’ appear so often?” | Remplacer | Titre descriptif centré sur l'objet : « Des fréquences lexicales à la loi de Zipf » / “From lexical frequencies to Zipf’s law” (titre anglais à valider éditorialement) |
| Accroche qui demande pourquoi les formes reviennent inégalement | Supprimer et reconstruire | Commencer par le problème de représentation : une fois les formes classées, quelle forme quantitative décrit la décroissance au-delà du simple fait que la courbe est décroissante ? |
| Texte narratif FR / récit anglais | Conserver | Matériau de comptage ; expliquer que le choix du récit influe sur son classement et ne constitue pas une preuve de généralité |
| Définition du corpus | Conserver, resserrer | Définition opérationnelle, critères de sélection |
| Conventions de normalisation | Conserver | Contrat de reproductibilité ; les différences de détail entre les règles FR/EN doivent être explicites et ne pas être artificiellement harmonisées |
| Comptes FR 217/125 et EN 196/127 | Conserver | Données locales vérifiées ; ne pas chercher à rendre les résultats identiques |
| Type lexical / occurrence / token de tokenizer | Conserver | Distinction indispensable entre unité linguistique comptée et unité de modèle |
| Tableaux de fréquences et ex æquo | Conserver en version compacte | Exemple de construction du classement ; éviter d'en faire la découverte ou le résultat central |
| Commentaire « je/I » en tête car récit à la première personne | Conserver en une phrase | Démontrer la dépendance au corpus et au genre ; ne pas prolonger par une explication évidente |
| « Beaucoup de formes n'apparaissent qu'une fois » | Conserver uniquement comme observation du tableau | Ne pas en faire le titre, la question directrice ou une énigme causale |
| Avertissement : échantillon trop petit pour estimer un exposant | Conserver et rendre plus visible | Séparer explicitement l'exemple didactique de l'étude empirique de Zipf |
| Présentation \(f(r)\propto r^{-\alpha}\), définitions et exemple numérique | Conserver | Cœur de la leçon ; préciser que le modèle porte sur la forme quantitative de la distribution |
| Interprétation de \(\alpha\) et de \(C\) | Conserver en version compacte | Donner l'intuition de la pente et de l'échelle ; éviter la répétition de trois explications proches |
| Passage log–log et dérivation | Conserver | Cœur mathématique accessible ; garder l'image synthétique en la légendant explicitement comme telle |
| Section Zipf-Mandelbrot détaillée | Déplacer | Deep dive : section zipf-mandelbrot / zipf-mandelbrot-law ; dans la leçon, une phrase de renvoi suffit au plus |
| Tableau des paramètres multilingues Lavi-Rotbain & Arnon et commentaires détaillés | Déplacer | Deep dive : section observations-multilingues / cross-linguistic-observations ; ne pas dupliquer les chiffres |
| Puces corpus / recherche d'information / LLM | Réduire | Garder une synthèse très courte des implications, puis renvoyer au deep dive pour les cas détaillés |
| Détails TF-IDF, BM25, indexation | Déplacer / garder une seule nuance | Deep dive : « À quoi sert-elle concrètement ? » / “What is it actually used for?” ; préserver la distinction entre Zipf et méthodes qui exploitent les fréquences |
| Détails BPE et segmentation | Déplacer / relier | Deep dive pour le lien indirect ; page canonique Tokenization strategies pour les mécanismes de segmentation |
| Fréquence marginale versus probabilité conditionnelle \(p_\theta(x_t\mid x_{<t})\) | Conserver, mais raccourcir légèrement | Lien LLM à forte valeur pédagogique ; garder l'exemple de continuation contextuelle, renvoyer au deep dive pour les développements |
| Liste des cinq limites statistiques | Conserver en version synthétique | Donner les limites nécessaires à une lecture prudente ; éviter la répétition avec la critique détaillée |
| Exemple Piantadosi (2014), sous-corpus indépendants, hexbin et résidus | Déplacer avec renvoi | Deep dive, dans une section dédiée à l'évaluation empirique/aux limites ; vérifier l'emplacement et l'ancre avant déplacement |
| Retour sur le corpus | Réécrire | Revenir sur ce que l'exemple permet de dire et surtout sur ce qu'il ne permet pas de tester |
| Exercices et corrigés | Garder le lien uniquement | Page Practice existante ; ne pas importer de questions dans la leçon |
| Conclusion « quelques formes dominent / longue traîne » | Réécrire | Résumer l'objet réel : une distribution empirique, une forme mathématique candidate, une qualité d'approximation et des limites |
| Bibliographie essentielle | Conserver une sélection minimale | Sources fondatrices et source de critique directement mobilisées dans la leçon ; les références historiques et comparatives détaillées restent dans le deep dive |

#### Éléments spécifiques à ne pas perdre lors de la synchronisation FR/EN

- Le corpus français et le corpus anglais sont deux textes différents, pas une traduction phrase à phrase. Leurs comptes, classements, règles de segmentation et formes d'exemple restent propres à chaque version.
- FR : 217 occurrences, 125 types ; 86 hapax. EN : 196 occurrences, 127 types ; 98 hapax.
- Les exemples « je » et “I” sont des illustrations du point de vue narratif. Ils ne constituent pas une comparaison entre langues.
- Les règles de comptage doivent être vérifiées sur les textes intégraux après toute modification, car une retouche du récit peut invalider les comptes.
- Les identifiants de figures (fig-advent-zipf-rank-frequency), les fichiers SVG distincts FR/EN, leurs textes alternatifs et leurs références croisées doivent être conservés ou mis à jour de façon cohérente.
- Les ancres du deep dive utilisées dans les liens diffèrent entre FR et EN (#zipf-mandelbrot / #zipf-mandelbrot-law, #observations-multilingues / #cross-linguistic-observations). Toute modification doit préserver les cibles propres à chaque langue.
- Les liens de navigation vers Practice, Text data, Tokenization, le calendrier et le sélecteur de langue doivent rester fonctionnels.
- Les métadonnées YAML et PAGE-MAP sont des contrats de navigation et d'indexation ; mettre à jour title, summary, scope et purpose si leur sémantique change, sans exposer les métadonnées internes dans le rendu.

#### Décision sur la preuve empirique

Le matériel actuel permet de construire un exemple de distribution et de présenter Zipf comme modèle, mais il ne contient pas une estimation réelle de Zipf effectuée sur le petit corpus de la porte. La courbe de la leçon est synthétique. Le tableau Lavi-Rotbain & Arnon et la figure de Piantadosi sont des résultats externes, déjà développés dans le deep dive.

La refonte ne doit donc pas inventer un ajustement sur les données du récit. Deux options sont recevables :

1. garder la leçon comme une initiation à la construction et à la lecture du modèle, en indiquant clairement que l'évaluation empirique est approfondie dans le deep dive ;
2. si l'on veut que la porte confronte elle-même Zipf à un corpus réel, ajouter une analyse sourcée, reproductible et suffisamment robuste, par exemple à partir du laboratoire ELTeC #1605. Cette option ne doit être retenue que si elle apporte un résultat compréhensible sans transformer la porte en protocole de recherche.

**Décision provisoire recommandée : option 1.** Elle évite d'inventer une validation, conserve la durée de lecture et respecte la séparation entre le récit, le deep dive et le laboratoire. Une phrase de transition doit néanmoins signaler clairement où commence l'évaluation empirique plus avancée.

#### Ordre d'exécution actualisé

1. Valider le titre et la promesse sans question rhétorique évidente.
2. Réécrire d'abord l'ouverture et le fil directeur : objet mesuré → rang → forme quantitative → modèle de Zipf → limites → implications.
3. Réduire la section de comptage au rôle d'exemple méthodologique ; préserver le corpus et les nombres, puis vérifier les comptes.
4. Garder la loi simple, l'intuition de \(\alpha\), la dérivation log–log et la figure synthétique.
5. Déplacer les développements déjà couverts par le deep dive (Zipf-Mandelbrot, tableau multilingue, usages détaillés, figure Piantadosi) sans perte ni duplication ; créer une section empirique dans le deep dive uniquement si l'emplacement actuel ne suffit pas.
6. Raccourcir le lien aux LLM sans supprimer la distinction marginal/conditionnel.
7. Réécrire retour, conclusion, titres de sections et bibliographie.
8. Appliquer le même contrat éditorial à l'anglais, sans traduire mécaniquement le texte français.
9. Recalculer les comptes sur les deux textes modifiés, vérifier toutes les ancres, figures, liens et métadonnées.
10. Build, contrôle visuel desktop/mobile, validation des liens et relecture novice chronométrée.
