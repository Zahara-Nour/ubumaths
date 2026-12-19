---
title: Lot d'écarts blocs-telephone (V284, V288)
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot `blocs-telephone`

## Reprendre ici

- **État** : lot pris par `pnpm ecarts lancer` (2026-12-19). Phase 0 de V284 et V288 posée à David.
- **Prochaine action** : selon sa réponse, corriger V288 (bloc `frequences-cumulees`, marge droite) puis
  V284 (contenu des modèles 0a21fe2f et 5f9ba34d).
- **En attente de David** : phase 0 (ci-dessous).
- **Pièges** : V284 touche des modèles PUBLIÉS → retouche par migration ; vérifier à 375 px par
  `pnpm voir --petit`.
- **Worktree** : `../ubumaths-wt-ecarts-blocs-telephone`, branche `fix/ecarts-blocs-telephone`.

## Écarts

- **V284** : graduations à moins de 20 px sur téléphone dans « Placer une fraction sur une
  demi-droite graduée en 1/d » (0a21fe2f, `d` jusqu'à 10 et `u = min(3, floor(30/d))` : jusqu'à
  30 graduations) et « Placer une fraction en passant par une fraction égale » (5f9ba34d,
  `D = k·d` jusqu'à 12). L'avertissement `phoneGapWarning` (`number-line-render.ts`) le signale au
  prof ; les boutons ◀ ▶ restent utilisables.
- **V288** : `frequences-cumulees` à 375 px, dernière graduation de l'axe des abscisses coupée à
  droite (« 80 » de 7a56029d).

## Phase 0

Questions posées le 2026-12-19 (voir la conversation) ; réponses à reporter ici.
