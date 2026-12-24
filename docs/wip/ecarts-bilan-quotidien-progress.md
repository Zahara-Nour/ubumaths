---
title: Lot bilan-quotidien (V375)
date: 2026-12-24
status: en cours, réparation validée par David
---

# Lot `bilan-quotidien` : V375

## Reprendre ici

- **État** : David a dit « on répare » (2026-12-24). Migration, tests et doc écrits sur la branche.
- **Prochaine action** : revues faites (rien de bloquant) ; PR, CI verte, merge, puis `pnpm db:migrate` (4 conditions) et
  clôture du lot.
- **En attente de David** : rien.
- **Pièges** : une deuxième panne se cache derrière la première (voir Constats) ; David avait
  décidé en octobre 2026 de ne pas toucher à cette fonction (Q159,
  `20261003211000_rpc_lot4_multijoueur_vues.sql`).
- **Worktree** : `../ubumaths-wt-ecarts-bilan-quotidien`, branche `fix/ecarts-bilan-quotidien`.

## Constats (2026-12-24, code et prod en lecture seule)

1. `cm.is_test` n'existe pas dans `class_members` : 127 passages en échec dans
   `cron.job_run_details` ; `daily_summaries` vide, aucune notification `daily_summary`.
2. La fonction insère `message = NULL` dans `notifications`, colonne `NOT NULL` : corriger le
   point 1 seul ne suffirait pas.
3. Le `RAISE` final annule la ligne « échec » de `background_job_runs` : la prod n'y montre que
   des succès.
4. Les gidouilles peuvent être décimales (256 lignes de `gidouilles_activity`) ; la fonction les
   arrondit à l'entier.
5. Volume sur 30 jours si le bilan avait marché (gidouilles, bonus, avertissements ; cartes VIP non
   comptées) : 8 bilans pour le 11 décembre, 9 pour le 18, tous dus à des gidouilles.

## Comportements validés (David, 2026-12-24)

- L'élève voit son propre bilan dans ses notifications ; pas les comptes de test.
- Gidouilles à la virgule, sans arrondi à l'entier. Rien la veille ou pas de cours : aucun bilan.
- Aucun rattrapage des jours passés. Une panne apparaît sur la page admin.
- Accès : aucun droit de lecture ne change.

## Revues (2026-12-24)

`code-reviewer` et `security-auditor` : rien de bloquant, aucun droit ne change. Corrigés avant la
PR : avertissement retiré le jour même (jamais annoncé), date décalée d'un jour aux Antilles.
Laissés, dits à David : carte VIP comptée dans deux bilans si l'élève a deux classes le même jour ;
lancement manuel qui répond « lancée » même si la tâche échoue (l'historique dit « failed »).
À inscrire au registre : `daily_summaries` sans durée de conservation ni export ; page
Notifications serrée sur téléphone (vue par `pnpm voir`).
