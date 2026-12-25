---
title: Lot typst-courbes — noms et graduations imprimés sur la courbe
date: 2026-12-25
status: codé et relu, PR ouverte
---

# Lot `typst-courbes` (V379)

## Reprendre ici

_Mis à jour le 2026-12-25, à l'ouverture de la PR._

- **État** : V379 corrigé à l'écran et au PDF, relu, vérifié à l'écran (clair, sombre, iPhone) et au PDF.
- **Prochaine action** : CI verte → `pnpm pr:merger`, puis barrer V379 et clore le lot.
- **En attente de David** : rien.
- **Pièges** : les nombres des axes se dessinent après les tracés mais avant les disques (sinon ils
  effacent une borne de domaine).
- **Worktree / branche** : `../ubumaths-wt-ecarts-typst-courbes`, `fix/ecarts-typst-courbes`.

## Constat (2026-12-25)

Trois blocs rendus par le compilateur de la production et sur une page d'essai (Chrome) :
`sol/C06-guided.md`, `md/C07-guided.md`, `sol/C07-autonomous.md` de
`data/fiches/classiques-1spe-second-degre/classiques/`.

- **Noms de points** : toujours en haut à droite du point (`courbe-typst.ts`, `Courbe.svelte`), sans
  regarder les courbes. A et B se retrouvent sur la courbe ou sur la droite.
- **Graduations** : dessinées avant les courbes, donc dessous. Une courbe qui coupe l'axe près
  d'une graduation passe sur le nombre (−4, 1 et 5 en bas ; 2 et 6 sur l'axe vertical).
- Les noms de **courbes** évitent déjà les points, les axes et les autres courbes (`labelAnchor`,
  `courbe-scene.ts`).

## Phase 0 : question posée à David

Proposition, à l'écran et au PDF :

1. nom de point : en haut à droite s'il y a la place ; sinon le premier coin libre parmi haut
   gauche, bas droite, bas gauche ; aucun coin libre → haut à droite, avec un contour couleur du fond ;
2. graduation : elle ne bouge pas (elle doit rester en face de son trait), passe au-dessus de la
   courbe, avec un contour couleur du fond qui interrompt la courbe autour du nombre.

Réponse : **oui** (David, 2026-12-25).

## Revue (2026-12-25)

Trois remarques, corrigées : disques sous les nombres ; « O », noms de courbes, rangs u_k et u₀ absents
des obstacles. Les 120 blocs `courbe` distincts de `data/` compilent avec le compilateur de la production.
