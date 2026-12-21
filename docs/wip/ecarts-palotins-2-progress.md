---
title: Lot d'écarts palotins-2
date: 2026-12-21
status: phase 0 envoyée, attend David
---

# Lot d'écarts `palotins-2`

## Reprendre ici

- **État** : phase 0 des trois écarts (V346, V347, V348) envoyée à David le 2026-12-21 ; rien codé.
- **Prochaine action** : réponse reçue → tests rouges puis correctifs, une seule PR.
- **En attente de David** : réponses de phase 0 (ci-dessous).
- **Pièges** : `PalotinPresence` est en `z-40` ; le calque `.series-fullscreen` et les fenêtres
  (Dialog) en `z-50`. Vérifier V348 à l'écran avant de corriger (z-40 < z-50 : la cause n'est pas
  le seul z-index).
- **Worktree** : `../ubumaths-wt-ecarts-palotins-2`, branche `fix/ecarts-palotins-2`.

## Écarts

- **V346** : Palotin caché sous le calque de séance plein écran (`/automaths/test`).
- **V347** : quiz de choix du Palotin sans accents (`PalotinQuiz.svelte`, `PalotinResult.svelte`,
  `buddy-quiz.ts`).
- **V348** : Palotin et sa bulle au-dessus du voile de « As-tu 15 ans ou plus ? ».

Vérifiés dans le code le 2026-12-21 : les trois sont toujours là (V348 à revoir à l'écran).

## Phase 0 (2026-12-21)

1. V346 : en plein écran, le Palotin et son écusson se voient en bas à droite, par-dessus la
   séance, mais sous les menus, fenêtres et toasts.
2. V347 : accents remis partout dans le quiz de choix (les textes cités par l'écart, plus
   « dernière », « plutôt », « défi à relever », « mystère », « accompagné », « défi » du même
   fichier). « Celui/celle » inchangé.
3. V348 : fenêtre d'âge ouverte, le Palotin et sa bulle passent sous le voile gris, comme le reste
   de la page ; on ne peut plus cliquer sur la bulle.
