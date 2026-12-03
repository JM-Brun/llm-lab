# Formative sequence: text to representations

> **Status: integrated into the bilingual exercise hub and publicly rendered.** FR/EN desktop/mobile rendering and interaction checks passed under #329/#710/#715. The project owner reviews content progressively during normal editorial reading; no separate independent reviewer or learner pilot is planned. Manual screen-reader, real-touch and remaining semantic checks stay with [#329](https://github.com/JM-Brun/llm-lab/issues/329). The activities are formative practice, not a validated instructional intervention. This document operationalizes issue [#220](https://github.com/JM-Brun/llm-lab/issues/220), reuses canonical lesson content and does not create a new concept chapter. The three bundles are published in the existing exercise hub; the canonical prerequisite-page browser review [#320](https://github.com/JM-Brun/llm-lab/issues/320) and foundational source/content work [#82](https://github.com/JM-Brun/llm-lab/issues/82) are closed.

## Design contract

- Three stable activity IDs (TR-A, TR-B, TR-C) are shared by French and English; the original TR-01–TR-06 IDs remain as traceable draft subparts.
- Every prompt targets an observable operation: reconstruct, calculate, trace, predict, or diagnose.
- Solutions distinguish what follows mathematically from what depends on an architecture or tokenizer.
- The numerical embedding values are synthetic and reused from the canonical [embedding-space lesson](../site/en/embedding-space.qmd); they are not model parameters.
- No score is interpreted as evidence of retention or mastery. No learner pilot or delayed transfer assessment is planned in this deliverable.

## Sequence map

| ID | Activity bundle | Observable outcome | Prerequisite | Canonical pages | G milestone |
|---|---|---|---|---|---|
| TR-A | Reconstruct the representation pipeline (TR-01) | Order the stages and distinguish token strings, IDs, initial vectors and contextualized states | First pass through text/token lessons | text-data; embedding-space | G1–G3 |
| TR-B | Calculate lookup and trace tensor shapes (TR-02 → TR-05 → TR-03) | Calculate a lookup, complete a scaffolded trace, then generalize to batch/sequence/feature axes | TR-A; matrix and index notation | embedding-space; tensors (optional reference) | G3 |
| TR-C | Diagnose identity, position and context (TR-04 → TR-06) | Classify claims and predict which representations can change under controlled changes | TR-A and TR-B; contextualization/position overview | contextualized-representations; positional-encoding | G3 |

**Suggested teaching order:** TR-A → TR-B (lookup calculation → scaffolded shape completion → batch/axis generalization) → TR-C (claim diagnosis → controlled prediction). The original TR-01–TR-06 IDs remain traceability labels for the detailed prompts and answer keys; they are not six separate substantial activities.
---

## TR-A — Reconstruct the representation pipeline

*Detailed draft section: TR-01.*

**Outcome:** reconstruct the path from a text string to context-dependent hidden states and identify the object produced at each stage.

### English prompt

Place these items in causal order, then write one sentence describing what each arrow does:

- token IDs
- contextualized hidden states
- source text
- token strings/fragments
- initial token embeddings

Do not insert a universal “position vector added at lookup” step. State where position handling belongs at this level of abstraction.

**Progressive hints**

1. Ask which component defines the token vocabulary.
2. An ID is used to retrieve a row; it is not itself a vector.
3. Contextualization happens after the initial lookup.

**Worked solution**

Source text → tokenizer output (tokens/fragments) → integer token IDs → embedding-table lookup → initial token embeddings → architecture-dependent position handling and network processing → contextualized hidden states.

The tokenizer maps text to discrete vocabulary entries. The IDs index the embedding table. The lookup selects vectors but does not mix information across sequence positions. Subsequent model computation produces context-dependent states. Position handling is architecture-dependent: learned absolute position embeddings may be added to token embeddings, while RoPE acts on query/key vectors inside attention.

**Misconception feedback**

- “The tokenizer produces embeddings”: it produces token units and IDs; the model's embedding table supplies vectors.
- “The ID is a coordinate”: it is a discrete vocabulary index. Arithmetic distance between IDs has no general semantic interpretation.
- “Every model adds a position vector immediately after lookup”: false; positional mechanisms differ.

