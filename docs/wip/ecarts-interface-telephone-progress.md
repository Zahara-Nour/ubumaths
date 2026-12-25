---
title: Lot d'écarts « interface-telephone »
date: 2026-12-25
status: en cours
---

# Lot `interface-telephone` (E125, V376)

## Reprendre ici

_Mis à jour le 2026-12-25, avant la première PR._

- **État** : lot ouvert. E125 (liste `MySelect` plus haute que l'écran) corrigé, PR à ouvrir ; V376 (page « Notifications » au téléphone) en phase 0.
- **Prochaine action** : après le merge, barrer E125 au registre ; puis V376 selon la réponse de David (worktree à recréer s'il a été retiré).
- **En attente de David** : V376, où mettre « Marquer comme lue » au téléphone.
- **Pièges en cours** : WebKit interdit de jour ; rejouer un rouge iPhone sous Chrome avec `test.use({ viewport: { width: 393, height: 659 }, isMobile: true, hasTouch: true })`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-interface-telephone`, `fix/ecarts-interface-telephone`.

## Journal

### 2026-12-25

- E125 : même hauteur fixe recopiée dans `MetadataCards.svelte` (`contentProps.class`), à corriger avec.
- V376, cause lue dans le code : le bouton « Marquer comme lue » garde sa place à droite mais n'apparaît qu'au survol (`opacity-0 group-hover:opacity-100`) ; au téléphone il est invisible, et serre le texte.
- E125 corrigé : `max-h-[min(24rem,var(--bits-select-content-available-height))]`. Test `MySelect-petit-ecran.svelte.test.ts`, rouge avant. `selecteur-exercices-filtres` rejoué sous Chrome à 393 × 659 : 3 verts. WebKit : à la prochaine nuit.
- V376 pas encore revu à l'écran : `eleve01` n'a aucune notification non lue en base locale, il faudra un décor.
