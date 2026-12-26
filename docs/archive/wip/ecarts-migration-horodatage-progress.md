---
title: Lot d'écarts migration-horodatage
date: 2026-12-26
status: clos le 2026-12-26 (#4689)
---

# Lot `migration-horodatage` (L276)

## Reprendre ici

_Mis à jour le 2026-12-26, après #4689 : lot clos._

- **État** : L276 corrigé, mergé (#4689) ; lot clos.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : retirés.

## Journal

- **2026-12-26, L276** : reproduit hors du script (tube et `pipefail`, horodatage en tête de liste) :
  11 échecs sur 200 avec 2 000 lignes, 200 sur 200 avec 6 000 ; par `<<<`, aucun. Le test ajouté
  pose 6 000 horodatages sur main pour dépasser le tampon du tube : rouge avant la correction, vert après.
