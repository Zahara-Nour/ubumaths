---
title: Lot d'écarts conformite-purges
date: 2026-12-21
status: en cours
---

# Lot d'écarts `conformite-purges`

## Reprendre ici

- **État** : lot ouvert le 2026-12-21 (L217, L218, L219, L220), les quatre vérifiés vrais ; rien codé.
- **Prochaine action** : phase 0 posée à David (L217 : reprendre les suppressions en échec ou
  vider IP et navigateur au-delà d'un an ; question d'accès de la migration).
- **En attente de David** : réponses de phase 0.
- **Pièges** : `run_cleanup_all` a pour dernière définition `20261219155650_polonais_effacement_nocturne.sql`
  (pas celle que cite L219) ; migration = question d'accès, tests d'intégration rouges sans
  elle, `security-auditor`.
- **Worktree** : `../ubumaths-wt-ecarts-conformite-purges`, branche `fix/ecarts-conformite-purges`.

## Journal

### 2026-12-21

- Session ouverte par `pnpm ecarts lancer` (lot réservé, worktree créé).
- L217 vrai : `src/lib/server/deleted-account-files.ts:112` ne reprend que `status = 'completed'` ;
  `cleanup_account_deletion_audit` (`20261218235423`) garde sans limite une ligne dont
  `cleanup_result` nomme des fichiers et `storage_removed_at` est nul.
- L218 vrai : `delete_user_account` vide les lignes d'audit à son appel ; rien après
  `auth.admin.deleteUser` (`src/routes/api/account/delete/+server.ts`).
- L219 vrai : `run_cleanup_all` (`20261219155650_polonais_effacement_nocturne.sql:157`) écrit
  encore `'success'  -- Partial success = success`.
- L220 vrai : balayage de toute `audit_logs` dans `delete_user_account`, sans index.
