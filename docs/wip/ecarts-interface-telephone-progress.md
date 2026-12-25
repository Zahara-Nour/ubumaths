---
title: Lot d'écarts « interface-telephone »
date: 2026-12-25
status: en cours
---

# Lot `interface-telephone` (E125, V376)

## Reprendre ici

_Mis à jour le 2026-12-25, PR de V376 à ouvrir._

- **État** : E125 mergé (#4577). V376 corrigé, PR à ouvrir. Les deux restent ouverts au registre jusqu’au `deploy:prod`.
- **Prochaine action** : après le merge, V376 dans « Attend David », lot `fait`, journal archivé.
- **En attente de David** : rien (V376 : option A choisie le 2026-12-25).
- **Pièges en cours** : WebKit interdit de jour ; rejouer un rouge iPhone sous Chrome avec `test.use({ viewport: { width: 393, height: 659 }, isMobile: true, hasTouch: true })`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-interface-telephone`, `fix/ecarts-interface-telephone-notifications`.

## Journal

### 2026-12-25

- E125 : même hauteur fixe recopiée dans `MetadataCards.svelte` (`contentProps.class`), à corriger avec.
- V376, cause lue dans le code : le bouton « Marquer comme lue » garde sa place à droite mais n'apparaît qu'au survol (`opacity-0 group-hover:opacity-100`) ; au téléphone il est invisible, et serre le texte.
- E125 corrigé : `max-h-[min(24rem,var(--bits-select-content-available-height))]`. Test `MySelect-petit-ecran.svelte.test.ts`, rouge avant. `selecteur-exercices-filtres` rejoué sous Chrome à 393 × 659 : 3 verts. WebKit : à la prochaine nuit.
- V376 pas encore revu à l'écran : `eleve01` n'a aucune notification non lue en base locale, il faudra un décor.
- V376, choix de David : A, bouton « Marquer comme lue » toujours visible sous le texte au téléphone. Tablette au doigt : visible à droite. Ordinateur : inchangé (survol). Deux tests dans `pages-paquet8.spec.ts`, celui du téléphone rouge avant.
- Vu sur la capture, hors lot : le bandeau de notification déborde au téléphone (`NotificationBanner.svelte`), à inscrire au registre.