**Assessment criterion:** all stages are ordered correctly; the learner distinguishes token, ID, initial vector and contextualized state; positional handling is not presented as universal.

### Consigne française

Remettez les éléments dans l'ordre causal, puis décrivez en une phrase ce que réalise chaque flèche :

- IDs des tokens
- états cachés contextualisés
- texte source
- fragments ou chaînes de tokens
- embeddings initiaux des tokens

N'insérez pas une étape universelle « vecteur de position ajouté au lookup ». Indiquez où se situe le traitement positionnel à ce niveau d'abstraction.

**Indices progressifs**

1. Quel composant définit le vocabulaire des tokens ?
2. Un ID sert à sélectionner une ligne ; ce n'est pas un vecteur.
3. La contextualisation intervient après le lookup initial.

**Solution détaillée**

Texte source → sortie du tokenizer (tokens/fragments) → IDs entiers → lookup dans la table d'embeddings → embeddings initiaux → traitement positionnel et calcul du réseau, dépendants de l'architecture → états cachés contextualisés.

Le tokenizer transforme le texte en unités discrètes du vocabulaire. Les IDs indexent la table d'embeddings. Le lookup sélectionne des vecteurs, sans mélanger les informations entre positions de la séquence. Les calculs ultérieurs du modèle produisent des états dépendant du contexte. Le traitement positionnel dépend de l'architecture : des embeddings positionnels absolus appris peuvent être ajoutés aux embeddings des tokens, tandis que RoPE agit sur les vecteurs requête/clé dans l'attention.

**Retour sur les erreurs fréquentes**

- « Le tokenizer produit les embeddings » : il produit des unités de tokens et des IDs ; la table du modèle fournit les vecteurs.
- « L'ID est une coordonnée » : c'est un indice discret dans le vocabulaire. La distance arithmétique entre IDs n'a pas d'interprétation sémantique générale.
- « Tous les modèles ajoutent un vecteur de position juste après le lookup » : non, les mécanismes positionnels diffèrent.

**Critère d'évaluation :** ordre correct ; distinction entre token, ID, vecteur initial et état contextualisé ; absence de généralisation abusive sur le traitement positionnel.

---

## TR-B — Calculate lookup and trace tensor shapes

### Stage 1 — Perform an embedding lookup

*Detailed draft section: TR-02.*

**Outcome:** calculate a lookup result from a matrix and explain its dimensions.

Use the synthetic matrix already introduced in the [canonical lesson](../site/en/embedding-space.qmd):

\[
E = \begin{bmatrix}
0.1 & 0.0 \\
0.0 & 0.2 \\
0.8 & -0.1 \\
-0.2 & 0.5 \\
0.3 & 0.7
\end{bmatrix}
\in \mathbb{R}^{5\times 2}.
\]

#### English prompt

For token IDs \([2,0,3]\):

1. Which rows are selected, in order?
2. Write the resulting matrix \(X\).
3. Give its shape.
4. Would changing ID 3 to ID 4 mean “moving one unit” in embedding space? Explain.

**Progressive hints**

1. IDs are zero-based row indices in this example.
2. Copy the selected rows without adding or averaging them.
3. The sequence length is the number of selected IDs; the embedding dimension is the number of columns.

**Worked solution**

The selected rows are \(E_2\), \(E_0\), and \(E_3\), so

\[
X = \begin{bmatrix}
0.8 & -0.1 \\
0.1 & 0.0 \\
-0.2 & 0.5
\end{bmatrix}
\in \mathbb{R}^{3\times 2}.
\]

The shape is \((L,d)=(3,2)\): three token positions and two features per token. Replacing ID 3 by ID 4 selects a different row; the integer difference is not a distance or displacement in the learned vector space.

**Misconception feedback**

- Selecting columns instead of rows confuses embedding dimension with vocabulary index.
- Averaging selected rows changes the operation: lookup returns one row per ID.
- “ID 4 is one unit from ID 3” confuses discrete labels with geometric coordinates.

