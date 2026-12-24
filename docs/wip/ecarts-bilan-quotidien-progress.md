---
title: Lot bilan-quotidien (V375)
date: 2026-12-24
status: en cours, phase 0 posée à David
---

# Lot `bilan-quotidien` : V375

## Reprendre ici

- **État** : écart vérifié, toujours vrai. Aucun code écrit.
- **Prochaine action** : selon la réponse de David, réparer (tests d'intégration rouges, migration)
  ou retirer le bilan.
- **En attente de David** : réparer le « Bilan quotidien », ou le retirer ?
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
