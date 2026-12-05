---
title: Lot d'écarts atelier-conduite — journal
date: 2026-12-05
status: en cours
---

# Lot `atelier-conduite` (V218, L149)

## Reprendre ici

_Mis à jour le 2026-12-06, PR du lot ouverte._

- **État** : L149 et V218 corrigés sur la branche ; revue Sonnet faite (rien de bloquant, trois
  remarques prises). PR unique du lot.
- **Prochaine action** : CI verte → merge, puis clore le lot (registre barré, `fait (#PR)` dans
  `ecarts-lots.md`, journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : la calc relance encore une conversion par `runInput` après l'aperçu :
  détour inutile, à retirer dans `calculatrice` B2.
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

**Décision de David (2026-12-06, reco (a))** : le champ se lit comme le texte ; f définie, le refus
de `f'(x) = 3x` ajoute « Pour résoudre l'équation : .résoudre f'(x)=3x » (une équation à
résoudre pour un élève de lycée : « faux » l'aurait trompé ; `f(x) = …` définit partout, `f'(x) = …`
garde la même lecture). f non définie, ou `f' = …` sans (x) : la phrase seule. David avait d'abord
proposé un test vrai/faux quand f est définie (option c, écartée).

Correctif : `calcTextOf` écrit `f'`, `f''` (`\prime`, `\prime\prime`, `\doubleprime`, `^\prime`) ;
`derivativeDefinitionRefusal(line, isFunction)` ajoute la commande. Tests : `natural-input.test.ts`
(lecture, réponses avec et sans f, f″) et `natural-input-champ.svelte.test.ts` (f′ tapé au clavier
dans le vrai champ, Chromium).

## Revue (Sonnet, 2026-12-06)

Rien de bloquant. Pris : en aperçu, `.convertir` ne relit jamais l'ancienne grandeur de la
console (`withPrevious` retire `previous` faute de réponse) ; test de l'aperçu avec une grandeur
déjà en console ; test de f″ et de sa commande `.résoudre`.
