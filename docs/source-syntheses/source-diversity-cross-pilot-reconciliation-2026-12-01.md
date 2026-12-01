# Réconciliation inter-pilotes des dépendances de sources

**Date du contrôle :** 2026-12-01  
**Issue propriétaire :** [#1741](https://github.com/JM-Brun/llm-lab/issues/1741)  
**Périmètre :** Q/K/V, attention à produit scalaire, tokenization strategies  
**Source canonique des identités :** \`data/sources.yml\`

## 1. Question et méthode

Les trois pilotes ont des grains différents : collection de construction, associations \`related.pages\`, citations visibles, ressources de construction et références de claim. Les compter comme s'il s'agissait du même type d'ensemble gonflerait artificiellement la diversité et la corroboration.

Le rapprochement a donc été fait sur les identifiants canoniques \`source.id\`, pas sur les chaînes d'URL. Les champs ont été interprétés séparément :

- \`collections\` : appartenance à une sélection de sources construite pour une question ou un ensemble de pages ;
- \`related.pages\` : association thématique/page, qui ne prouve ni citation, ni inspection complète, ni soutien d'un claim ;
- citations visibles : source effectivement présentée au lecteur ;
- dossier d'audit/extraction : contenu inspecté et provenance disponibles ;
- preuve d'un claim : section, équation ou résultat précis qui soutient une affirmation.

Les comptes sont un instantané de \`main\` au 2026-12-01. Ils ne mesurent ni la qualité ni l'indépendance des sources.

## 2. Périmètres comparés

| Pilote | Grain observé | Compte actuel | Limite d'interprétation |
|---|---|---:|---|
| Q/K/V | Collection \`qkv-attention\` | 7 source IDs | Le sous-ensemble comparatif historique de quatre tutoriels est plus étroit que la collection actuelle ; Vaswani est un ancrage primaire, José Parreño et Veres-Lakos ont des rôles documentés distincts. |
| Scaled dot-product attention | \`related.pages\` sur les pages FR/EN | 17 associations | Trois sources externes directement citées et quatorze associations complémentaires ; ce n'est pas une collection de 17 preuves équivalentes. |
| Tokenization Strategies | \`related.pages\` sur les pages FR/EN | 32 associations | Associations à des ressources de types différents ; le nombre ne représente ni les citations ni les preuves indépendantes. La collection plus large \`tokenization-embeddings\` contient 42 source IDs sur le \`main\` courant. |

Le registre complet contient 179 source records dans cet instantané. Le compte de 42 membres de \`tokenization-embeddings\` et le compte de 32 associations \`related.pages\` de Tokenization Strategies sont deux grains différents ; ils ne doivent pas être substitués l'un à l'autre ni comparés comme des dénominateurs identiques.

## 3. Dépendances et chevauchements

### Q/K/V ↔ Scaled dot-product attention

Treize source records ont une association \`related.pages\` vers les deux pages FR (et leurs homologues EN) :

- \`nishanthan-k-qkv-transformers-devto\`
- \`neha-kk-understanding-qkv-medium\`
- \`codefinity-qkv-building-blocks\`
- \`mbrenndoerfer-qkv-attention-mechanism\`
- \`zsombor-veres-lakos-attention-from-scratch-2026\`
- \`jay-joshi-transformer-mathematics-attention\`
- \`jay-alammar-illustrated-transformer\`
- \`jay-alammar-illustrated-gpt2\`
- \`jay-alammar-how-transformer-llms-work-2025\`
- \`3blue1brown-attention-transformers-step-by-step-2024\`
- \`vaswani-et-al-attention-is-all-you-need-2017\`
- \`sebastian-raschka-understanding-positional-embeddings-2026\`
- \`jose-parreno-garcia-understanding-transformers-part-4-2026\`

Cette intersection n'est **pas** un ensemble de treize preuves communes. Elle réunit des ressources de construction Q/K/V, des références pédagogiques de l'attention et des associations de voisinage. La distinction doit rester visible dans les dossiers source.

**Un seul ancrage primaire est réellement réutilisé comme preuve sur les deux pages :** Vaswani et al., *Attention Is All You Need*. Les portées sont distinctes :

- Q/K/V : §§3.2.2–3.2.3 pour les projections apprises par tête et la provenance des entrées en self-attention ;
- Scaled dot-product attention : §3.2.1, équation (1), pour l'opérateur \(\operatorname{softmax}(QK^\top/\sqrt{d_k})V\).

Il s'agit d'un même source ID et d'une même publication, comptés une seule fois dans une union de sources. Les deux claims restent tracés séparément vers les sections pertinentes. La réutilisation d'une publication primaire n'est pas une corroboration indépendante.

Quelques cas illustrent pourquoi \`related.pages\` ne suffit pas à conclure à l'usage : Jay Joshi est associé aux deux pages, mais n'appartient pas à la collection \`qkv-attention\` et le dossier Q/K/V ne le présente pas comme preuve utilisée par cette leçon. Les ressources Jay Alammar et 3Blue1Brown jouent principalement un rôle pédagogique/adjacent dans le dossier attention ; leur association avec Q/K/V ne les transforme pas en preuves des projections Q/K/V.

### Q/K/V ↔ Tokenization Strategies

Aucun source ID du registre n'a simultanément une association \`related.pages\` vers les deux pages. Aucune source de la collection \`tokenization-embeddings\` n'est associée à Q/K/V dans cet instantané.

### Scaled dot-product attention ↔ Tokenization Strategies

Aucun source ID du registre n'a simultanément une association \`related.pages\` vers les deux pages. La proximité de ces notions dans le parcours (tokens, représentations, attention) n'est donc pas une dépendance documentaire commune démontrée.

## 4. Décisions

1. Compter une publication une seule fois par \`source.id\` dans toute union ou synthèse transversale, même si elle est associée à plusieurs pages ou collections.
2. Conserver la traçabilité claim → section/équation → page séparément pour chaque usage de la source partagée.
3. Ne pas traiter les associations \`related.pages\` comme des citations, des scans, des preuves de claim ou des corroborations indépendantes.
4. Ne pas augmenter artificiellement les collections Q/K/V ou tokenization-embeddings pour aligner leurs dénominateurs.
5. Ne pas ajouter de source à partir de cette seule analyse : les trois pilotes disposent déjà de perspectives de types différents et aucune lacune précise de claim n'a été démontrée par le chevauchement.
6. Conserver les limites de scan et de droits d'assets dans les dossiers propres à chaque source ; le rapprochement ne les résout pas.

## 5. Conclusion et limites

Le chevauchement documentaire principal relie Q/K/V à l'attention, avec Vaswani comme unique source primaire partagée explicitement utilisée pour des claims distincts. Le reste de l'intersection est composé d'associations de page et de ressources pédagogiques/adjacentes dont le rôle varie selon le dossier. Le pilote tokenization-embeddings est distinct dans les associations enregistrées.

Ce résultat valide le principe de comparaison inter-pilotes sans score global de diversité et sans nouveau registre. Il ne prouve pas l'indépendance intellectuelle de sources secondaires, ne remplace pas une revue scientifique claim par claim, ne résout pas les scans partiels ni les droits d'images, et ne constitue pas un test apprenant.
