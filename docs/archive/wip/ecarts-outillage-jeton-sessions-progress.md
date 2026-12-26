---
title: Lot d'écarts « outillage-jeton-sessions » (L240)
date: 2026-12-23
status: lot clos, mergé (#4506)
---

# Lot `outillage-jeton-sessions`

## Reprendre ici

_Mis à jour le 2026-12-23, après #4506._

- **État** : lot clos, L240 corrigé et mergé (#4506).
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : ne jamais afficher la valeur du jeton, seulement « présent » ou « absent ».
- **Worktree / branche** : retirés.

## L240

Les fenêtres de `pnpm ecarts lancer`, `pnpm outils lancer` et du tri de nuit s'ouvrent par
`ouvrirFenetre` (`scripts/lots/effets.ts`), en `zsh -lc` : un shell de connexion **non interactif**
ne lit pas `~/.zshrc`, où vit `SUPABASE_ACCESS_TOKEN`. Correction : `zsh -ilc`.