**Assessment criterion:** exact matrix, shape and explanation of why ID arithmetic is not embedding geometry.

#### Consigne française

Pour les IDs \([2,0,3]\) :

1. Quelles lignes sont sélectionnées, dans quel ordre ?
2. Écrivez la matrice résultante \(X\).
3. Donnez sa forme.
4. Remplacer l'ID 3 par l'ID 4 revient-il à « avancer d'une unité » dans l'espace des embeddings ? Expliquez.

**Indices progressifs**

1. Dans cet exemple, les IDs sont des indices de lignes commençant à zéro.
2. Recopiez les lignes sélectionnées, sans les additionner ni en faire la moyenne.
3. La longueur de séquence est le nombre d'IDs ; la dimension d'embedding est le nombre de colonnes.

**Solution détaillée**

Les lignes sélectionnées sont \(E_2\), \(E_0\) et \(E_3\), donc

\[
X = \begin{bmatrix}
0.8 & -0.1 \\
0.1 & 0.0 \\
-0.2 & 0.5
\end{bmatrix}
\in \mathbb{R}^{3\times 2}.
\]

La forme est \((L,d)=(3,2)\) : trois positions de tokens et deux caractéristiques par token. Remplacer l'ID 3 par l'ID 4 sélectionne une autre ligne ; la différence entre les entiers n'est ni une distance ni un déplacement dans l'espace vectoriel appris.

**Retour sur les erreurs fréquentes**

- Sélectionner des colonnes au lieu des lignes confond dimension d'embedding et indice de vocabulaire.
- Faire la moyenne des lignes change l'opération : un lookup renvoie une ligne par ID.
- « L'ID 4 est à une unité de l'ID 3 » confond étiquettes discrètes et coordonnées géométriques.

**Critère d'évaluation :** matrice, forme et explication exactes sur l'absence de sens géométrique de l'arithmétique des IDs.

### Stage 2 — Complete a partially worked shape trace

*Detailed draft section: TR-05.*

**Outcome:** complete a scaffolded representation trace without confusing the vocabulary axis, sequence axis and feature axis.

#### English prompt

A batch contains two sequences, each represented by three token IDs. The embedding table has vocabulary size \(V=5\) and embedding dimension \(d=2\).

Complete the missing entries:

| Object | Shape | Meaning |
|---|---:|---|
| Embedding table \(E\) | \((5,2)\) | vocabulary entries × features |
| Token IDs | \((2,3)\) | batch × sequence |
| Lookup result | ? | batch × sequence × features |
| One sequence after lookup | ? | sequence × features |

Then explain why the vocabulary size \(V\) does not appear as an axis in the lookup result.

**Progressive hints**

1. Each of the six IDs selects one row of \(E\).
2. The selected row has length \(d=2\).
3. The lookup output contains one vector for each batch-position pair, not the entire vocabulary table.

**Worked solution**

The lookup result has shape \((2,3,2)\); one sequence has shape \((3,2)\). The vocabulary axis indexes the source table. After row selection, the output axes describe the batch, sequence positions and features. The vocabulary dimension is therefore not retained as an output axis.

**Notation note:** this activity uses \(d\) for the embedding width. The tensor reference uses \(D\) for the model feature width and \(d_h\) for a per-head width. Here, \(d\) and \(D\) denote the same feature-axis role; they are local notation choices, not universally interchangeable symbols.

**Misconception feedback**

- \((2,3,5,2)\) would incorrectly retain the whole vocabulary table as an extra output axis.
- \((2,3,5)\) confuses vocabulary size with embedding width.
- \((2,2,3)\) swaps the sequence and feature axes.

**Assessment criterion:** both shapes are correct and the learner explains why lookup removes the vocabulary axis from the selected output.

#### Consigne française

Un batch contient deux séquences de trois IDs chacune. La table d'embeddings possède un vocabulaire de taille \(V=5\) et une dimension d'embedding \(d=2\).

Complétez les formes manquantes :

