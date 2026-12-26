---
title: Lot d'écarts « consentement »
date: 2026-12-26
status: en cours, PR à ouvrir
---

# Lot d'écarts « consentement » (V330, V331, V356)

## Reprendre ici

_Mis à jour le 2026-12-26, avant toute PR._

- **État** : corrections, tests et doc faits sur la branche.
- **Prochaine action** : PR, CI, merge, puis clore V330, V331, V356 au registre.
- **En attente de David** : rien.
- **Pièges en cours** : D60 (bouton de dispense) n'est pas dans ce lot, il attend David.
- **Worktree / branche** : `../ubumaths-wt-ecarts-consentement`, `fix/ecarts-consentement`.

## Vérification des écarts (2026-12-26)

- **V330** : vrai. « fonctionnalités d'Chiphre » à deux endroits, `ConsentBanner.svelte:61` et
  `consent/success/+page.svelte:33` ; aucun autre dans `src`.
- **V331** : vrai. `getStatusBadge` (`dashboard/teacher/consent/+page.svelte`) n'a pas de cas
  `not_required` : le mot brut s'affiche.
- **V356** : doublon de V331, à clore avec lui.
- Vu au passage, même ligne à l'écran : « Envoyer » reste proposé pour un élève dispensé (le bouton
  n'est caché que pour `granted`).

## Phase 0 (validée par David le 2026-12-26)

1. Les deux phrases deviennent « toutes les fonctionnalités de Chiphre ».
2. L'élève dispensé porte l'étiquette « Dispensé » au lieu de « not_required ».
3. Question : cacher « Envoyer » pour un élève dispensé ? Réponse : oui.

## Fin de lot

Doc à mettre à jour dans la même PR : `docs/systeme/conformite/consentement-parental.md`, section
« Ce qu'on pourrait améliorer » (V330, V331).
