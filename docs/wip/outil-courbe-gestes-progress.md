---
title: Chantier outil-courbe-gestes — outils 60 et 93 (` ```courbe `)
date: 2026-11-30
status: phase 0 de l'outil 60 posée, en attente de David
---

# Chantier `outil-courbe-gestes`

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : lot réservé (a942ce738c) ; phase 0 de l'outil 60 (courbe tracée point par point) posée à David · **Prochaine action** : sa réponse, puis tests rouges · **En attente de David** : Q1 à Q3 de la phase 0 de l'outil 60 · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-outil-courbe-gestes`, `feat/outil-courbe-gestes`

## Outils du lot

1. **60** — tracer une courbe point par point (ligne brisée), 3-039. Source : `docs/archive/wip/idees-3e-fonctions/` (Q2, 2026-11-24 ; 3F10-7 de l'autre plateforme juge par l'aire entre courbes).
2. **93** — vecteur à représenter d'extrémité imposée, 2-298. Source : `docs/archive/wip/idees-2de-geometrie/` (O1).

## Outil 60 — phase 0 (2026-11-30)

Proposée à David, voir le message de la session. Syntaxe proposée :

```courbe
x: -3 ; 3
y: -2 ; 8
grille: 1
tracer: courbe y = x² - 1 sur [-3 ; 3]
```

Questions : Q1 une case pour toute la courbe ; Q2 points exactement sur la courbe (nœuds) plutôt qu'une aire ; Q3 nombre de points minimal (défaut : tous les nœuds entiers de l'intervalle, `points: N` pour moins).