| Objet | Forme | Signification |
|---|---:|---|
| Table d'embeddings \(E\) | \((5,2)\) | entrées du vocabulaire × caractéristiques |
| IDs des tokens | \((2,3)\) | batch × séquence |
| Résultat du lookup | ? | batch × séquence × caractéristiques |
| Une séquence après lookup | ? | séquence × caractéristiques |

Expliquez ensuite pourquoi la taille du vocabulaire \(V\) ne figure pas parmi les axes du résultat du lookup.

**Indices progressifs**

1. Chacun des six IDs sélectionne une ligne de \(E\).
2. La ligne sélectionnée possède une longueur \(d=2\).
3. Le résultat contient un vecteur par couple batch-position, et non toute la table du vocabulaire.

**Solution détaillée**

Le résultat du lookup a pour forme \((2,3,2)\) ; une séquence a pour forme \((3,2)\). L'axe du vocabulaire indexe la table source. Après sélection des lignes, les axes du résultat décrivent le batch, les positions de séquence et les caractéristiques. La dimension du vocabulaire n'est donc pas conservée comme axe de sortie.

**Note de notation :** cet exercice utilise \(d\) pour la largeur d'embedding. La référence sur les tenseurs utilise \(D\) pour la largeur des caractéristiques du modèle et \(d_h\) pour la largeur par tête. Ici, \(d\) et \(D\) désignent le même rôle d'axe de caractéristiques ; ce sont des conventions locales, pas des symboles universellement interchangeables.

**Retour sur les erreurs fréquentes**

- \((2,3,5,2)\) conserverait à tort toute la table du vocabulaire comme axe supplémentaire.
- \((2,3,5)\) confond la taille du vocabulaire et la largeur des embeddings.
- \((2,2,3)\) échange les axes séquence et caractéristiques.

**Critère d'évaluation :** les deux formes sont correctes et l'explication montre pourquoi le lookup élimine l'axe du vocabulaire du résultat sélectionné.

### Stage 3 — Trace batch shapes and axes

*Detailed draft section: TR-03.*

**Outcome:** infer common tensor shapes and identify which axes lookup preserves.

#### English prompt

A batch contains \(B=2\) sequences, each with \(L=3\) token IDs. The embedding dimension is \(d=2\).

1. Give the shape of the ID tensor.
2. Give the shape after embedding lookup.
3. Does lookup combine information between the three positions?
4. If a later width-preserving Transformer block returns hidden states, what is their common shape?

**Progressive hints**

1. Count examples, then positions.
2. Each ID is replaced by a vector of length \(d\).
3. Lookup is an indexed selection, not a contextual mixing operation.

**Worked solution**

\[
\text{IDs}: (B,L)=(2,3), \qquad
\text{embeddings}: (B,L,d)=(2,3,2).
\]

Lookup preserves batch and sequence-position axes and adds the feature axis. It does not mix information across positions. A width-preserving block commonly returns hidden states of shape \((2,3,2)\), although exact conventions depend on the architecture and implementation.

**Misconception feedback**

- \((2,2,3)\) swaps the position and feature axes.
- \((2,3)\) omits the vector dimension after lookup.
- Claiming that lookup contextualizes tokens assigns the Transformer's later computation to the embedding table.

**Assessment criterion:** correct shapes, axes named by meaning, and explicit separation of lookup from contextualization.

#### Consigne française

Un batch contient \(B=2\) séquences, chacune composée de \(L=3\) IDs. La dimension d'embedding vaut \(d=2\).

1. Quelle est la forme du tenseur d'IDs ?
2. Quelle est sa forme après le lookup ?
3. Le lookup combine-t-il les informations entre les trois positions ?
4. Si un bloc Transformer ultérieur conserve la largeur, quelle est la forme usuelle de ses états cachés ?

**Indices progressifs**

1. Comptez d'abord les exemples, puis les positions.
2. Chaque ID est remplacé par un vecteur de longueur \(d\).
3. Le lookup est une sélection indexée, pas une opération de mélange contextuel.

**Solution détaillée**

\[
\text{IDs}: (B,L)=(2,3), \qquad
\text{embeddings}: (B,L,d)=(2,3,2).
\]

