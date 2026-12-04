---
title: Lot d'écarts ecran-blocs — journal
date: 2026-12-04
status: en cours
---

# Lot d'écarts `ecran-blocs`

## Reprendre ici

_Mis à jour le 2026-12-04, avant la PR._

- **État** : D40, E93, E94 corrigés et commités (tests, vérifs à l'écran vertes, doc à jour) ;
  typecheck 0 erreur ; revue `code-reviewer` faite (rien de bloquant, deux tests ajoutés). E99 : question reposée à David.
- **Prochaine action** : réponse de David sur E99, puis E99, puis PR (un seul push).
- **En attente de David** : E99. Le choix a) supposait des choix côte à côte : faux, ils sont
  déjà l'un sous l'autre ; c'est la lettre et le rond à gauche qui serrent le dessin (218 px
  sur 330). Il faut 310 px (8 cases « 88 ») ou 334 px (9 cases) pour 12 px.
- **Pièges en cours** : `#1723` (/demo/editeur) rouge sous charge, vert rejoué seul.
- **Worktree / branche** : `../ubumaths-wt-ecarts-ecran-blocs` · `fix/ecarts-ecran-blocs`.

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
