---
title: Lot d'écarts accents-interface-2 (V415)
date: 2026-12-26
status: en cours
---

# Lot d'écarts `accents-interface-2`

## Reprendre ici

- **État** : accents remis, vérifications puis PR.
- **Prochaine action** : ouvrir et merger la PR, clore V415.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : aucun.
- **Worktree** : `../ubumaths-wt-ecarts-accents-interface-2`, branche `fix/ecarts-accents-interface-2`.

## V415

- Tous les textes des écrans cités par l'écart et de ceux que trouve sa preuve (« Selectionnez », « Reessayer »), avec les messages du jeu 2048 et de la page des récompenses du prof.
- `e2e/exercises/image-upload.spec.ts` et `e2e/helpers/image-helpers.ts` attendent les textes accentués. Spec non jouée : elle ouvre `/dashboard/teacher/exercises/new`, page qui n'existe plus, et demande un `.env.test` absent (hors CI).
- Accords faux corrigés au passage : « Aucun Bataillon trouvé », « Bataillon assigné », « Bataillons sélectionnés ».
- Vérifié à l'écran : page des récompenses (ordi et iPhone) et 2048. Les autres écrans sans accents : V420 au registre.
