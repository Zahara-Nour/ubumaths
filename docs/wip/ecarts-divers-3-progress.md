---
title: Lot d'écarts divers-3
date: 2026-12-19
status: en cours
---

# Lot d'écarts `divers-3`

## Reprendre ici

- **État** : les 7 écarts corrigés sur la branche ; revues `code-reviewer` (Opus) et
  `security-auditor` faites, findings traités ; tests, typecheck, cliquet, lint, doc verts ; rendu vu
  (`pnpm voir`). PR à ouvrir puis `pnpm pr:merger`.
- **Prochaine action** : après le merge, `pnpm db:migrate` depuis le dépôt principal (migration
  `20261218233308`, additive ; conditions remplies : accès tranché par David, intégration rouge
  sans la migration, audit sans bloquant). Puis clore le lot (registre, « Pris par », archive).
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse TOUTES les migrations en attente (vérifier la liste avant) ;
  le prof élevé n'a de `locals.adminSupabase` que sur les chemins listés dans
  `ADMIN_WRITE_API_PREFIXES` (`src/lib/server/adminElevation.ts`).
- **Worktree** : `../ubumaths-wt-ecarts-divers-3`, branche `fix/ecarts-divers-3`.

## Écarts

| Écart | Vérifié le 2026-12-19                                                                                                                    | Décision |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| L177  | vrai : `request.json()` nu (bug-reports l. 120, [reportId] l. 100, errors/log l. 22 dans un try) ; deux schémas exportés jamais importés | aucune   |
| L178  | vrai : GET/PATCH/DELETE (`role === 'admin'`), batch et export (`role !== 'admin'`) ; config passe par `requireAdmin`                     | phase 0  |
| V269  | vrai : `reviewBuddyXp` rend null au plafond ; « eleves » sans accent l. 61                                                               | phase 0  |
| V270  | vrai : `MySelect.svelte` « Select... » et « N selected »                                                                                 | phase 0  |
| L180  | vrai : `riddle-auto-select.ts` l. 120, erreur du repli ignorée                                                                           | aucune   |
| L189  | vrai : `carnet-de-liaison.test.ts` l. 308, `Date.now() - 60_000`                                                                         | aucune   |
| L203  | vrai : `validate_riddle_attempt` (migration 20260902091000) verse par `update_student_gidouilles` à 2 arguments, sans plafond ni journal | phase 0  |

## Journal

- 2026-12-19 : lot ouvert par `pnpm ecarts lancer` ; écarts vérifiés.
- 2026-12-19 : L177, L180, L189 corrigés (tests rouges puis verts ; carnet : 38 verts en intégration).
- 2026-12-19 : **décisions de David (phase 0)** :
  - V269 : fin de révision au plafond → la carte « Sa panse est pleine… » comme après un test ;
    « eleves » → « élèves ».
  - V270 : `MySelect` → « Choisir… » et « N choisis ».
  - L178 : le prof en mode administration a les droits de l'admin sur toutes les routes de
    signalement (`requireAdmin`) ; revue de sécurité obligatoire.
  - L203 : énigme validée à la main → même règle qu'en automatique (`record_game_reward` : 1 par
    jour et par jeu, ligne au journal), le bouton annonce le vrai gain.
- 2026-12-19 : V270, V269 (test qui assertait le défaut réécrit), L178 corrigés. L178 : nouvelle
  garde `adminContext` (sans erreur) pour GET et PATCH, `requireAdmin` pour DELETE, export et lot ;
  toutes les lectures et écritures passent alors par le client admin (la RLS de `bug_reports` réserve
  tout à `is_admin()`), résolveur = compte admin.
- 2026-12-19 : L203 codé (migration `20261218233308`, fonction interne `credit_daily_game_reward`).
- 2026-12-19 : revues. Audit : `/api/bug-reports` absent de `ADMIN_WRITE_API_PREFIXES`, donc L178
  sans effet réel (les tests posaient l'élévation à la main) → corrigé, test du handle. Revue de
  code : jour compté = jour de la validation → **David : jour de la réponse** (`p_played_at`) ;
  le record de la semaine est NOUVEAU pour la validation à la main (ma question disait « toujours »,
  faux, corrigé auprès de David, qui garde la règle) ; compte non élève ne bloque plus la
  validation ; unité du badge. Concurrence du plafond du jour (ancien défaut) → L216 au registre.
- 2026-12-19 : vu à l'écran, la liste des validations disait encore « N gidouilles si validé » →
  « vaut N gidouilles pour le record de la semaine ».
