---
title: Lot d'écarts modele-parallelogramme (V338)
date: 2026-12-21
status: phase 0 posée, en attente de David
---

# Lot `modele-parallelogramme`

## Reprendre ici

- **État** : V338 vérifié en prod le 2026-12-21. Variation 1 de 95bea43b : `a = 3..9`, `w = 1..3`,
  `b = a − w`, sans condition, donc AD = 0 cm sur le tirage a = 3, w = 3. Instantané de la prod
  dans `scripts/questions/5e-parallelogramme-condition/95bea43b.json`. Phase 0 posée, rien codé.
- **Prochaine action** : quand David a répondu, modifier le fichier, puis
  `pnpm tsx scripts/questions/migration-contenu.ts --dir scripts/questions/5e-parallelogramme-condition`,
  puis le test d'intégration `migrations-contenu-publie`, puis la PR.
  `db:migrate` après le merge.
- **En attente de David** : réponse à la phase 0 ci-dessous.
- **Pièges** : la prod a déjà les erreurs prévues du chantier `series-5e-parallelogrammes`, dont
  un contournement `{{if:b!=0|…}}` pour le cas b = 0. Partir de l'instantané de la prod, pas
  du fichier `5e-series-parallelogrammes-publies/`.
- **Worktree** : `../ubumaths-wt-ecarts-modele-parallelogramme`, branche `fix/ecarts-modele-parallelogramme`.

## Phase 0 (2026-12-21)

**Bug** : l'énoncé peut dire « AD = 0 cm ». Ce n'est pas un parallélogramme.

**Correction proposée** : ajouter la condition `b >= 1`. Le tirage a = 3, w = 3 est rejeté puis
refait ; tous les autres tirages restent. On retire aussi le `{{if:b!=0|…}}` de l'erreur
« AB + AD », qui devient du code mort. Exemple : avec AB = 5 et AD = 3, si l'élève répond 8, il
voit toujours « Tu as additionné deux côtés… ».

Autre solution écartée : `w = 1..2`. Elle enlèverait aussi les tirages AD = AB − 3, qui sont justes.