Le lookup conserve les axes batch et position, et ajoute l'axe des caractéristiques. Il ne mélange pas les informations entre positions. Un bloc Transformer qui conserve la largeur renvoie couramment des états cachés de forme \((2,3,2)\), mais les conventions exactes dépendent de l'architecture et de l'implémentation.

**Retour sur les erreurs fréquentes**

- \((2,2,3)\) échange les axes position et caractéristiques.
- \((2,3)\) omet la dimension vectorielle après le lookup.
- Dire que le lookup contextualise les tokens attribue à la table d'embeddings un calcul réalisé plus tard par le Transformer.

**Critère d'évaluation :** formes correctes, axes nommés selon leur rôle et distinction explicite entre lookup et contextualisation.

---

## TR-C — Diagnose identity, position and context

### Stage 1 — Diagnose identity, position and context

*Detailed draft section: TR-04.*

**Outcome:** evaluate claims against the pipeline and architectural qualifications.

#### English prompt

For a fixed tokenizer and fixed embedding matrix, classify each statement as **valid**, **invalid**, or **architecture-dependent**, and justify your choice. No specific model configuration is supplied: when a statement refers to “this model”, decide whether the information given is sufficient to determine its behavior.

A. The same token ID selects the same initial embedding row on every occurrence.

B. Two token IDs with consecutive integer values must have similar embeddings.

C. The same token ID must have the same contextualized hidden state in every sentence.

D. This model adds a learned absolute position vector to each token embedding before its first Transformer block.

E. RoPE is applied to query/key representations inside attention, rather than being a vector universally added by the embedding lookup.

**Progressive hints**

1. Hold the tokenizer and matrix fixed.
2. Separate the lookup result from later network states.
3. Distinguish a common architecture family from a universal rule.

**Worked solution**

- **A — Valid**, under the stated fixed-matrix condition: lookup selects the same row.
- **B — Invalid:** row indices are labels, not coordinates.
- **C — Invalid:** context and position can change later hidden states even when the initial lookup is identical.
- **D — Architecture-dependent / not decidable from the information given:** learned absolute position embeddings are one possible design, but the exercise does not specify which positional mechanism this model uses. Do not turn a possible design into a universal claim.
- **E — Valid as a description of RoPE:** it acts on query/key vectors within attention; other positional mechanisms exist.

**Misconception feedback**

The decisive distinction is between a property of the tokenizer, a property of a fixed lookup table, and a property of the complete network computation. Do not infer the last from the first two.

**Assessment criterion:** classifications and justifications distinguish fixed lookup invariants from context-dependent outputs and architecture-specific mechanisms.

#### Consigne française

Pour un tokenizer et une matrice d'embeddings fixés, classez chaque affirmation comme **valide**, **invalide** ou **dépendante de l'architecture**, puis justifiez votre choix. Aucune configuration de modèle particulière n'est fournie : lorsqu'une affirmation parle de « ce modèle », déterminez si les informations données suffisent pour établir son comportement.

A. Le même ID sélectionne la même ligne d'embedding initial à chaque occurrence.

B. Deux IDs consécutifs doivent avoir des embeddings similaires.

C. Un même ID doit produire le même état caché contextualisé dans toutes les phrases.

D. Ce modèle ajoute un vecteur positionnel absolu appris à chaque embedding de token avant son premier bloc Transformer.

E. RoPE s'applique aux représentations requête/clé dans l'attention ; ce n'est pas un vecteur ajouté universellement par le lookup.

**Indices progressifs**

1. Considérez le tokenizer et la matrice comme fixes.
2. Séparez le résultat du lookup des états produits ensuite par le réseau.
3. Distinguez une famille d'architectures courante d'une règle universelle.

**Solution détaillée**

- **A — Valide**, sous l'hypothèse d'une matrice fixe : le lookup sélectionne la même ligne.
- **B — Invalide :** les indices de lignes sont des étiquettes, pas des coordonnées.
- **C — Invalide :** le contexte et la position peuvent modifier les états cachés ultérieurs même si le lookup initial est identique.
- **D — Dépendante de l'architecture / indéterminable avec les informations fournies :** les embeddings positionnels absolus appris constituent une possibilité, mais l'exercice ne précise pas le mécanisme positionnel utilisé par ce modèle. Il ne faut pas transformer une conception possible en règle universelle.
- **E — Valide pour décrire RoPE :** le mécanisme agit sur les vecteurs requête/clé dans l'attention ; d'autres mécanismes positionnels existent.

