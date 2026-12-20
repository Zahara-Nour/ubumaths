---
title: Lot d'écarts divers-4
date: 2026-12-20
status: en cours
---

# Lot d'écarts `divers-4`

## Reprendre ici

- **État** : lot ouvert le 2026-12-20 (session lancée par `pnpm ecarts lancer`). Les 15 écarts ont
  été vérifiés dans le code : tous encore présents. Phase 0 des bugs visibles envoyée à David.
- **Prochaine action** : corriger les écarts sans décision (L196, L197, L206, L207, C71, T51,
  L226, E109), puis les bugs visibles une fois la phase 0 tranchée.
- **En attente de David** : réponse à la phase 0 (V290, V306, V308, V309, V334, V335, V336).
- **Pièges** : V335 et V336 sur le même écran (`RacePodium.svelte`, `gapText`).
- **Worktree** : `../ubumaths-wt-ecarts-divers-4`, branche `fix/ecarts-divers-4`.

## Écarts du lot

L196, L197, V290, V306, V308, V309, E109, L206, L207, C71, V334, V335, V336, T51, L226.

## Journal

### 2026-12-20

- Vérification de chaque écart dans le code : tous présents (seed avec les codes 2-089, 2-096,
  2-097 ; `teamLabel.toLowerCase()` ; `gapText` en part de piste ; photo-finish en `grid-cols-2`).
