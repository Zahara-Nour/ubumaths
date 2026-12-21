---
title: Lot d'écarts modele-parallelogramme (V338)
date: 2026-12-21
status: PR ouverte
---

# Lot `modele-parallelogramme`

## Reprendre ici

- **État** : phase 0 validée (« je te suis », 2026-12-21). Condition `b >= 1` ajoutée, `if:b!=0`
  retiré ; migration `20261221130634_questions_5e_parallelogramme_condition_contenu.sql` générée,
  `migrations-contenu-publie` vert (750 tests). Sonde de 2 000 tirages de la variation 1 :
  AD = 0 sortait 88 fois avant, 0 après. PR ouverte.
- **Prochaine action** : CI verte → merge → `db:migrate` depuis main (vérifier d'abord les
  migrations en attente) → barrer V338 → clore le lot.
- **En attente de David** : rien.
- **Pièges** : `db:migrate` pousse TOUTES les migrations en attente.
- **Worktree** : `../ubumaths-wt-ecarts-modele-parallelogramme`, branche `fix/ecarts-modele-parallelogramme`.

## Phase 0 (2026-12-21)

**Bug** : l'énoncé peut dire « AD = 0 cm ». Ce n'est pas un parallélogramme.

**Correction proposée** : ajouter la condition `b >= 1`. Le tirage a = 3, w = 3 est rejeté puis
refait ; tous les autres tirages restent. On retire aussi le `{{if:b!=0|…}}` de l'erreur
« AB + AD », qui devient du code mort. Exemple : avec AB = 5 et AD = 3, si l'élève répond 8, il
voit toujours « Tu as additionné deux côtés… ».

Autre solution écartée : `w = 1..2`. Elle enlèverait aussi les tirages AD = AB − 3, qui sont justes.

**Réponse de David** : « je te suis » (2026-12-21) : correction proposée retenue.
