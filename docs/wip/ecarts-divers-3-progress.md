---
title: Lot d'écarts divers-3
date: 2026-12-19
status: en cours
---

# Lot d'écarts `divers-3`

## Reprendre ici

- **État** : L177, L180, L189, V269, V270, L178 corrigés et commités sur la branche (pas encore
  poussée, aucune PR). Typecheck à 0 erreur après L178.
- **Prochaine action** : L203, migration de `validate_riddle_attempt` (après la réponse de David),
  puis revue `code-reviewer` + `security-auditor` (Opus) sur toute la branche, puis PR.
- **En attente de David** : question d'accès de L203 et texte du bouton « Valider (+N gidouilles) ».
- **Pièges** : `record_game_reward` refuse tout appelant autre que le client service ou l'élève
  (garde `auth.uid()`), et EXECUTE est retiré à `authenticated` : depuis `validate_riddle_attempt`
  (identité du prof), elle lèverait « Unauthorized ». Piste : sortir son corps dans une fonction
  interne (aucun rôle d'API ne peut l'exécuter) appelée par les deux.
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
