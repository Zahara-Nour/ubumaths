---
title: Lot d'écarts palotins-2
date: 2026-12-21
status: fini (#4410, 2026-12-21)
---

# Lot d'écarts `palotins-2`

## Reprendre ici

- **État** : lot fini, #4410 mergé le 2026-12-21 ; V346 V347 V348 barrés au registre.
- **Prochaine action** : aucune. **En attente de David** : rien.
- **Pièges** : E121 relevé à côté (calculatrice large peut-être sous le calque plein écran), au
  registre, à ranger. **Worktree / branche** : retirés.

## Écarts

- **V346** : Palotin caché sous le calque de séance plein écran (`/automaths/test`).
- **V347** : quiz de choix du Palotin sans accents (`PalotinQuiz.svelte`, `PalotinResult.svelte`,
  `buddy-quiz.ts`).
- **V348** : Palotin et sa bulle au-dessus du voile de « As-tu 15 ans ou plus ? ».

Vérifiés dans le code le 2026-12-21 : les trois sont toujours là (V348 à revoir à l'écran).

## Phase 0 (2026-12-21, validée)

1. V346 : en plein écran, le Palotin et son écusson se voient en bas à droite, par-dessus la
   séance, mais sous les menus, fenêtres et toasts.
2. V347 : accents remis partout dans le quiz de choix (les textes cités par l'écart, plus
   « dernière », « plutôt », « défi à relever », « mystère », « accompagné », « défi », « là » du même
   fichier). « Celui/celle » inchangé.
3. V348 : fenêtre d'âge ouverte, le Palotin et sa bulle passent sous le voile gris, comme le reste
   de la page ; on ne peut plus cliquer sur la bulle.

## Fait (2026-12-21)

- **V346** : `PalotinPresence` passe à `z-50` **en séance seulement** et le layout racine le monte **après** la page : à
  z-index égal, il passe devant `.series-fullscreen` (z-50, dans la page) et derrière les fenêtres
  bits-ui, portalisées à la fin du `body`. Le seul `z-50` ne suffisait pas (Palotin monté avant la
  page). Rouge puis vert : `e2e/verifs/palotins-2-ecran.spec.ts` (écusson au-dessus, par
  `elementFromPoint`).
- **V348** : **non reproduit** dans Chrome : `elementFromPoint` au centre du Palotin rend le voile
  (`bg-black/50`) de la fenêtre d'âge, avant comme après V346. Le voile est très clair à l'écran
  (capture `.captures/verifs/palotins-2-ecran/v348-fenetre-age.png`), ce qui a pu tromper le
  relevé. Clos comme faux ; la spec garde que le Palotin reste dessous (utile depuis V346).
- **V347** : accents remis (`buddy-quiz.ts`, `PalotinQuiz.svelte`, `PalotinResult.svelte`) ; tests
  `buddy-quiz.test.ts`, `PalotinQuiz.svelte.test.ts`, `PalotinResult.svelte.test.ts` rouges puis
  verts.
- **Revue `code-reviewer`** : (1) le Palotin à z-50 couvrait le panneau large de la calculatrice
  (z-40, portalisé) → `data-sous-calculatrice` : il s'efface pendant qu'elle est ouverte, comme le
  Palotin de l'accueil (test dans `PalotinPresence.svelte.test.ts`) ; (2) à z-50 partout, il
  passait devant les fenêtres que les pages posent elles-mêmes (échange de la boutique, z-50 non
  portalisé) → z-50 en séance seulement, z-40 ailleurs. Relevé à côté : **E121** (panneau large de
  la calculatrice peut-être sous le calque plein écran ; à voir à l'écran), au registre.
- Doc : `docs/systeme/buddy-palotins.md` (ordre de montage et z-index).
