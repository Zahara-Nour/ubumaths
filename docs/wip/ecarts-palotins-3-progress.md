---
title: Lot d'écarts palotins-3
date: 2026-12-22
status: en cours
---

# Lot d'écarts `palotins-3`

## Reprendre ici

_Mis à jour le 2026-12-22, lot ouvert, aucun code écrit._

- **État** : E122 reproduit (nuit du 2026-12-22, puis Chrome à 393 × 659). En prod depuis 0.167.0 : des élèves peuvent être bloqués au téléphone. David a dit oui à la correction le 2026-12-22.
- **Prochaine action** : poser à David la question de la phase 0 ci-dessous (comportement voulu, avec un exemple), puis test rouge, correction, PR.
- **En attente de David** : la réponse à la phase 0. Ensuite, `pnpm deploy:prod` sur sa demande seulement.
- **Pièges** : WebKit interdit de jour ; rejouer #2720 sous Chrome, dans une copie temporaire du spec, avec `test.use({ viewport: { width: 393, height: 659 }, isMobile: true, hasTouch: true })`. Ne pas défaire V346 (Palotin visible en séance) ni V348 (Palotin sous le voile des fenêtres) : `e2e/verifs/palotins-2-ecran.spec.ts` doit rester vert.
- **Worktree / branche** : `../ubumaths-wt-ecarts-palotins-3` · `fix/ecarts-palotins-3`.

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

## Phase 0 (à valider par David)

Règle proposée : en séance, le Palotin ne couvre jamais un bouton dont l'élève a besoin.
Comment, au téléphone (l'ordinateur ne change pas) ? Pistes, non essayées :

1. l'écusson se range ailleurs pendant la séance, là où la carte n'a pas de bouton ;
2. l'écusson est caché pendant la séance, et le Palotin ne vient que pour sa réaction ;
3. la carte garde une marge en bas, l'écusson reste à sa place.

Avant de poser la question : regarder l'écran à 393 × 659 pour savoir laquelle tient, et ce que
fait la réaction du Palotin (environ 3 s) au-dessus du bouton.
