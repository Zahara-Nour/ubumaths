---
title: Lot d'écarts accents-interface-3 (V420)
date: 2026-12-27
status: en cours
---

# Lot d'écarts `accents-interface-3`

## Reprendre ici

- **État** : V420 corrigé, commité et poussé sur la branche ; PR **pas encore ouverte**. Verts :
  `check:incremental`, cliquet, tests client (1609) et serveur (5470) ciblés, tests à l'écran
  `constructions`, `questions-paquet4`, `fiches-paquet9` (2938), `base-locale-paquet9` (2986).
- **Prochaine action** : (1) `pnpm docs:check-a-jour --depuis origin/main` (docs signalées :
  `Doc-inchangée: accents seulement`) ; (2) ouvrir la PR, `pnpm pr:merger <n>` ; (3) depuis le
  dépôt principal, `pnpm ecarts ajouter V` pour les textes laissés dehors (voir plus bas) ;
  (4) barrer V420 et clore le lot.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : aucun.
- **Worktree** : `../ubumaths-wt-ecarts-accents-interface-3`, branche `fix/ecarts-accents-interface-3`.

## V420

- Tous les composants et pages `.svelte` de l'appli (84), au-delà de la liste de l'écart : recherche
  par extraction des textes visibles, comparés aux mots accentués du dépôt.
- Tests adaptés : lecteur de constructions, fiches, éditeur de questions, image-attributes ; et
  « Gestion des Récompenses » (`base-locale-paquet9.spec.ts`), périmé depuis `accents-interface-2`.
- Laissés dehors, **à inscrire** au registre : pages `aide-ecriture/geometrie` et messages du serveur
  (`.ts`). Les pages `/dev` ne sont pas reprises.
- `e2e/exercises/image-attributes.spec.ts` adaptée mais pas jouée (hors CI, demande un `.env.test`).
- Vérifié à l'écran : fiches et inventaire (élève), notebooks et cours (prof).
