> **Status — 2026-12-03: historical protocol, not scheduled.** The project owner has decided not to run an external learner pilot, novice-review campaign or learner-data collection. This document preserves the earlier protocol for context only; it is not an active task or release gate and no learner-outcome evidence is claimed.

# Historical learner-validation pilot protocol: text to Q/K/V attention

**Status:** archived / not planned (2026-12-02). This protocol is retained as historical design material only. The project owner has chosen progressive editorial reading during normal project work; no independent participant recruitment, novice-reader campaign or external review is planned. Do not treat this protocol as an active task, release gate or evidence of learner outcomes.

## Setup (about 15–20 minutes)

Invite a volunteer who knows basic Python but has not studied these lessons. Let them choose French or English. Ask them to think aloud, use the published site without coaching, and avoid exposing personal or proprietary text. Record language, browser, viewport, page, question, navigation obstacles, answer and elapsed time only with their consent. Notes should not include identifying details by default.

## Tasks

1. Ask them to start at the home page and find the path from text to attention. Note where they go and whether they can recover from a wrong turn.
2. **Baseline (before reading):** ask two questions and record the answer and confidence without correcting them: (a) “If the same token ID occurs twice, must its initial embedding lookup be identical? Must its final contextual representation also be identical?” (FR: « Si un même ID de token apparaît deux fois, la recherche initiale dans la table d'embeddings doit-elle renvoyer le même vecteur ? La représentation contextualisée finale doit-elle aussi être identique ? ») (b) “In attention, what determines how much each position contributes to another position's output, and what carries the content being combined?” (FR: « Dans l'attention, qu'est-ce qui détermine la contribution de chaque position à la sortie d'une autre position, et quel objet porte le contenu combiné ? »). These are baseline probes for the token/representation distinction and Q/K/V role discrimination.
3. Ask them to use the text-data, embedding-space, Q/K/V and scaled-attention pages, including any code example they choose. Observe whether “run locally” and the prerequisites are clear.
4. **Matched post-reading probes:** before introducing a new counterfactual, ask two short questions that assess the same dimensions as the baseline, using equivalent rather than necessarily identical wording: (a) “What is looked up from a token ID, and what additional information can make two occurrences of the same ID have different contextualized representations?” (FR: « Que récupère-t-on à partir d'un ID de token, et quelles informations supplémentaires peuvent faire que deux occurrences du même ID aient des représentations contextualisées différentes ? ») (b) “Which objects determine attention weights, and which object supplies the vectors combined to form the output?” (FR: « Quels objets déterminent les poids d'attention, et quel objet fournit les vecteurs combinés pour former la sortie ? »). Score these with the same token/representation and Q/K/V-role rubric used for the baseline; record confidence again. Do not reveal the facilitator key before both answers are committed.

5. **Q/K/V post-reading counterfactual probe:** ask, “If V changes while Q, K and the mask stay fixed, which quantities must remain unchanged? What may happen to the output?” (FR: « Si V change alors que Q, K et le masque restent fixes, quelles quantités doivent rester inchangées ? Que peut-il arriver à la sortie ? ») Ask for an explanation, not only a label. This is an application/transfer probe, not a matched baseline comparison.
6. **Causal-mask transfer probe:** ask, “Two sequences share the same first three token IDs but differ at position four. In a causal decoder with identical parameters, can the logits at position two change because of position four? What assumption matters?” (FR: « Deux séquences ont les trois premiers ID de tokens identiques, mais diffèrent à la quatrième position. Dans un décodeur causal aux paramètres identiques, le token futur à la position quatre peut-il modifier les logits à la position deux ? Quelle hypothèse est déterminante ? ») Ask for reasoning, not only yes/no. This is a separate transfer probe, not a matched pre/post item.
7. Ask what they would change on the route, and whether any diagram, mathematical notation, disclosure or navigation control was unclear.

If time permits, use the optional geometry probe: “Let q=(1,0), k₁=(0.1,0), and k₂=(10,10). Which key has the larger dot product with q? Which has the larger cosine similarity?” (FR: « Soient q=(1,0), k₁=(0.1,0) et k₂=(10,10). Quelle clé donne le plus grand produit scalaire avec q ? Laquelle donne la plus grande similarité cosinus ? ») This is a diagnostic for the distinction between dot product and cosine, not a required introductory learning objective.

## Causal position and observed target

Use this optional follow-up after the learner has reached Prediction and Scoring. Start on an existing review sheet and ask where they would practise the transition from states to an observed-token loss. Record the route they choose and whether they open a worked solution. To probe near transfer, close the site and use the variant below. Record any modeling hint or hint about arithmetic before interpreting the answer.

**EN:** A deterministic causal GPT with fixed parameters processes `[F, G, M, N]`, `[F, G, M, R]`, and `[F, G, S, N]`. For each comparison with the first sequence, at the position of `G`, which states or predictions must agree? What is the observed next-token target? If the model assigns 0.4 to `M` and 0.1 to `S` at that position in the first sequence, does the local loss change? Explain the difference between choosing a row and choosing a column.

**FR :** Un GPT causal déterministe, à paramètres fixes, traite `[F, G, M, N]`, `[F, G, M, R]` et `[F, G, S, N]`. Pour chaque comparaison à la première séquence, à la position de `G`, quels états ou prédictions doivent coïncider ? Quel est le prochain token observé qui sert de cible ? Si le modèle attribue 0,4 à `M` et 0,1 à `S` à cette position dans la première séquence, la perte locale change-t-elle ? Expliquez la différence entre choisir une ligne et choisir une colonne.

The accessible prefix is `[F, G]` in all three sequences. The position, hidden states, and output distribution for `G` agree. The fourth-position change leaves the target `M` and its one-hot loss `−ln(0.4)` the same. The third-position change selects column `S` from the same distribution and increases the local loss to `−ln(0.1)`. The learner should also be able to identify that the earlier attention softmax uses allowed key positions, while the final softmax uses vocabulary columns.

| Observation to record | Follow-up |
|---|---|
| The learner cannot reach the exercise from the sheet, then solves the variant after receiving the direct link. | Check the name, placement and language of the link. |
| The learner reaches the material but uses future tokens in the attention row or normalizes output over positions. | Inspect the first use of softmax and the causal-mask explanation. Try the existing two-axes exercise or a short prerequisite reminder before considering a change of lesson order. |
| The learner preserves the prediction row but chooses the wrong target, or chooses the right target and miscalculates the logarithm. | Record target alignment and arithmetic separately. Inspect the scoring sheet for the former, and the worked correction for the latter. |

Treat these as qualitative diagnostics. The task reports near transfer for one changed condition. It does not establish delayed retention, generalization to other architectures or a learning advantage over another course.

## Facilitator key

- **Token/embedding:** the same ID selects the same row of the *same* token-embedding table. Position embeddings and later contextual computations can differ; identical initial lookup does not imply identical final contextual states.
- **Q/K/V:** with Q, K and the mask fixed, the scores and attention weights remain unchanged if only V changes. The output is a weighted sum of V and may change; it need not change if the weighted changes cancel.
- **Causal transfer:** with a correctly implemented causal decoder and otherwise identical settings, a future token cannot change earlier-position logits. This is a causal-mask property; it does not hold for arbitrary bidirectional attention or changed parameters.
- **Geometry (optional):** dot products are q·k₁=0.1 and q·k₂=10, so the dot product ranks k₂ higher. Cosine similarities are 1 and 1/√2, so cosine ranks k₁ higher. The example demonstrates norm dependence; it does not imply that attention uses cosine similarity.

## Lightweight scoring rubric

Score each required conceptual probe independently. Use the token/representation and Q/K/V-role dimensions for the matched baseline/post-reading comparison. Score the V-only counterfactual and causal-mask transfer separately as post-reading application probes; do not combine scores into a claim of learning effectiveness.

| Dimension | 0 — Incorrect / absent | 1 — Partial | 2 — Correct with reasoning |
|---|---|---|---|
| Token ID vs representation | Treats ID as vector/semantic coordinate or says identical ID guarantees identical contextual state | Identifies lookup row but misses positional/contextual effects | Distinguishes discrete ID, initial lookup and contextualized state |
| Q/K/V roles | Confuses roles or says V determines attention weights | Identifies some roles but confuses scores, weights or output | States Q/K determine scores/weights and V supplies aggregated vectors |
| V-only counterfactual | Says Q/K scores or weights must change | Says weights stay fixed but output must always change | Says weights stay fixed; output may change but can remain equal through cancellation |
| Causal transfer | Allows future token to affect earlier logits without qualification | Gives correct answer but no assumptions | Explains causal mask and identical-parameter/settings assumption |

For the optional geometry probe, record the two rankings separately. Do not count it as a prerequisite for understanding the core Q/K/V lesson.

## Record and follow-up

For each observation, separate what was seen from interpretation. Capture page/viewport and a reproducible description, then link confirmed site defects to existing issues before creating new ones. Record the participant's language, browser, viewport, task answers and confidence only with consent; omit identifying details by default.

### Comparison rule

Compare baseline and matched post-reading responses **dimension by dimension** (token ID vs representation; Q/K/V role discrimination), using the same 0–2 rubric and recording confidence at both points. Keep the V-only counterfactual and causal-mask question as separate application/transfer observations; do not compare either directly with a baseline question or fold all responses into one total score. Record hints, revisits and navigation friction because they affect how an answer should be interpreted. A changed response from one participant is a descriptive observation, not an estimate of causal learning gain: recall, task order, confidence and facilitator effects remain plausible explanations.

A single participant can reveal confusing wording, navigation friction or a plausible misconception. It cannot establish general learning, causal learning gains or population-level effectiveness. Do not treat one volunteer's success as evidence of general learning, or a failed answer as proof that a particular page caused it.

The related exercise and browser-review work is tracked in [#220](https://github.com/JM-Brun/llm-lab/issues/220), [#310](https://github.com/JM-Brun/llm-lab/issues/310), [#320](https://github.com/JM-Brun/llm-lab/issues/320), and the pilot execution in [#447](https://github.com/JM-Brun/llm-lab/issues/447).

## Optional follow-up after generation, scoring and training

Use this prompt after the participant has read those lessons. Start at cross-entropy and ask the participant to continue to the loss and training lessons using the published navigation. At the end, ask where the guided route ends and how they would find the optional material about post-training. Record the links they choose and any hesitation before giving the transfer task.

Use a fresh toy vocabulary `(L, M, N)` with greedy decoding and an observed continuation `(N, L)`. Give the participant this table:

| Prefix / Préfixe | L | M | N |
|---|---:|---:|---:|
| `c` | 0.45 | 0.20 | 0.35 |
| `cL` | 0.10 | 0.25 | 0.65 |
| `cN` | 0.70 | 0.20 | 0.10 |

**EN:** Which row supplies the second prediction when you generate two tokens? Which row and which probability do you use when scoring the second observed token? If you train on this observed sequence, at which operation do the parameters change?

**FR :** Quelle ligne fournit la deuxième prédiction quand vous générez deux tokens ? Quelle ligne et quelle probabilité utilisez-vous pour scorer le deuxième token observé ? Si vous entraînez le modèle sur cette séquence, à quelle opération les paramètres changent-ils ?

**Facilitator key.** Generation selects `L`, then uses `cL` to select `N`. Scoring follows the observed `N` and reads the probability of `L` under `cN` (0.70). During training the optimizer changes the parameters after the forward pass, loss and gradient computation. Ask the participant to justify each prefix. Record this as a separate transfer observation with the navigation notes.


## Disposition

This protocol is not part of the current validation workflow. Technical rendering, browser, keyboard, accessibility and responsive checks remain attached to the relevant page issues and pull requests. Editorial reading and explicit page approval are owner-led and progressive, with approval recorded only in the explicit page-validation ledger.
