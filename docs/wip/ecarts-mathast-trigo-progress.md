---
title: Chantier ecarts-mathast-trigo — journal
date: 2026-11-29
status: en cours
---

# Chantier `ecarts-mathast-trigo`

## Reprendre ici

_Mis à jour le 2026-11-29, à l'ouverture._

- **État** : lot réservé ([ecarts-lots](ecarts-lots.md)), écarts V88, V89, V90, V91, L64, L69 · **Prochaine action** : vérifier chaque écart (preuves de `tests/ecarts/mathast.test.ts`, sondes par `runInput`), puis phase 0 des bugs visibles · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-trigo`, `fix/ecarts-mathast-trigo`

## Écarts du lot

- L64 · simplifier cot x
- L69 · simplifier cos(0,5π)x donne 0 sans aucune étape
- V88 · sin(−(π/6)) s'arrête sur −sin((π/6)) avec une double parenthèse, sans donner −1/2
- V89 · sin(π/3) + cos(π/6) + tan(7π/3) : période de tan faite dans l'étape des valeurs de sin et cos, étape suivante répétée
- V90 · cos(30° + 30°) s'arrête sur cos(60°) au lieu de 1/2
- V91 · cos(π/5)x = 1 : « On divise par cos(1/5 π) » au lieu de cos(π/5)

## Historique
