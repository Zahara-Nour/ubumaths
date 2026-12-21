---
title: Lot d'écarts modele-parallelogramme (V338)
date: 2026-12-21
status: mergé, migration en attente
---

# Lot `modele-parallelogramme`

## Reprendre ici

- **État** : PR #4401 mergée le 2026-12-21. Migration
  `20261221130634_questions_5e_parallelogramme_condition_contenu.sql` seule en attente en prod
  (vérifié par `migration list --linked`), pas encore appliquée.
- **Prochaine action** : `pnpm db:migrate` depuis le dépôt principal (après avoir revérifié que rien
  d'autre n'attend), vérifier en prod que la variation 1 de 95bea43b porte `b >= 1`, barrer V338,
  puis clore le lot (« Pris par », archivage du journal).
- **En attente de David** : son accord pour `db:migrate` (refusé à la session par le mode auto).
- **Pièges** : `db:migrate` pousse TOUTES les migrations en attente.
- **Worktree** : retiré par `pr:merger`.

## Phase 0 (2026-12-21)

**Bug** : l'énoncé peut dire « AD = 0 cm ». Ce n'est pas un parallélogramme.

**Correction proposée** : ajouter la condition `b >= 1`. Le tirage a = 3, w = 3 est rejeté puis
refait ; tous les autres tirages restent. On retire aussi le `{{if:b!=0|…}}` de l'erreur
« AB + AD », qui devient du code mort. Exemple : avec AB = 5 et AD = 3, si l'élève répond 8, il
voit toujours « Tu as additionné deux côtés… ».

Autre solution écartée : `w = 1..2`. Elle enlèverait aussi les tirages AD = AB − 3, qui sont justes.

**Réponse de David** : « je te suis » (2026-12-21) : correction proposée retenue.
