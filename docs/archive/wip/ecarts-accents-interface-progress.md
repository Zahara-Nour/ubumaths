---
title: Lot d'écarts accents-interface (V413)
date: 2026-12-26
status: clos (#4672)
---

# Lot d'écarts `accents-interface`

## Reprendre ici

- **État** : lot fini, #4672 mergée le 2026-12-26.
- **Prochaine action** : aucune. Accents des autres écrans : V415 au registre.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : aucun.
- **Worktree** : retiré.

## V413

- Tous les textes de ces deux écrans, pas seulement les trois cités par l'écart, et les messages d'erreur qu'ils affichent (`+page.server.ts` de l'aperçu, `pythonPlayground.svelte.ts`, `pdf-generator.ts`).
- `fiches.spec.ts` et `fiches-paquet9.spec.ts` attendent « Sélectionnez un élève... ».
- Trouvé en vérifiant à l'écran : un fichier Python **neuf** affichait « Fichier mis à jour », parce que le dialogue regardait s'il y avait un fichier courant après l'enregistrement. Corrigé, avec un test (`PythonSaveDialog.svelte.test.ts`).
- Les autres écrans sans accents (cartes VIP, échanges, sélecteurs d'élèves…) sont hors du lot : V415 au registre.
