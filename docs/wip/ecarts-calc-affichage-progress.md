# Chantier `ecarts-calc-affichage`

## Reprendre ici

_Mis à jour le 2026-12-06, phase 0 posée._

- **État** : huit écarts vérifiés (V236 à V243), phase 0 posée à David · **Prochaine action** : coder selon ses réponses, tests d'abord · **En attente de David** : réponses Q-A-1 à Q-A-8 · **Pièges en cours** : `StatChart` est partagé avec les exercices (V238, V241 : ne toucher que la calculatrice) · **Worktree / branche** : `../ubumaths-wt-ecarts-calc-affichage`, `fix/ecarts-calc-affichage`, serveur de dev sur 5178.

## Le lot

Calculatrice, rendu : V236, V237, V238, V239, V240, V241, V242, V243 (`docs/wip/ecarts-lots.md`).

## Vérification (2026-12-06, Chromium sans écran sur le serveur du worktree)

- **V236** vrai : `0,5` tapé s'affiche « 0, 5 » dans le champ (le champ garde une virgule nue,
  que le LaTeX traite en ponctuation) ; l'historique montre « 0,5 » (la lecture la change en
  `{,}`, `withDecimalCommas`). Champ : `NaturalField.svelte`.
- **V237** vrai : la réponse de `.tabuler f` est du texte en chasse fixe, « f(0) = -3 », trait
  d'union U+002D (`CalculsApp.svelte`, réponse `text`). Tableau de loi : valeurs écrites telles
  quelles dans `StatChart.svelte`.
- **V238** vrai : « Loi de X : B(20 ; 0,3) » est la légende (`<caption>`) du tableau de
  `StatChart.svelte`, coupée à la largeur du tableau (deux colonnes étroites).
- **V239** vrai : `runCurveTool` (`src/lib/calculator/fonctions.ts`) rend l'intégrale en titre et
  sa valeur seule sur la ligne suivante (`valueLatex`, sans « = » quand la valeur est exacte).
- **V240** vrai : `ResoudreApp.svelte` met les deux équations l'une sous l'autre avec une bordure
  gauche (`border-l-2`).
- **V241** vrai : le diagramme est le bloc `barres` (`barsOf`, `statistiques.ts`), barres larges
  de 0,6 unité (`BAR_WIDTH`, `stat-chart-scene.ts`).
- **V242** vrai d'après le code : le nuage est un `GraphSVG` avec des points en `overlay`, sans
  lecture au survol.
- **V243** : non reproduit sans survol ; à reproduire à la correction (`reading` passé au
  grapheur par l'effet de `FonctionsApp.svelte`).

## Phase 0 (posée le 2026-12-06)

Q-A-1 à Q-A-8 : voir le message à David ; réponses à recopier ici.
