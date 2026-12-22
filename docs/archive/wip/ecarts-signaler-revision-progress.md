---
title: Lot d'écarts signaler-revision
date: 2026-12-22
status: fini (#4448, 2026-12-22)
---

# Lot d'écarts `signaler-revision`

## Reprendre ici

- **État** : lot fini, #4448 mergé le 2026-12-22 ; E123 barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien. En prod au prochain `deploy:prod`.
- **Pièges** : deux pages de révision (paquet et chapitre) ; le bouton est monté par
  `src/routes/(protected)/dashboard/+layout.svelte`, pas par la séance.
- **Worktree / branche** : retirés.

## Écart

**E123** : en révision au téléphone, le bouton « Signaler un problème » (`BugReportFAB`, fixe en bas
à droite) couvre « Voir la correction » quand la carte finit au bas de l'écran. Dès l'arrivée, à
393 × 659, il couvre aussi la fin de la phrase sous la carte.

## Phase 0 (A retenu par David le 2026-12-22)

Au téléphone et à la tablette, en révision (paquet et chapitre) ; l'ordinateur ne change pas.

- **A (recommandé)** : le bouton passe dans la ligne « Quitter », à côté de l'écusson, et défile avec
  elle, comme E122.
- **B** : pas de bouton pendant la révision ; il revient sur les autres pages.
- **C** : il reste en bas, avec une marge sous la carte ; il peut encore couvrir la carte à l'arrivée.

## Preuves

- `e2e/verifs/signaler-revision-ecran.spec.ts` : rouge le 2026-12-22 sur le code d'avant
  (« Voir la correction » couvert).
  Vert après, page « chapitre » comprise.
- `BugReportSeanceButton.svelte.test.ts` : téléphone, séance quittée, ordinateur, bouton désactivé.
