# Modélisation conceptuelle — Porte 24 : réduire un modèle sans tout réentraîner

**Rôle :** modèle individuel Content / Meta de la leçon Deepen planifiée du jour 24.  
**Document commun :** [Modélisation du calendrier 2026](../advent-calendar-model.md).  
**Issue propriétaire :** [#1689 — quantification](https://github.com/JM-Brun/llm-lab/issues/1689).  
**Pages QMD FR/EN :** `site/{fr,en}/quantization.qmd` (actuellement `status: planned`).  
**Statut du manifeste :** `page_status: create` — proposition, pas publication ni approbation éditoriale.

## 1. Content — représentation de la leçon

### 1.1 Question directrice

Comment remplacer des poids flottants par des codes entiers de précision réduite, et quel compromis apparaît entre résolution, saturation et contraintes de déploiement ?

La leçon reconstruit un exemple de quantification symétrique sur 4 bits. Elle doit rendre explicites la plage de codes, l'échelle, le zéro-point, l'arrondi, le clipping et la déquantification, puis séparer l'erreur de reconstruction sur un petit vecteur des conséquences sur un modèle complet et sur son exécution matérielle.

### 1.2 Intention pédagogique

Partir d'un vecteur de cinq poids et d'une amplitude de calibration fixée indépendamment. Calculer chaque code, reconstruire les valeurs et mesurer l'erreur. Le dernier poids doit montrer le clipping, qui ne se confond pas avec l'erreur d'arrondi ordinaire.

Le parcours distingue ensuite :
1. le format numérique et ses paramètres ;
2. la méthode de quantification et le moment où elle intervient (PTQ ou QAT) ;
3. les opérandes visés (weight-only, W8A8, W4A16) ;
4. l'exécution réelle par un runtime, des kernels et un matériel compatibles.

### 1.3 Progression argumentative cible

| Étape | Objets et notions | Question | Résultat cognitif attendu |
|---|---|---|---|
| 1. Représentation réduite | Valeur réelle, code entier, échelle, zéro-point | Pourquoi le code seul ne suffit-il pas ? | Comprendre le couple code + paramètres de reconstruction |
| 2. Quantification symétrique | 4 bits, plage [-7,7], zéro-point nul | Quelle plage est utilisée et pourquoi ? | Distinguer le choix pédagogique de la plage de tous les formats INT4 |
| 3. Calcul reconstructible | Arrondi, clipping, déquantification | Comment obtenir les codes et les erreurs ? | Refaire le tableau et les métriques |
| 4. Calibration | Amplitude, résolution, saturation | Pourquoi le seuil est-il un compromis ? | Comprendre clipping vs pas de quantification |
| 5. Méthodes et opérandes | PTQ, QAT, weight-only, W8A8, GPTQ, AWQ, SmoothQuant | Ces noms désignent-ils la même chose ? | Distinguer format, opérandes, méthode et moment |
| 6. Déploiement | Packing, kernels, runtime, mémoire, latence | Moins de bits accélère-t-il nécessairement l'inférence ? | Séparer taille des codes, mémoire de travail et vitesse réelle |
| 7. Limites | Erreur locale, propagation, évaluation du modèle | Une faible MAE garantit-elle la qualité ? | Refuser l'extrapolation du petit vecteur au comportement du LLM |

### 1.4 Noyau conceptuel et relations

**Concept canonique associé :**
- `quantization` — réduction de la précision numérique utilisée pour représenter poids ou activations, afin de diminuer stockage ou coûts d'exécution.

**Concept canonique mobilisé comme contexte :**
- `model-compression` — famille plus large dans laquelle la quantification constitue une méthode parmi d'autres.

**Relations explicatives à préserver :**
- pour une quantification affine, \(q=\operatorname{clip}_{[q_{\min},q_{\max}]}(\operatorname{round}(x/s)+z)\) et \(\hat{x}=s(q-z)\) ;
- l'échelle \(s\), le zéro-point \(z\), leur granularité, la plage de codes et la convention d'arrondi sont nécessaires à la reconstruction ;
- dans l'exemple symétrique, \(z=0\) et la plage étroite signée est \([-7,7]\) ; le code \(-8\) disponible en complément à deux 4 bits est volontairement inutilisé pour conserver la symétrie ;
- le seuil de calibration réduit ou augmente le risque de clipping en échange d'un pas de quantification plus ou moins fin ;
- weight-only, W8A8 et W4A16 décrivent les opérandes et leurs précisions, pas des algorithmes ;
- PTQ et QAT décrivent le moment où la quantification intervient relativement à l'apprentissage ;
- GPTQ et AWQ sont ici des exemples PTQ weight-only ; SmoothQuant vise une configuration PTQ W8A8 et n'est pas interchangeable avec les deux premières ;
- le tenseur PyTorch int8 utilisé pour la lisibilité ne réalise pas le packing de deux codes INT4 dans un octet ;
- quantification des poids et quantification du cache KV concernent des budgets mémoire distincts ;
- la réduction du nombre de bits peut réduire le stockage et les transferts mémoire, mais ne garantit pas une accélération sans kernel adapté et sans goulot d'étranglement pertinent ;
- une faible erreur sur cinq poids ne garantit pas une faible variation de sortie, de perplexité ou de qualité du modèle.

### 1.5 Exemple numérique de référence

Le vecteur synthétique est :
\[
x=(-1.08,-0.43,0.17,0.86,1.73).
\]

Avec une amplitude de calibration \(a=1.40\), \(q_{\max}=7\) et une quantification symétrique sur \([-7,7]\) :
\[
s=\frac{a}{7}=0.20,\qquad
q=\operatorname{clip}_{[-7,7]}(\operatorname{round}(x/s)),
\qquad \hat{x}=sq.
\]

| \(x\) | \(x/s\) | \(q\) | \(\hat{x}\) | \(\hat{x}-x\) |
|---:|---:|---:|---:|---:|
| -1.08 | -5.40 | -5 | -1.00 | +0.08 |
| -0.43 | -2.15 | -2 | -0.40 | +0.03 |
| 0.17 | 0.85 | 1 | 0.20 | +0.03 |
| 0.86 | 4.30 | 4 | 0.80 | -0.06 |
| 1.73 | 8.65 | 7 | 1.40 | -0.33 |

Les métriques sur ces cinq valeurs sont MAE = 0.106, MSE = 0.02414 et erreur absolue maximale = 0.33. Le dernier poids est saturé par clipping.

Le contre-factuel \(s=1.73/7\approx0.24714\) évite ici le clipping et donne une MAE d'environ 0.0703, mais utilise le maximum du jeu évalué : ce n'est pas une procédure générale de calibration ni une comparaison équitable.

### 1.6 Frontières éditoriales et propriétaires

| Destination | Contenu |
|---|---|
| Cette leçon | Quantification symétrique, paramètres de reconstruction, exemple 4 bits, erreurs, calibration et limites de déploiement |
| `compression-revision` | Vue d'ensemble des méthodes de compression et budgets mémoire |
| `llm-computational-complexity` | Coûts mémoire/calcul et parallélisme |
| Documentation runtime | Compatibilité des formats, kernels, versions logicielles et matériels |

Ne pas présenter le petit exemple comme un benchmark de quantification d'un LLM. Ne pas prétendre que MAE/MSE prédisent la perplexité ou la qualité de génération. Ne pas promettre une accélération proportionnelle au nombre de bits. Ne pas assimiler GPTQ, AWQ et SmoothQuant.

Aucune destination Practice n'est déclarée dans le manifeste pour cette porte ; ne pas en inventer une dans les métadonnées.

### 1.7 Sources

- Frantar et al., *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers*.
- Lin et al., *AWQ: Activation-aware Weight Quantization*.
- Xiao et al., *SmoothQuant*.
- Documentation PyTorch sur la quantification et la quantification par canal.
- Documentation vLLM sur les formats et compatibilités runtime/matériel.

## 2. Meta — métadonnées de la modélisation individuelle

~~~yaml
model:
  id: advent-calendar-2026-day-24-weight-quantization
  kind: page-conceptual-model
  version: 1
  language: fr
  status: in-progress
  calendar:
    id: llm-advent-2026
    day: 24
    manifest: data/calendars/advent-2026.yml
    collection_model: docs/advent-calendar-model.md
  ownership:
    issue: 1689
    lesson_pages:
      - fr/quantization
      - en/quantization
  associated_concepts:
    - quantization
  contextual_concepts:
    - model-compression
  tags:
    - type:page-model
    - topic:quantization
    - calendar:advent-2026
    - day:24
    - language:fr
    - status:in-progress
~~~

### 2.1 Règles de maintenance

- `model.status: in-progress` décrit le document de modélisation ; les pages FR/EN restent `status: planned` et le manifeste `page_status: create` jusqu'aux décisions et validations distinctes.
- Conserver les cinq valeurs, codes, reconstructions et métriques exacts en FR/EN.
- Garder explicites la plage étroite \([-7,7]\), le zéro-point nul, l'arrondi puis clipping et la déquantification.
- Le stockage int8 du code de démonstration n'est pas un packing INT4.
- Distinguer erreur de reconstruction, qualité du modèle et performance runtime.
- Distinguer weight-only, W8A8, W4A16, PTQ, QAT, GPTQ, AWQ et SmoothQuant.
- Ne pas inventer de destination Practice absente du manifeste.
- Aucun concept ni lien du registre n'est créé par ce modèle.
- Les contrôles CI ne valent ni inspection du rendu publié ni approbation éditoriale du propriétaire.
- Toute modification substantielle relève de #1689 ; la cohérence de la collection relève de #1513.
