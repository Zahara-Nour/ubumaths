---
title: Lot d'écarts palotins-3
date: 2026-12-22
status: fini (#4436, 2026-12-22)
---

# Lot d'écarts `palotins-3`

## Reprendre ici

- **État** : lot fini, #4436 mergé le 2026-12-22 ; E122 barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : la mise en prod (`pnpm deploy:prod`, sur sa demande) ; le défaut est en prod depuis 0.167.0.
- **Pièges** : E123 relevé à côté (bouton « Signaler un problème » sur « Voir la correction » en
  révision), au registre, à ranger. L'en-tête de la révision par chapitre n'a pas été vu à l'écran.
- **Worktree / branche** : retirés.

## Écart

**E122** : en séance d'entraînement au téléphone (`/automaths/test`), l'écusson du Palotin couvre
le bouton rond « Voir la correction » quand la carte finit au bas de l'écran. Le bouton ne se
touche plus et la carte ne défile pas. L'écusson mord aussi sur le bouton « haut de page » de la
Course aux nombres (vu sur une capture de la nuit).

- Origine : V346 (#4410, commits 2b2e8e8dcd et cff60eafd3), `z-50` en séance.
- Écusson : `src/lib/components/buddy/PalotinPresence.svelte`, bloc `fixed right-6 bottom-20`.
- Boutons « Voir la correction » : `src/lib/components/questions/FlashCard.svelte` et
  `src/lib/components/questions/CorrectionCard.svelte`.
- Test rouge : `e2e/verifs/suivi-paquet8.spec.ts`, #2720 (carte de cours sur les suites, iphone).
- Doc à tenir à jour : `docs/systeme/buddy-palotins.md`.

## Phase 0 (validée par David le 2026-12-22)

En séance au téléphone, l'écusson ne couvre jamais un bouton : il est dans la ligne « Quitter » et
défile avec elle. La réaction (3 s, une par séance au plus) et la fiche restent en bas à droite.
L'ordinateur ne change pas. Écartés : l'écusson caché en séance (perd V346), une marge sous la carte
(le bouton reste couvert à l'arrivée).

Étendu à la tablette (`pointer: coarse`) : même défaut, même remède. Écrans sans ligne « Quitter »
(résultats, chargement, « En classe ») : pas d'écusson au téléphone.

## Preuves

- `e2e/verifs/palotins-3-ecran.spec.ts` : 4 rouges sur le code d'avant, tous verts après.
- #2720 (carte de cours et flash-card) vert sous Chrome à 393 × 659, `palotins-2-ecran` vert.
- `PalotinPresence.svelte.test.ts` : 5 cas au téléphone.
