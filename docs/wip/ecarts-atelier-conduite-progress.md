---
title: Lot d'écarts atelier-conduite — journal
date: 2026-12-05
status: en cours
---

# Lot `atelier-conduite` (V218, L149)

## Reprendre ici

_Mis à jour le 2026-12-05, avant la PR._

- **État** : L149 corrigé sur la branche (tests rouges sans le correctif, verts avec). V218
  vérifié (toujours vrai), phase 0 posée à David.
- **Prochaine action** : réponse de David à la phase 0 de V218 → correctif dans `calcTextOf`,
  revue, PR unique du lot.
- **En attente de David** : phase 0 de V218 (§ « V218 »).
- **Pièges en cours** : `calculatrice` (B2) touche `src/lib/calculator/*` ; ce lot ne touche que
  `src/lib/conduite/line.ts` et `src/lib/atelier/natural-input.ts`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-atelier-conduite` · `fix/ecarts-atelier-conduite`.

---

## L149 — l'aperçu d'une conversion

Vérifié le 2026-12-05 : `previewInput(« 3 km en m »)` répondait « Il n'y a pas de grandeur à
convertir… », `runInput` « 3 km = 3000 m ». Cause : `convertNaturally` calcule la grandeur, puis
`.convertir` relit la dernière réponse de la mémoire ; une session `quiet` (l'aperçu) ne la range
pas.

Correctif (`src/lib/conduite/line.ts`) : une session `quiet` rend sa dernière réponse par
`quietAnswer` ; `convertNaturally` la pose dans le contexte lu par `.convertir` (`withPrevious`),
sans rien écrire dans la mémoire. Tests : `apercu.test.ts` (trois conversions, mot pour mot ; la
mémoire garde sa grandeur d'avant).

Suite possible, côté `calculatrice` : la calc relance la ligne par `runInput` après l'aperçu pour
une conversion ; ce détour n'est plus utile (à retirer dans B2, pas ici).

## V218 — `f^{\prime}` du champ MathLive

Vérifié le 2026-12-05 (f(x) = x² rangée) :

- `f^{\prime}(x)=3x` → « faux » ; `f'(x)=3x` → « f′ est la dérivée de f : elle se calcule… ».
- `f^{\prime}(2)` → 4, comme `f'(2)` : déjà juste, rien à faire.

`calcTextOf` laisse `^{\prime}` tel quel. Phase 0 posée à David le 2026-12-05.
