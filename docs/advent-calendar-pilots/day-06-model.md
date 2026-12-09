# Modélisation conceptuelle — Porte 06 : quel rapport entre une sinusoïde et l’ordre des mots ?

**Rôle :** modèle individuel de l’histoire du jour 06.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1671 — encodage positionnel](https://github.com/JM-Brun/llm-lab/issues/1671).  
**Dossier de sources :** [day-06-source-dossier.md](day-06-source-dossier.md).  
**Pages de contexte :** `site/{fr,en}/positional-encoding.qmd`.

## 1. Content — représentation de l’histoire

### 1.1 Question directrice

Comment transformer une coordonnée scalaire en une représentation qui expose plusieurs échelles de variation, et pourquoi le choix des fréquences influence-t-il ce qu’un réseau apprend facilement ?

Le lien avec le langage est une application : la position d’un token est une coordonnée. Le sujet mathématique plus général est la représentation de coordonnées par des caractéristiques sinusoïdales à plusieurs fréquences (*Fourier features*), ainsi que la distinction entre expressivité d’une représentation et dynamique d’apprentissage.

### 1.2 Intention pédagogique

Partir d’une position numérique qui indique où se trouve un token sans préciser quelles variations le réseau doit pouvoir distinguer. Construire deux caractéristiques sinusoïdales sur le même intervalle, comparer leurs échelles, puis séparer trois niveaux :

1. les variations directement accessibles dans une représentation donnée ;
2. les fonctions qu’un réseau peut représenter ;
3. les fonctions qu’il apprend effectivement, et à quelle vitesse.

Revenir enfin au Transformer original comme application particulière, sans refaire la dérivation de l’encodage positionnel ni confondre sa banque déterministe avec les *random Fourier features* de Tancik et al.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question à laquelle l’étape répond | Résultat cognitif attendu |
|---|---|---|---|
| 1. Coordonnée brute | Position, coordonnée scalaire, variation | Un nombre de position constitue-t-il déjà une représentation utile ? | Distinguer localisation et caractéristiques disponibles au réseau |
| 2. Plusieurs échelles | Sinus, fréquence, phase, cycles par unité | Que change la fréquence sur un même intervalle ? | Lire une oscillation lente et une oscillation rapide |
| 3. Accès linéaire | Banque de caractéristiques, lecture linéaire | Pourquoi une caractéristique explicite rend-elle une composante directement accessible ? | Comprendre la dépendance entre représentation et capacité d’une lecture donnée |
| 4. Biais spectral | Expressivité, dynamique d’apprentissage, fréquence | Pouvoir représenter signifie-t-il apprendre au même rythme ? | Distinguer capacité de représentation et vitesse d’apprentissage |
| 5. Choix de la banque | Nombre de fréquences, bande passante, résolution, compromis | Faut-il toujours ajouter des fréquences ? | Comprendre que l’échelle fréquentielle est un choix de conception dépendant du problème |
| 6. Application au Transformer | Encodage sinusoïdal déterministe, fréquences géométriques, embeddings | En quoi l’encodage positionnel partage-t-il cette idée, et en quoi diffère-t-il des Fourier features étudiées pour les MLP ? | Relier les deux constructions sans les assimiler |
| 7. Limites | Banque finie, apprentissage, extrapolation | Que ne garantit pas une représentation sinusoïdale ? | Éviter les conclusions universelles sur l’expressivité, l’apprentissage et les longues séquences |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :** aucun concept du registre ne décrit actuellement précisément les *Fourier features* ou le biais spectral étudiés par cette histoire. Ne pas créer de concept pour remplir artificiellement le crosswalk.

**Concept canonique mobilisé comme contexte :**
- `positional-encoding` — mécanisme qui injecte ou expose l’information de position dans les calculs du modèle. La page canonique FR/EN en est la ressource propriétaire ; cette histoire apporte une lecture par les échelles fréquentielles, sans redéfinir le mécanisme.

**Pages de contexte :**
- `fr/positional-encoding` et `en/positional-encoding` — formule exacte du Transformer original, ajout aux embeddings, propriété de décalage relatif et comparaison avec d’autres mécanismes ;
- `fr/sinusoidal-positional-encoding-exercises` et `en/sinusoidal-positional-encoding-exercises` — exercice de transfert sur la composition de fréquences et la lecture linéaire.

**Relations explicatives à préserver :**
- une coordonnée scalaire \(x\) est transformée en plusieurs caractéristiques \(\sin(2\pi b_jx)\) et \(\cos(2\pi b_jx)\) ;
- chaque fréquence \(b_j\), exprimée en cycles par unité de \(x\), expose une échelle de variation ; la paire sinus/cosinus correspond à une phase nulle ;
- avec \(m\) fréquences, cette construction fournit \(2m\) caractéristiques scalaires ;
- une composante explicitement présente dans la banque peut être récupérée par une lecture linéaire adaptée ; cela ne prouve pas qu’un réseau non linéaire ne pourrait pas représenter ou apprendre cette composante depuis la coordonnée brute ;
- expressivité et dynamique d’apprentissage sont deux propriétés distinctes ;
- le biais spectral décrit une préférence de vitesse d’apprentissage observée dans les familles de réseaux et conditions étudiées ; il ne signifie pas une impossibilité de représenter les hautes fréquences ;
- les Fourier features de Tancik et al. modifient la représentation de coordonnées pour des MLP et utilisent des fréquences tirées d’une distribution ; elles ne sont pas l’algorithme d’encodage positionnel du Transformer original ;
- le Transformer original ajoute aux embeddings des paires sinus/cosinus selon une banque déterministe dont les fréquences suivent une progression géométrique ;
- dans la convention \(\sin(2\pi b_i p)\), la fréquence en cycles par position est \(b_i=\omega_i/(2\pi)\), avec \(\omega_i=10000^{-2i/d_{model}}\) en radians par position ;
- l’encodage positionnel fournit un signal de position ; il ne remplace ni le contenu lexical ni le calcul de l’attention ;
- les fréquences déterminent les échelles directement exposées, mais ne garantissent ni l’apprentissage d’une règle, ni une extrapolation universelle à des séquences arbitrairement longues.

### 1.5 Exemple mathématique à reconstruire

Sur \(x\in[0,1]\), comparer :
\[
s_1(x)=\sin(2\pi x),\qquad s_8(x)=\sin(16\pi x).
\]

La première composante effectue un cycle et la seconde huit cycles sur le même intervalle. Les valeurs de contrôle sont :

| \(x\) | \(s_1(x)\) | \(s_8(x)\) |
|---:|---:|---:|
| \(0\) | \(0\) | \(0\) |
| \(1/32\) | \(\sin(\pi/16)\approx0.195\) | \(1\) |
| \(1/16\) | \(\sin(\pi/8)\approx0.383\) | \(0\) |
| \(3/32\) | \(\sin(3\pi/16)\approx0.556\) | \(-1\) |
| \(1/8\) | \(\sin(\pi/4)\approx0.707\) | \(0\) |

Une lecture linéaire de \(x\) seul ne reproduit pas exactement ces oscillations. Si la caractéristique \(s_8(x)\) est déjà fournie, une lecture linéaire peut récupérer cette composante avec un poids égal à 1. La conclusion porte sur cette banque de caractéristiques et cette lecture, pas sur l’impossibilité générale d’un MLP non linéaire.

Pour une banque de \(m\) fréquences :
\[
\gamma(x)=
[\sin(2\pi b_1x),\cos(2\pi b_1x),\ldots,
\sin(2\pi b_mx),\cos(2\pi b_mx)].
\]
Elle contient \(2m\) caractéristiques scalaires. La fréquence doit toujours être accompagnée de son unité : cycles par unité de \(x\), ou radians par position pour la fréquence angulaire du Transformer original.

Le défi de transfert de Practice utilise :
\[
g(x)=\sin(2\pi x)+0.2\sin(16\pi x).
\]
Une lecture ne disposant que de la paire de fréquence 1 ne récupère pas directement la composante à huit cycles ; l’ajout de la caractéristique correspondante la rend accessible. Ce résultat ne constitue pas un théorème d’impossibilité pour les réseaux non linéaires.

La figure `advent-frequency-scales.svg` est une création originale à deux panneaux ; elle compare une et huit oscillations sur le même intervalle.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette histoire Deepen | Représentation de coordonnées par Fourier features, échelles fréquentielles, biais spectral, compromis de bande passante, lien conceptuel avec les encodages positionnels |
| `positional-encoding` | Définition et dérivation du mécanisme positionnel du Transformer, propriété de décalage, comparaison des familles de méthodes |
| Practice | Composition de fréquences et accessibilité par une lecture linéaire |
| Référentiels canoniques | Identifiants et relations dans `data/concepts.yml`, métadonnées des pages dans leurs fichiers Quarto |

Ne pas dupliquer la dérivation de la formule positionnelle ou la propriété de décalage relatif déjà présentes dans la leçon canonique. Ne pas transformer l’histoire en tutoriel de Fourier complet, en revue exhaustive du biais spectral ou en comparaison expérimentale de tous les encodages positionnels.

### 1.7 Sources et limites de preuve

- **Vaswani et al. (2017), *Attention Is All You Need*, section 3.5 :** ajout des encodages positionnels aux embeddings, sinus et cosinus à différentes fréquences, progression géométrique et motivation liée aux décalages. L’extrapolation est présentée comme une motivation/hypothèse des auteurs, pas comme une garantie universelle.
- **Rahaman et al. (2019), *On the Spectral Bias of Neural Networks*, PMLR 97 :** apprentissage préférentiel des basses fréquences dans les réseaux profonds ReLU et conditions étudiées. Ne pas universaliser le résultat.
- **Tancik et al. (2020), *Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains*, NeurIPS :** mappings de coordonnées par caractéristiques de Fourier et effets sur l’apprentissage de fonctions à haute fréquence dans les MLP étudiés. Ne pas assimiler ces fréquences échantillonnées à la banque déterministe du Transformer.

Les figures et calculs de la page illustrent une construction mathématique ; ils ne sont pas des mesures d’activations ou des résultats d’entraînement d’un LLM. Le dossier de sources précise les limites d’inspection et les affirmations autorisées.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-06-fourier-features
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 6
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1671
    lesson_pages:
      - fr/advent-calendar-story-day-06
      - en/advent-calendar-story-day-06
    contextual_pages:
      - fr/positional-encoding
      - en/positional-encoding
    practice_pages:
      - fr/sinusoidal-positional-encoding-exercises
      - en/sinusoidal-positional-encoding-exercises
  associated_concepts: []
  contextual_concepts:
    - positional-encoding
  related_models:
    source_dossier: docs/advent-calendar-pilots/day-06-source-dossier.md
    collection_model: docs/advent-calendar-model.md
  tags:
    - type:page-model
    - topic:fourier-features
    - calendar:advent-2026
    - day:06
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- `model.status: in-progress` décrit la validation de ce modèle ; il ne remplace ni `status: planned` des pages FR/EN, ni `page_status: in-progress` du manifeste.
- Le récit est une histoire Deepen autonome sur les représentations fréquentielles ; la leçon canonique sur l’encodage positionnel reste une ressource de contexte et de formalisation, pas un contenu à recopier.
- Conserver la distinction entre Fourier features pour MLP et encodage positionnel sinusoïdal déterministe du Transformer.
- Conserver les unités des fréquences (cycles par position ou radians par position) et la conversion \(b_i=\omega_i/(2\pi)\).
- Le biais spectral doit rester borné aux réseaux, tâches et conditions décrits par Rahaman et al. ; ne pas le présenter comme une loi universelle.
- Une caractéristique disponible dans la banque rend une composante accessible à la lecture spécifiée ; cela ne prouve pas une impossibilité de représentation depuis l’entrée brute par un réseau non linéaire.
- L’extrapolation en longueur de séquence reste une motivation attribuée aux auteurs du Transformer, pas une garantie.
- Aucun nouveau concept ni aucune relation ne sont créés par ce modèle ; réexaminer le registre seulement si une notion distincte est précisément définie et justifiée.
- La validation scientifique et les contrôles techniques déjà réalisés sur la prévisualisation ne valent ni publication ni approbation éditoriale.
- Toute modification du récit relève de #1671 ; la cohérence entre portes relève de #1513.
