---
title: Lot d'écarts migration-horodatage
date: 2026-12-26
status: en cours
---

# Lot `migration-horodatage` (L276)

## Reprendre ici

_Mis à jour le 2026-12-26, avant la PR._

- **État** : L276 corrigé et testé sur la branche.
- **Prochaine action** : PR, CI, merge (`pnpm pr:merger`), puis clore le lot (barrer L276 au registre, `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-migration-horodatage`, `fix/ecarts-migration-horodatage`.

## Journal

- **2026-12-26, L276** : reproduit hors du script (tube et `pipefail`, horodatage en tête de liste) :
  11 échecs sur 200 avec 2 000 lignes, 200 sur 200 avec 6 000 ; par `<<<`, aucun. Le test ajouté
  pose 6 000 horodatages sur main pour dépasser le tampon du tube : rouge avant la correction, vert après.
