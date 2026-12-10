# Q/K/V visual comparison and bounded refinement — 2026-11-12

> **Lifecycle reconciliation — 2026-12-02:** this is the Q/K/V **visual and asset-evidence record**, distinct from [`qkv-pedagogical-audit.md`](qkv-pedagogical-audit.md), which owns the pedagogical/source synthesis. The rendered evidence below is tied to the 2026-11-12 PR-local browser run and the project-owned SVGs; it is not a current deployed-site check. The report itself records the remaining limits: no manual screen-reader or touch-device session, no learner study, and no verified reuse permission for the external DEV figure (keep it link-only). Current manual ownership is split between [#1901](https://github.com/JM-Brun/llm-lab/issues/1901) (Q/K/V and computational-spine accessibility), [#416](https://github.com/JM-Brun/llm-lab/issues/416) (concept-graph touch interaction), [#1928](https://github.com/JM-Brun/llm-lab/issues/1928) (general menu/resource-map accessibility), and [#447](https://github.com/JM-Brun/llm-lab/issues/447) (learner pilot, gated by #1901). Do not merge this visual evidence with the pedagogical audit or treat automated Axe/keyboard checks as manual assistive-technology evidence.

## Decision

Use Nishanthan K's illustration as a design benchmark, not as a reusable asset. The original image is linked from the canonical EN/FR Q/K/V lessons. Its figure-specific licence/permission remains unverified; do not embed, trace, crop, recolor or recreate it.

The project-owned SVGs remain the canonical diagrams. A small, independently authored refinement is justified: make the projection operations and the scale/softmax step visible while preserving the existing two-path mental model (Q/K determine weights; V supplies content).

## Feature comparison

| Feature | Previous project SVG | Nishanthan K reference | Refined project SVG |
|---|---|---|---|
| Shared input X | Yes | Yes | Yes |
| Three parallel Q/K/V branches | Yes | Yes | Yes |
| Learned projection equations | Not shown | Shown | Shown in each branch |
| Sequence/tensor shapes | Omitted | Simplified shapes shown | X, Q/K and V sequence-level shapes labelled |
| QKᵀ compatibility | Yes | Yes | Yes |
| Scaling and softmax | Softmax named; scaling delegated | Both shown | Scaling by √d_k and softmax named |
| Attention weights | Yes | Yes | Yes |
| Weighted aggregation of V | Yes | Yes | Yes |
| Full derivation | Deliberately delegated | Compact equation | Still delegated to scaled dot-product attention |
| Batch/head axes and causal mask | Omitted | Omitted | Explicitly declared omitted |

## What changed

- Added Q = XW_Q, K = XW_K and V = XW_V inside the three existing projection-role cards.
- Added sequence-level shapes: X is T × d_model; Q and K are T × d_k; V is T × d_v.
- Made the scale-by-√d_k step explicit before softmax.
- Updated the footer to show A = softmax(QKᵀ / √d_k) and output = AV.
- Clarified that the figure is a sequence-level, single-head view; batch and head axes are omitted.
- Updated both bilingual figure alternatives to describe the complete pipeline and its omissions.

## Scope boundary

This remains an orientation diagram, not a replacement for the dedicated scaled dot-product attention lesson or the advanced Q/K/V deep dive. The detailed derivation, masking variants, multi-head transformations, batch/head shapes, numerical examples and implementation contracts remain in their canonical destinations. The visual does not imply that attention weights are semantic explanations or that one head necessarily resolves coreference.

The source illustration remains link-only. The project SVG changes are independently authored and do not copy its layout or artwork.

## Validation evidence — 2026-11-12

The refinement was merged in [PR #1030](https://github.com/JM-Brun/llm-lab/pull/1030) at merge commit `af2d7ecc43ed9a6fdc4a59c63169a67ec2102886`.

The post-fix Quarto/browser workflow completed successfully on the merged PR head (`1a8a0c1a803f71ae4bfbd1d4c8bd00bda5c74c79`):

- Quarto full-site render succeeded; local-link checks and the generated learning-map, knowledge-graph and history-timeline checks also succeeded.
- Chromium reviewed all four Q/K/V route cases: EN/FR × desktop (1440 px) / mobile (390 px), light theme.
- All four routes returned HTTP 200, loaded the expected localized SVG, and emitted the expected localized image alternative. No console errors or uncaught page errors were reported.
- No document-level horizontal overflow was detected at either viewport. The SVG rendered at 810 px on desktop and 313 px on mobile.
- The page's previous/next links resolve to the Transformer lesson and the scaled-dot-product-attention lesson in both languages.
- Desktop Axe checks (one per language) reported zero violations, 31 passes and one incomplete item. Axe was intentionally skipped on mobile because the audit runs once per page/language on desktop/light.
- The desktop keyboard probe completed its tab cycle in both languages: 35 focus targets, all 35 visibly focused; the learning-outcome disclosure toggled with Enter. No mobile keyboard probe was run.

The CI workflow also completed successfully: source catalogue/extraction validation, page metadata and learning graph, bilingual concept registry, resource checks, formatting, lint, type checking and the full test suite all passed.

**Browser artifact:** [site-browser-review artifact from workflow run 43252332474](https://github.com/JM-Brun/llm-lab/actions/runs/43252332474/artifacts/13959757114). It contains EN/FR desktop and mobile screenshots plus `report.json`.

## Remaining evidence and boundaries

- The automated browser review is a PR-local render of the merged source, not proof that the public deployed pages have updated. Verify the deployed EN/FR pages separately.
- The mobile viewport has no horizontal overflow, but the SVG is scaled to 313 px; its fine internal labels are naturally less legible at that size. The surrounding lesson text and mathematical equations remain the readable explanation. A dedicated mobile composition could be considered separately if learner testing shows it is needed.
- Axe reports one incomplete item per desktop page; inspect the relevant incomplete rule before treating automated accessibility review as exhaustive.
- No manual screen-reader session or touch-device test was performed. The browser audit confirms the image alternative in the rendered DOM, not its announcement by assistive technology.
- The external DEV image remains link-only: figure-specific reuse permission is still unverified.



## Mobile-specific composition — 2026-11-12

A dedicated narrow-screen SVG was added in both languages rather than shrinking the desktop overview further. The mobile composition uses a vertical sequence with larger labels: shared input, the three learned projections, Q/K score computation and normalization, attention weights, V aggregation, and output. The orange dashed V path remains separate from the Q/K weighting path until aggregation, preserving the central conceptual distinction.

The bilingual lesson pages now use a responsive `picture` element: viewports up to 600 CSS pixels receive the mobile SVG; wider viewports retain the existing desktop SVG. Both variants have localized accessible image alternatives. The external DEV illustration remains link-only; the mobile artwork is independently authored and does not reproduce its composition.

Validation required: Quarto full render and local-link checks; Chromium checks at 390 px and desktop widths in EN/FR; verify the correct SVG is selected at each breakpoint, no overflow/clipping, legible text, and accessible alternative text. Manual screen-reader review remains separate.


## Matrices explicites pour Q, K et V — 2026-11-12

Les quatre diagrammes bilingues (desktop et mobile) ajoutent une représentation matricielle schématique à chacune des branches Q, K et V. Chaque vignette montre trois lignes et quatre colonnes pour rendre la structure 2D immédiatement visible ; cette grille est illustrative et ne prétend pas fixer la largeur réelle des tenseurs. Les dimensions effectives restent indiquées séparément : Q et K ont la forme T × d_k, V a la forme T × d_v, et l'entrée X a la forme T × d_model. Le contraste Q/K (même largeur de clé pour le produit QKᵀ) versus V (largeur d_v, contenu agrégé) est conservé.

Point de rigueur : la petite grille ne représente pas la matrice de projection W_Q/W_K/W_V, mais le tenseur de sortie Q, K ou V. Les matrices de projection sont identifiées dans les équations XW_Q, XW_K et XW_V. Le détail de leurs dimensions et le passage aux tenseurs multi-têtes restent dans la leçon avancée.

## Dimensions of scores, weights and output — 2026-11-12

The matrix notation is extended beyond Q/K/V so the downstream shapes are visible too: QKᵀ has shape T × T; after scaling and softmax, the attention-weight matrix A also has shape T × T; the weighted product A·V produces O with shape T × d_v. The displayed multiplication is therefore dimensionally readable: (T × T) · (T × d_v) → (T × d_v). This is a single-sequence, single-head view; batch and head axes remain intentionally omitted.


## Matrix visual refinement — 2026-11-12

The Q/K/V matrix motifs now use a restrained three-colour gradient (teal for Q, blue for K, orange for V), softly rounded cells, a subtle framed panel, and explicit shape labels. This adopts the visual principle of a gradient-filled matrix while keeping the artwork independently authored rather than copying the reference illustration. English labels are localized ("Matrix"); French labels use "Matrice". The three-by-four cell pattern remains schematic, not a claim about the true feature width.


## Correction visuelle et validation des mises à jour d'assets — 2026-11-12

La revue du SVG a révélé deux défauts de placement que les contrôles XML ne pouvaient pas détecter : sur les versions desktop, le libellé de dimension était répété exactement au même emplacement au-dessus de chaque vignette ; sur les versions mobiles, le libellé inférieur touchait le bord du panneau matriciel. Les libellés redondants sont supprimés, en conservant une seule dimension lisible au-dessus de chaque matrice.

Le workflow Quarto incrémental a également été corrigé : lorsque le changement ne concerne que des assets statiques et qu'aucune page Quarto n'est sélectionnée, il copie les assets dans le site restauré sans invoquer le moteur de rendu Python. Cela évite l'appel à `.venv/bin/python` dans un scénario où l'environnement virtuel n'est volontairement pas installé. Les rendus de pages continuent d'utiliser le moteur isolé lorsque des cibles Quarto sont présentes.


## Scores, poids d’attention et sortie sous forme de matrices — 2026-11-12

Ajout d'une figure dédiée, en versions desktop/mobile et française/anglaise, pour rendre visibles les trois objets successifs :

- **Scores** \(S = QK^\top / \sqrt{d_k}\), de forme \(T \times T\) : compatibilités brutes, qui peuvent être négatives et ne sont pas des probabilités.
- **Poids** \(A = \operatorname{softmax}(S)\), de forme \(T \times T\) : normalisation ligne par ligne ; chaque ligne de l'exemple somme à 1.
- **Sortie** \(O = AV\), de forme \(T \times d_v\) : combinaison pondérée des valeurs.

La palette distingue les scores (violet), les poids normalisés (vert) et la sortie agrégée (orange). Les valeurs de la matrice A sont un exemple numérique illustratif ; les motifs des scores et de la sortie sont des intensités schématiques, pas des données extraites d'un modèle. La figure ne représente ni masque causal ni axes batch/têtes, qui dépendent du contexte architectural.

La figure est intégrée à la leçon Q/K/V dans les deux langues, avec une composition mobile distincte. La revue du SVG desktop confirme que les dimensions Q/K/V sont maintenant chacune libellées une seule fois.

## Reuse of the score / weight / output palette in the full attention path — 2026-12-10

The bilingual Q/K/V and scaled-dot-product-attention lessons now reuse the three-object palette already established by the attention-matrix figures in this audit:

- **Scores S, S′, S″ — violet:** Q–K compatibility values before softmax, whether raw, scaled or masked; these are not probabilities.
- **Weights A — green-teal:** row-wise softmax outputs, normalized over the keys accessible to each query.
- **Output O — orange:** the weighted aggregation of V using A.

The existing Q/K/V identity colours remain unchanged: Q teal, K blue and V terracotta. The operation labels (scaling and softmax) remain neutral; the causal mask remains a separately labelled constraint. The distinction is intentional: colour identifies the data object, not the operation currently acting on it.

The four localized attention-flow SVGs (desktop and mobile, EN and FR), the Q/K/V flow cards, the scaled-attention stepper and the main attention equation now carry the same mapping. The shared tokens and local legend are defined in the [visual design system](../design-system.md).

**Validation boundary:** this is a source-level consistency update. Quarto rendering, desktop/mobile browser inspection, dark-theme inspection and contrast/accessibility checks are still required before treating the refinement as visually validated. The earlier 2026-11-12 browser evidence does not cover these 2026-12-10 changes.