**Retour sur les erreurs fréquentes**

La distinction décisive sépare une propriété du tokenizer, une propriété d'une table de lookup fixée et une propriété du calcul complet du réseau. Il ne faut pas déduire la troisième des deux premières.

**Critère d'évaluation :** les classements et justifications distinguent les invariants du lookup fixe, les sorties dépendantes du contexte et les mécanismes propres à certaines architectures.

### Stage 2 — Predict what changes, and what stays invariant

*Detailed draft section: TR-06.*

**Outcome:** predict which representation changes when token identity, position or surrounding context changes, while holding the tokenizer and parameters fixed.

#### English prompt

Assume a deterministic tokenizer and a fixed model checkpoint. Consider the same token ID \(t\) in these situations:

1. It occurs twice in the same input sequence.
2. It occurs at the **same sequence position** in two different input sequences with different preceding (visible) context. For a decoder-only causal model, tokens to the right are masked and cannot affect this position.
3. It is replaced by a different ID \(u\), while all other positions remain unchanged.

For each situation, predict whether the following can change:

- the initial embedding selected by lookup;
- the position-dependent operation or representation (whether position information is added to the token stream before the first block or applied inside attention);
- the contextualized hidden state.

State any architectural qualification needed. Do not assume that a change at one position leaves all later states unchanged.

**Progressive hints**

1. A fixed embedding table maps an ID to a fixed row.
2. Some architectures add position information to the token stream before the first block; RoPE instead transforms query/key vectors inside attention. Do not assume every model has a distinct position-aware input embedding.
3. Contextualized states depend on the network computation and surrounding input.

**Worked solution**

1. The same ID selects the same initial embedding row. If the architecture adds learned absolute position embeddings before the first block, the resulting input representation can differ by position. With a mechanism such as RoPE, the token embedding itself is not changed by a position vector; positional effects enter later inside attention. Contextualized states may differ because position and surrounding context matter.
2. The initial lookup row remains the same for the same ID and fixed table. Because the token is held at the same position, the positional index is fixed. With learned absolute embeddings, the same position vector is added, so this token's input representation at the first block is identical. With RoPE, the same position-indexed rotation is applied; in the first attention layer, the token's Q/K content is also identical because its pre-attention input is identical. The attention output can nevertheless differ because keys and values at preceding positions may differ. In later layers, the token's contextualized input and therefore its Q/K content can differ. This separates a fixed positional operation from context-dependent content. In a causal decoder, tokens to the right cannot affect this position.
3. A different ID generally selects a different row. If its position is unchanged, the positional operation itself need not change: an absolute scheme adds the same position vector, while RoPE applies the same position-dependent rotation to the newly computed query/key vectors. The resulting position-aware representations can nevertheless change because their content inputs changed. Contextualized states may change at that position and at other positions that depend on it.

These are qualitative predictions, not guarantees about the magnitude of a numerical change. Exact effects depend on architecture, masking, position mechanism and model parameters.

**Misconception feedback**

- “Same ID means same hidden state”: only the initial lookup row is invariant under a fixed table; later computation is context-sensitive.
- “Changing one ID affects only one output position”: contextual mixing can propagate the change to other positions, subject to the architecture and attention mask.
- “Different IDs must produce very different vectors”: distinct rows need not be far apart geometrically.

**Assessment criterion:** the learner separates lookup invariance from position- and context-dependent representations, and avoids unsupported claims about the magnitude or propagation of changes.

#### Consigne française

Supposez que le tokenizer soit déterministe et que le checkpoint du modèle soit fixe. Considérez le même ID \(t\) dans les situations suivantes :

