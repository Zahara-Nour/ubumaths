# Chantier `ecarts-typst-numeros` — V387, numéro de question plus haut que « a) » au PDF

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V387 reproduit, cause confirmée, correctif essayé en maquette (rendu juste). Rien de codé.
- **Prochaine action** : dès le oui de David à la phase 0, tests rouges, puis correctif dans `src/lib/ubumark/generators/typst-generator.ts`.
- **En attente de David** : validation de la phase 0 ci-dessous.
- **Pièges** : ne pas déplacer le marqueur `<ubu-coupure>` (V385) ; espacement des items identique au point près (test « espacement des items » de `coupures-colonnes.test.ts`).
- **Worktree** : `../ubumaths-wt-ecarts-typst-numeros`, branche `fix/ecarts-typst-numeros`.

## Phase 0 (comportements)

- **Nominal** : « 3) » et « a) » sur la même ligne, même si a) commence par une fraction ; de même sur trois niveaux « 1) a) i) ».
- **Limite** : première ligne sans fraction, rien ne bouge ; a) qui commence par une formule centrée ou un dessin, rien ne change (les deux numéros restent en haut du bloc).
- **Erreur** : aucune ; ni espacement ni changement de page ne doit bouger.

## Journal

### 2026-12-25

- **Reproduit** au compilateur de prod (`compile-prod.mjs`) : question 3 qui commence par `1. $\dfrac{1}{1+\dfrac{1}{x}}$ …`.
- **Cause** : `ubu-item-bloc` pose le numéro par `place(top + left)`, en haut du bloc ; « a) » suit la ligne de base, que la fraction fait descendre.
- **Correctif essayé** : l'élément dont le premier enfant est une liste donne son numéro au premier sous-élément (`ubu-item`, paramètre `avant:`), qui l'écrit dans sa propre première ligne, à gauche de « a) » (`h` négatif). `ubu-item-bloc` reste, numéro vide, pour le retrait et l'espacement.
