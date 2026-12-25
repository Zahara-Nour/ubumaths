# Chantier `ecarts-typst-numeros` — V387, numéro de question plus haut que « a) » au PDF

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V387 corrigé, vérifié et relu ; PR ouverte, à merger dès la CI verte.
- **Prochaine action** : après le merge, clore le lot (registre, `ecarts-lots.md`, journal archivé).
- **En attente de David** : son accord pour retoucher au dépôt principal (deux `git pull --rebase` refusés le 2026-12-25, `fetch` simultanés).
- **Pièges** : ne pas déplacer le marqueur `<ubu-coupure>` (V385) ; espacement des items identique au point près (test « espacement des items » de `coupures-colonnes.test.ts`).
- **Worktree** : `../ubumaths-wt-ecarts-typst-numeros`, branche `fix/ecarts-typst-numeros`.

## Phase 0 (comportements, validée par David le 2026-12-25)

- **Nominal** : « 3) » et « a) » sur la même ligne, même si a) commence par une fraction ; de même sur trois niveaux « 1) a) i) ».
- **Limite** : première ligne sans fraction, rien ne bouge ; a) qui commence par une formule centrée ou un dessin, rien ne change (les deux numéros restent en haut du bloc).
- **Erreur** : aucune ; ni espacement ni changement de page ne doit bouger.

## Journal

### 2026-12-25

- **Reproduit** au compilateur de prod (`compile-prod.mjs`) : question 3 qui commence par `1. $\dfrac{1}{1+\dfrac{1}{x}}$ …`.
- **Cause** : `ubu-item-bloc` pose le numéro par `place(top + left)`, en haut du bloc ; « a) » suit la ligne de base, que la fraction fait descendre.
- **Correctif essayé** : l'élément dont le premier enfant est une liste donne son numéro au premier sous-élément (`ubu-item`, paramètre `avant:`), qui l'écrit dans sa propre première ligne, à gauche de « a) » (`h` négatif). `ubu-item-bloc` reste, numéro vide, pour le retrait et l'espacement.
- **Codé** : `startsWithSubItemLine`, `outerNumbers` (`generateList`), `avant:` (`ubu-item`). Tests : `numero-sous-question-typst.test.ts`, 4 rouges avant (écart de 7 points), hauteurs lues dans le PDF.
- **Mesure** (92 fiches en base, fiche et corrigé en français, toutes variantes : 184 PDF) : 70 fichiers Typst concernés ; 1048 pages avant comme après ; 646 numéros déplacés dans 64 PDF, aucun autre mot (2 PDF signalés : découpage des coefficients binomiaux par `pdftotext`, page regardée, identique). Là où la première ligne n'a pas de fraction, le numéro peut bouger de 1 à 2 points au plus : il était déjà légèrement décalé.
- **Relecture** (`code-reviewer`) : aucun défaut.
