---
title: Lot d'écarts « outillage-jeton-sessions » (L240)
date: 2026-12-23
status: en cours
---

# Lot `outillage-jeton-sessions`

## Reprendre ici

_Mis à jour le 2026-12-23, avant la PR._

- **État** : L240 reproduit (jeton absent en `zsh -lc`, présent en `zsh -ilc`), corrigé sur la branche.
- **Prochaine action** : revue, PR, merge, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien.
- **Pièges** : ne jamais afficher la valeur du jeton, seulement « présent » ou « absent ».
- **Worktree / branche** : `ubumaths-wt-ecarts-outillage-jeton-sessions`, `fix/ecarts-outillage-jeton-sessions`.

## L240

Les fenêtres de `pnpm ecarts lancer`, `pnpm outils lancer` et du tri de nuit s'ouvrent par
`ouvrirFenetre` (`scripts/lots/effets.ts`), en `zsh -lc` : un shell de connexion **non interactif**
ne lit pas `~/.zshrc`, où vit `SUPABASE_ACCESS_TOKEN`. Correction : `zsh -ilc`.
