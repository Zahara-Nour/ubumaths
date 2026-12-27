---
title: Écarts, lot succes-code-mort (M84)
date: 2026-12-27
status: clos
---

# Lot `succes-code-mort` : classement des succès, code mort

## Reprendre ici

_Mis à jour le 2026-12-27, lot clos (#4736)._

- **État** : clos. Code retiré par #4736, M84 barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree** : retiré.

## Ce qui est retiré

M84 vérifié avant retrait : aucun appel hors de la route, du composant et de leurs tests.

- la route `GET /api/achievements/leaderboard` et son test ;
- `getAchievementLeaderboard`, le type `LeaderboardEntry` du service, et leurs tests ;
- `AchievementLeaderboard.svelte`, son export, sa ligne dans `scripts/barrel-exports-baseline.txt` ;
- `leaderboardQuerySchema` et `LeaderboardQuery`, que seule la route lisait.

## Ce qui reste, exprès

La fonction SQL `get_achievement_leaderboard` et son test d'intégration
(`classement-succes-ferme.test.ts`) : la supprimer serait un `DROP`, que le lot ne demande pas. Elle
est fermée à tout compte connecté.
