---
title: Lot d'écarts accents-interface-2 (V415)
date: 2026-12-26
status: clos (#4690)
---

# Lot d'écarts `accents-interface-2`

## Reprendre ici

- **État** : lot fini, #4690 mergée le 2026-12-26.
- **Prochaine action** : aucune. Écrans restants : V420 au registre.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : aucun.
- **Worktree** : retiré.

## V415

- Tous les textes des écrans cités par l'écart et de ceux que trouve sa preuve (« Selectionnez », « Reessayer »), avec les messages du jeu 2048 et de la page des récompenses du prof.
- `e2e/exercises/image-upload.spec.ts` et `e2e/helpers/image-helpers.ts` attendent les textes accentués. Spec non jouée : elle ouvre `/dashboard/teacher/exercises/new`, page qui n'existe plus, et demande un `.env.test` absent (hors CI).
- Accords faux corrigés au passage : « Aucun Bataillon trouvé », « Bataillon assigné », « Bataillons sélectionnés ».
- Vérifié à l'écran : page des récompenses (ordi et iPhone) et 2048. Les autres écrans sans accents : V420 au registre.
