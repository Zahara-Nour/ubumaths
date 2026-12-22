---
title: Lot d'écarts signaler-revision
date: 2026-12-22
status: en cours (phase 0)
---

# Lot d'écarts `signaler-revision`

## Reprendre ici

- **État** : E123 vérifié et reproduit par un test rouge ; rien de corrigé.
- **Prochaine action** : après la réponse de David, corriger, puis rendre le test vert.
- **En attente de David** : phase 0 ci-dessous, choix A, B ou C.
- **Pièges** : deux pages de révision (paquet et chapitre) ; le bouton est monté par
  `src/routes/(protected)/dashboard/+layout.svelte`, pas par la séance.
- **Worktree / branche** : `../ubumaths-wt-ecarts-signaler-revision`, `fix/ecarts-signaler-revision`.

## Écart

**E123** : en révision au téléphone, le bouton « Signaler un problème » (`BugReportFAB`, fixe en bas
à droite) couvre « Voir la correction » quand la carte finit au bas de l'écran. Dès l'arrivée, à
393 × 659, il couvre aussi la fin de la phrase sous la carte.

## Phase 0 (question posée le 2026-12-22, sans réponse)

Au téléphone et à la tablette, en révision (paquet et chapitre) ; l'ordinateur ne change pas.

- **A (recommandé)** : le bouton passe dans la ligne « Quitter », à côté de l'écusson, et défile avec
  elle, comme E122.
- **B** : pas de bouton pendant la révision ; il revient sur les autres pages.
- **C** : il reste en bas, avec une marge sous la carte ; il peut encore couvrir la carte à l'arrivée.

## Preuves

- `e2e/verifs/signaler-revision-ecran.spec.ts` : rouge le 2026-12-22 sur le code d'avant
  (« Voir la correction » couvert).
