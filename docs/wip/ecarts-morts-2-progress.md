---
title: Chantier ecarts-morts-2
date: 2026-12-19
status: en cours
---

# Chantier `ecarts-morts-2`

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : lot ouvert, écarts vérifiés un à un (journal ci-dessous).
- **Prochaine action** : M76, M77, M78, M64 ; M63 en dernier.
- **En attente de David** : M63 (retirer `buddy_skins` = migration destructive).
- **Pièges** : M63 ne se code pas sans le go de David ; M64 touche le tuteur (suspendu).
- **Worktree** : `../ubumaths-wt-ecarts-morts-2`, branche `fix/ecarts-morts-2`.

## Lot

M62, M79, M63, M64, M76, M77, M78 (code mort, lot sans décision sauf M63, `docs/wip/ecarts-lots.md`).

## Journal

### 2026-12-19

- **M79** : les trois `*.woff2.backup` et le commentaire MathLive 0.111.1 de `dev/cadres` sont déjà
  corrigés sur `main` ; reste `search.ts`, commun avec M62.
- **M62 / M79** : `src/lib/utils/search.ts` n'a aucun appelant (`sanitizeSearchQuery` déjà rendue
  privée par le lot morts-utilitaires, `validateSearchQuery` jamais importée) : fichier retiré,
  `utilitaires-et-demos.md` mis à jour.
