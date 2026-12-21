---
title: Lot d'écarts gidouille-concurrence
date: 2026-12-21
status: fini (#4393, migration en prod le 2026-12-21)
---

# Lot `gidouille-concurrence` (L216)

## Reprendre ici

- **État** : PR #4393 mergée le 2026-12-21 (migration `20261221111400_validation_enigme_verrou_tentative`,
  `FOR UPDATE` sur la lecture de la tentative). Migration **pas encore en prod**.
- **Prochaine action** : `pnpm db:migrate` depuis le dépôt principal (4 conditions réunies),
  **seulement quand plus aucune autre migration n'attend** (`supabase migration list --linked`) ;
  puis barrer L216 au registre, `fait (#4393, date)` dans `ecarts-lots.md`, archiver ce journal.
- **En attente** : `20261221111352_rls_lecture_2_comptage_point_reserve_et_betes` (lot
  `rls-lecture-2`) attendait aussi la prod le 2026-12-21 : `db:migrate` l'aurait poussée. À sa
  session (ou à David) de la migrer d'abord.
- **Pièges** : `db:migrate` pousse toutes les migrations en attente.
- **Worktree** : retiré au merge ; reprise depuis le dépôt principal.

## Phase 0 (posée le 2026-12-21)

Cas : le prof clique « Juste » sur une réponse d'énigme, et un second clic (double clic, ou deux
onglets) part au même moment.

- Aujourd'hui : les deux validations passent ; l'élève ne reçoit qu'une gidouille, mais la fiche
  de la tentative peut finir à « 0 gidouille versée », ou à « faux » si le second clic était
  « Faux » alors que la gidouille est versée.
- Proposé : la seconde attend la première, puis échoue sur « tentative déjà validée » (message
  déjà existant). Migration additive : `FOR UPDATE` sur la lecture de la tentative, rien d'autre.
- Alternative : clore L216 sans code (le dommage décrit au registre, des gidouilles en trop,
  n'existe plus).

**Réponse de David (2026-12-21)** : « je te suis » : corriger le reste par le `FOR UPDATE`.

## Fait

- Test `tests/integration/enigme-validee-a-la-main.test.ts` (L216) : deux connexions, la
  première tient sa validation, la seconde est attendue bloquée (`pg_stat_activity`), puis
  doit échouer sur « Attempt not found or already validated ». Rouge sans la migration
  (« passée »), vert avec ; garde-fou DEFINER vert, `types:cliquet` tenu.
- Revues : `code-reviewer` et `security-auditor` sans bloquant. Appliqué : attente réelle du
  verrou au lieu de 300 ms fixes, ordre des rollbacks. Non retenu : le second clic du prof
  affiche l'erreur générique de la page (la tentative est bien validée) ; cas voisin, aucun
  cas réel.
