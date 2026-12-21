---
title: Lot d'écarts modele-parallelogramme (V338)
date: 2026-12-21
status: fini
---

# Lot `modele-parallelogramme`

## Reprendre ici

- **État** : lot fini le 2026-12-21. #4401 mergée, migration appliquée en prod (contenu relu par
  `export-question-templates.ts` : identique au fichier corrigé, `conditions: ["b >= 1"]`). V338 barré.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Worktree** : aucun.

## Phase 0 (2026-12-21)

**Bug** : l'énoncé peut dire « AD = 0 cm ». Ce n'est pas un parallélogramme.

**Correction proposée** : ajouter la condition `b >= 1`. Le tirage a = 3, w = 3 est rejeté puis
refait ; tous les autres tirages restent. On retire aussi le `{{if:b!=0|…}}` de l'erreur
« AB + AD », qui devient du code mort. Exemple : avec AB = 5 et AD = 3, si l'élève répond 8, il
voit toujours « Tu as additionné deux côtés… ».

Autre solution écartée : `w = 1..2`. Elle enlèverait aussi les tirages AD = AB − 3, qui sont justes.

**Réponse de David** : « je te suis » (2026-12-21) : correction proposée retenue.