1. Il apparaît deux fois dans la même séquence d'entrée.
2. Il apparaît à la **même position dans la séquence** dans deux séquences différentes, avec un contexte précédent (visible) différent. Dans un modèle décodeur causal, les tokens situés à droite sont masqués et ne peuvent pas influer sur cette position.
3. Il est remplacé par un autre ID \(u\), tous les autres emplacements restant inchangés.

Pour chaque situation, prévoyez si les éléments suivants peuvent changer :

- l'embedding initial sélectionné par lookup ;
- l'effet du mécanisme positionnel (appliqué au flux de tokens avant le premier bloc ou à l'intérieur de l'attention) ;
- l'état caché contextualisé.

Précisez les réserves liées à l'architecture. Ne supposez pas qu'un changement à une position laisse nécessairement inchangés tous les états ultérieurs.

**Indices progressifs**

1. Une table d'embeddings fixe associe un ID à une ligne fixe.
2. Certaines architectures ajoutent l'information positionnelle au flux de tokens avant le premier bloc ; RoPE transforme plutôt les vecteurs requête/clé à l'intérieur de l'attention. Ne supposez pas que chaque modèle possède un embedding d'entrée distinct tenant compte de la position.
3. Les états contextualisés dépendent du calcul du réseau et du contexte de la séquence.

**Solution détaillée**

1. Le même ID sélectionne la même ligne d'embedding initial. Si l'architecture ajoute des embeddings positionnels absolus appris avant le premier bloc, la représentation d'entrée qui en résulte peut différer selon la position. Avec un mécanisme comme RoPE, l'embedding du token n'est pas modifié par un vecteur positionnel ; les effets de position interviennent plus tard, dans l'attention. Les états contextualisés peuvent différer en raison de la position et du contexte.
2. La ligne initiale sélectionnée reste la même pour un ID donné et une table fixe. Comme le token reste à la même position, l'indice positionnel est fixe. Avec des embeddings absolus appris, le même vecteur de position est ajouté : la représentation d'entrée de ce token au premier bloc est donc identique. Avec RoPE, la même rotation indexée par la position est appliquée ; dans la première couche d'attention, le contenu de Q/K pour ce token est également identique puisque son entrée avant attention est identique. La sortie de l'attention peut néanmoins différer, car les clés et valeurs des positions précédentes peuvent changer. Dans les couches suivantes, l'entrée contextualisée du token, et donc le contenu de Q/K, peut différer. Cette distinction sépare une opération positionnelle fixe d'un contenu dépendant du contexte. Dans un décodeur causal, les tokens situés à droite ne peuvent pas influer sur cette position.
3. Un ID différent sélectionne généralement une autre ligne. Si sa position reste inchangée, l'opération positionnelle elle-même n'a pas besoin de changer : un mécanisme absolu ajoute le même vecteur de position, tandis que RoPE applique la même rotation dépendant de la position aux nouveaux vecteurs requête/clé calculés. Les représentations résultantes tenant compte de la position peuvent néanmoins changer puisque leur contenu d'entrée a changé. Les états contextualisés peuvent changer à cette position ainsi qu'à d'autres positions qui en dépendent.

Il s'agit de prédictions qualitatives, pas de garanties sur l'amplitude d'un changement numérique. Les effets exacts dépendent de l'architecture, du masque, du mécanisme positionnel et des paramètres du modèle.

**Retour sur les erreurs fréquentes**

- « Même ID signifie même état caché » : seule la ligne du lookup initial est invariante pour une table fixe ; les calculs ultérieurs dépendent du contexte.
- « Changer un ID ne modifie que la sortie à cette position » : le mélange contextuel peut propager le changement à d'autres positions, selon l'architecture et le masque d'attention.
- « Des IDs différents doivent produire des vecteurs très éloignés » : des lignes distinctes ne sont pas nécessairement éloignées géométriquement.

**Critère d'évaluation :** l'apprenant distingue l'invariance du lookup des représentations dépendantes de la position et du contexte, sans avancer d'affirmation non justifiée sur l'amplitude ou la propagation des changements.

---

## Review and release checklist

