---
title: Lot d'écarts ecran-blocs — journal
date: 2026-12-04
status: fini
---

# Lot d'écarts `ecran-blocs`

## Reprendre ici

_Mis à jour le 2026-12-04, après #3649._

- **État** : lot fini, PR #3649 mergée ; D40, E93, E94, E99 clos au registre. Journal archivé.

## Historique

- 2026-12-04 : V204 rangé dans `mathast-commandes`, V205 dans `mathast-integrales` ; lot
  `ecran-blocs` pris.
- 2026-12-04 : David répond « je te suis » aux trois propositions de phase 0 (E93 décalée hors
  des traits, E94 sans rognure, E99 a)).
- D40 : `parsePair` du bloc courbe lit la virgule décimale (`x:`, `y:`, `droite:`).
- E93 : sur `cylindre 2 5`, la moitié cachée de l'ovale de la base traversait « 1 cm » ; la cote
  est renvoyée à droite du cylindre quand sa place touche un trait (`Cote.sinonRenvoi`). Le test
  unitaire d'avant ne voyait rien : `namesOnStrokes` découpe les noms aux espaces.
- E94 : la page `/demo/blocs` centrait le rendu dans une boîte flex sans `min-w-0` (la page
  d'aide avait déjà la parade) ; #2597 vert sur ordi-chrome, android, iphone.
- E99 : David répond « je te suis » à la question reposée (recommandation a′)). Le schéma en
  barres d'une case choix passe sous la lettre (`figure-dessous`) : 12 px au téléphone avec
  8 ou 9 cases (graines 5 et 10 du modèle 6-142), 9,5 px sans le correctif.
