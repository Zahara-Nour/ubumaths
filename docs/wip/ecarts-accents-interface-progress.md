---
title: Lot d'écarts accents-interface (V413)
date: 2026-12-26
status: en cours
---

# Lot d'écarts `accents-interface`

## Reprendre ici

- **État** : accents remis dans le dialogue d'enregistrement Python et l'aperçu d'une affectation de fiche.
- **Prochaine action** : merger la PR, puis clore V413 et le lot.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : aucun.
- **Worktree** : `../ubumaths-wt-ecarts-accents-interface`, branche `fix/ecarts-accents-interface`.

## V413

- Tous les textes de ces deux écrans, pas seulement les trois cités par l'écart, et les messages d'erreur qu'ils affichent (`+page.server.ts` de l'aperçu, `pythonPlayground.svelte.ts`, `pdf-generator.ts`).
- `fiches.spec.ts` et `fiches-paquet9.spec.ts` attendent « Sélectionnez un élève... ».
- Trouvé en vérifiant à l'écran : un fichier Python **neuf** affichait « Fichier mis à jour », parce que le dialogue regardait s'il y avait un fichier courant après l'enregistrement. Corrigé, avec un test (`PythonSaveDialog.svelte.test.ts`).
- Les autres écrans sans accents (cartes VIP, échanges, sélecteurs d'élèves…) sont hors du lot : un écart à part au registre.