- [x] Verify every statement against the current canonical FR/EN pages.
- [x] Recompute the TR-02 matrix selection and TR-03 shapes independently from the stated IDs and matrix.
- [x] Check mathematical notation and FR/EN content parity. The internal design document is not itself a learner-facing Quarto page.
- [x] Review the three bundles as one progression; do not turn every internal draft subpart into a separate compulsory activity.
- [x] Check that feedback diagnoses the reasoning error, not merely the wrong answer.
- [x] The integrated exercise hub received FR/EN desktop/mobile rendered review under [#329](https://github.com/JM-Brun/llm-lab/issues/329) and PRs #710/#715, including the ten stable IDs recorded by the browser report, MathJax, collapsed disclosures and keyboard activation. This verifies rendering and interaction, not screen-reader support, real touch-device behavior or learning outcomes.
- [x] Integration decision completed: the three bundles are published in the existing bilingual exercise hub; no separate practice destination or duplicate concept pages were created.
- [x] No learner pilot or delayed transfer assessment is included or planned; do not infer retention or mastery from formative exercise performance.

## Source-level review record — 2026-11-03

- Recomputed the TR-02 lookup: IDs [2,0,3] select rows E₂, E₀, E₃ and yield the stated (3,2) matrix.
- Verified TR-05 and TR-03 shapes: (2,3) IDs → (2,3,2) lookup result; one sequence → (3,2). The vocabulary axis indexes the source table and is not retained in the selected output.
- Checked TR-04 classifications and TR-06 controlled predictions against the fixed-lookup/contextualization distinction, architecture-dependent position handling, and causal masking.
- Compared all six English/French prompt sections: numbered prompts, scaffold stages, claims, hints and feedback have matching structural counts; the substantive conclusions and worked values match.
- The d/D notation bridge is explicit. Here d in the toy exercise denotes the feature-width role represented by D in the tensor reference; d_h remains the per-head width.
- This is a source-level technical review, not a second human expert review or learner evaluation. The project owner performs any editorial approval progressively; it is not inferred from this review, PR merges or CI.
- Browser review after learner-facing integration is tracked in [#329](https://github.com/JM-Brun/llm-lab/issues/329); the canonical prerequisite-page review [#320](https://github.com/JM-Brun/llm-lab/issues/320) is closed.

## Ownership and evidence

- Exercise design and answer keys: [#220](https://github.com/JM-Brun/llm-lab/issues/220).
- Foundational source/content: [#82](https://github.com/JM-Brun/llm-lab/issues/82) (closed); canonical-page browser review: [#320](https://github.com/JM-Brun/llm-lab/issues/320); exercise-page browser review after integration: [#329](https://github.com/JM-Brun/llm-lab/issues/329).
- Milestone mapping: [#87](https://github.com/JM-Brun/llm-lab/issues/87).
- Reader-facing architecture: [#130](https://github.com/JM-Brun/llm-lab/issues/130).

The source-level review above does not constitute a second human expert review or learner evidence. The owner-led editorial review is progressive and no separate reviewer or learner pilot is planned. The automated/rendered checks are complete; the manual accessibility remainder stays in [#329](https://github.com/JM-Brun/llm-lab/issues/329).


## Learner-facing integration record — 2026-11-08

- The three bundles are published in the bilingual exercise hub: [French](../site/fr/exercises.qmd) and [English](../site/en/exercises.qmd), "Text data" collection, under the stable IDs TR-A, TR-B and TR-C.
- Publication decision: a separate practice destination (the exercise hub), not embedding into lesson pages. Lesson self-checks are unchanged.
- Formatting follows the hub pattern (collapsed progressive hints and worked solutions). Prompts, hints, worked values, misconception feedback and architectural qualifications are carried over unchanged from this document.
- FR/EN desktop/mobile rendering and interaction checks are complete under [#329](https://github.com/JM-Brun/llm-lab/issues/329) (PRs #710/#715). Manual screen-reader, real-touch and remaining semantic checks remain with #329. The canonical prerequisite-page review [#320](https://github.com/JM-Brun/llm-lab/issues/320) is closed; no learner pilot or delayed transfer assessment is planned.
- This record claims no learner-outcome evidence or independent second review. Owner approval is not inferred; manual accessibility checks remain separately tracked in #329.
